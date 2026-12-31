"""Integration checks against a full KiCad 10 installation."""

import csv
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

TOOLS = Path(__file__).resolve().parents[1] / "skills/kicad-design/scripts"


class LocalWorkflow(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name)

    def cli(self, *args, success=True):
        result = subprocess.run(
            [sys.executable, "-B", TOOLS / "kicad.py", *args],
            check=False,
            cwd=self.path,
            capture_output=True,
        )
        self.assertEqual(result.returncode == 0, success, result.stdout[-800:] + result.stderr)

    def test_demo(self):
        self.cli("doctor")
        out = self.path / "LED 試作"
        self.cli("demo", "--out", out, "--fab")
        summary = json.loads((out / "summary.json").read_text())
        self.assertEqual(summary["nets"], 4)
        self.assertFalse(any(summary["counts"].values()))
        for name in ["top.png", "bottom.png", "angle.png", "schematic.pdf"]:
            self.assertGreater((out / name).stat().st_size, 1000)
        with ZipFile(out / "board-fab.zip") as z:
            self.assertEqual(len(z.namelist()), 8)
            self.assertEqual(sum(line.startswith(b"X") for line in z.read("board.drl").splitlines()), 10)
            for side in ["F", "B"]:
                self.assertIn(b"D01*", z.read(f"board-{side}_Cu.gbr"))
        self.cli("demo", "--out", out, success=False)
        pcb = out / "board.kicad_pcb"
        before = pcb.read_bytes()
        self.cli("review", pcb, "--out", "check")
        self.assertEqual(before, pcb.read_bytes())

    def test_custom(self):
        plan = json.loads((TOOLS / "led.json").read_text())
        plan["size"] = [35, 24]
        plan["parts"]["R1"]["value"] = "470"
        (self.path / "custom.json").write_text(json.dumps(plan))
        self.cli("build", "custom.json", "--out", "custom")
        out = self.path / "custom"
        self.assertIn("<value>470</value>", (out / "nets.xml").read_text(encoding="utf8"))
        self.assertIn("(end 35.000000 24.000000)", (out / "board.kicad_pcb").read_text(encoding="utf8"))
        self.assertFalse((out / "board-fab.zip").exists())

    def test_bar(self):
        self.cli("bar", "--out", "bar", "--fab")
        out = self.path / "bar"
        plan = json.loads((out / "plan.json").read_text())
        self.assertEqual(len(plan["parts"]), 33)
        summary = json.loads((out / "summary.json").read_text())
        self.assertEqual(summary["nets"], 18)
        self.assertFalse(any(summary["counts"].values()))
        self.assertIn('(paper "A3")', (out / "board.kicad_sch").read_text(encoding="utf8"))
        with ZipFile(out / "board-fab.zip") as z:
            drill = z.read("board.drl")
            self.assertIn(b"ViaDrill", drill)
            self.assertEqual(sum(line.startswith(b"X") for line in drill.splitlines()), 18)
            self.assertIn(b"C,0.500000", z.read("board-B_Cu.gbr"))

    def test_inner_copper(self):
        plan = json.loads((TOOLS / "led.json").read_text())
        plan["layers"] = 4
        plan["tracks"][1][1] = "In1.Cu"
        plan["tracks"][2][1] = "In2.Cu"
        (self.path / "four.json").write_text(json.dumps(plan))
        self.cli("build", "four.json", "--out", "four", "--fab")
        with ZipFile(self.path / "four/board-fab.zip") as z:
            self.assertEqual(len(z.namelist()), 10)
            for i in [1, 2]:
                data = z.read(f"board-In{i}_Cu.gbr")
                self.assertIn(f"Copper,L{i + 1},Inr".encode(), data)
                self.assertIn(b"D01*", data)

    def test_sensor(self):
        self.cli("sensor", "--out", "sensor", "--fab")
        out = self.path / "sensor"
        summary = json.loads((out / "summary.json").read_text())
        self.assertEqual(summary["nets"], 9)
        self.assertFalse(any(summary["counts"].values()))
        self.assertEqual((out / "sensor.c").read_bytes(), (TOOLS / "sensor.c").read_bytes())
        self.assertIn("(filled_polygon", (out / "board.kicad_pcb").read_text(encoding="utf8"))
        with (out / "placement.csv").open(encoding="utf8", newline="") as f:
            sides = {row["Ref"]: row["Side"] for row in csv.DictReader(f)}
        self.assertEqual({r for r in sides if sides[r] == "bottom"}, {"D1", "R2"})
        with ZipFile(out / "board-fab.zip") as z:
            top = z.read("board-F_Cu.gbr").decode().splitlines()
            bottom = z.read("board-B_Cu.gbr").decode().splitlines()
            self.assertEqual(bottom[bottom.index("G36*") - 1], "%TO.N,/GND*%")
            self.assertNotIn("%TO.P,D1,1*%", top)
            for i, net in enumerate(["VCC", "SENSE", "LED", "PA1", "PA2", "UPDI", "PA3", "GND"], 1):
                self.assertEqual(top[top.index(f"%TO.P,U1,{i}*%") + 1], f"%TO.N,/{net}*%")
            cathode = bottom.index("%TO.P,D1,1*%")
            self.assertEqual(
                bottom[cathode + 1 : cathode + 3], ["%TO.N,/GND*%", "X10800000Y-22437500D03*"]
            )

    def test_missing_pour_blocks_export(self):
        plan = json.loads((TOOLS / "sensor.json").read_text())
        plan.pop("zones")
        (self.path / "open.json").write_text(json.dumps(plan))
        self.cli("build", "open.json", "--out", "open", "--fab", success=False)
        summary = json.loads((self.path / "open/summary.json").read_text())
        self.assertGreater(summary["counts"]["unconnected"], 0)
        self.assertFalse((self.path / "open/board-fab.zip").exists())

    def test_unrouted(self):
        plan = json.loads((TOOLS / "led.json").read_text())
        plan["tracks"].pop()
        (self.path / "broken.json").write_text(json.dumps(plan))
        self.cli("build", "broken.json", "--out", "broken", "--fab", success=False)
        summary = json.loads((self.path / "broken/summary.json").read_text())
        self.assertGreater(summary["counts"]["unconnected"], 0)
        self.assertFalse((self.path / "broken/board-fab.zip").exists())


if __name__ == "__main__":
    unittest.main()

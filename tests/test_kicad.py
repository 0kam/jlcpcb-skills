"""Integration checks against a full KiCad 10 installation."""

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

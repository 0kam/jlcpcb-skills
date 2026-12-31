"""KiCad 10 local design and review. Uses Python 3.10+ standard library."""

import argparse
import csv
import json
import os
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

from bar import led_bar
from generate import blocks, copper_layers, create

HERE = Path(__file__).resolve().parent
MAC = Path("/Applications/KiCad/KiCad.app/Contents")
WIN = Path(os.environ.get("ProgramFiles", "C:/Program Files")) / "KiCad/10.0"


def locate():
    options = [
        os.getenv("KICAD_CLI"),
        shutil.which("kicad-cli"),
        MAC / "MacOS/kicad-cli",
        WIN / "bin/kicad-cli.exe",
    ]
    cli = next((Path(p).resolve() for p in options if p and Path(p).is_file()), None)
    if not cli:
        sys.exit("Install KiCad 10 or set KICAD_CLI to its executable.")
    version = subprocess.check_output([cli, "version"], text=True).strip()
    print(f"KiCad {version}: {cli}", flush=True)
    if not version.startswith("10."):
        sys.exit("Use KiCad 10. Set KICAD_CLI if multiple versions are installed.")
    return cli


def libraries(cli):
    roots = [
        cli.parent.parent / "SharedSupport",
        cli.parent.parent / "share/kicad",
        Path("/usr/share/kicad"),
        Path("/usr/local/share/kicad"),
    ]
    for key, name in [("SYMBOL", "symbols"), ("FOOTPRINT", "footprints"), ("3DMODEL", "3dmodels")]:
        env = f"KICAD10_{key}_DIR"
        options = [Path(os.environ[env])] if env in os.environ else [r / name for r in roots]
        path = next((p for p in options if p.is_dir()), None)
        print(f"{env}: {path or 'missing'}")
        yield path


def review(cli, pcb, out, plan):
    sch = pcb.with_suffix(".kicad_sch")
    if not all(f.is_file() for f in (pcb, sch, pcb.with_suffix(".kicad_pro"))):
        sys.exit("Need matching .kicad_pro, .kicad_sch and .kicad_pcb in the project copy.")

    def run(*args):
        subprocess.run([cli, *args], check=True)

    if plan and plan.get("zones"):
        # Persist filled copper in generated boards only, before rendering or export.
        run("pcb", "drc", "--refill-zones", "--save-board", "-o", out / "refill.txt", pcb)
    for kind, check, src, flags in [
        ("sch", "erc", sch, []),
        ("pcb", "drc", pcb, ["--refill-zones", "--schematic-parity"]),
    ]:
        run(kind, check, "--severity-all", "--format", "json", *flags, "-o", out / f"{check}.json", src)
    run("sch", "export", "netlist", "--format", "kicadxml", "-o", out / "nets.xml", sch)
    run("sch", "export", "pdf", "-o", out / "schematic.pdf", sch)
    erc, drc = [json.loads((out / f"{s}.json").read_text(encoding="utf8")) for s in ("erc", "drc")]
    nets = ET.parse(out / "nets.xml").findall("./nets/net")
    nodes = sorted(
        (net.get("name"), n.get("ref"), n.get("pin")) for net in nets for n in net.findall("node")
    )
    problems = {
        "erc": sum(len(s["violations"]) for s in erc["sheets"]),
        "drc": len(drc["violations"]),
        "unconnected": len(drc["unconnected_items"]),
        "parity": len(drc["schematic_parity"]),
        "no_connected_net": not any(len(n.findall("node")) >= 2 for n in nets),
    }
    if plan is not None:
        expected = sorted(
            ("/" + net, ref, pin)
            for ref, part in plan["parts"].items()
            for pin, net in part["pins"].items()
        )
        problems["plan_mismatch"] = expected != nodes
    if plan and plan.get("zones"):
        saved = pcb.read_text(encoding="utf8")
        filled = [z for z in blocks(saved, "zone") if "(filled_polygon" in z]
        problems["unfilled_zone"] = any(
            not any(
                f'(net "/{z["net"]}")' in data and f'(layer "{z["layer"]}")' in data for data in filled
            )
            for z in plan["zones"]
        )
    if plan and any(p.get("side") == "back" for p in plan["parts"].values()):
        pos = out / "placement.csv"
        run("pcb", "export", "pos", "--side", "both", "--format", "csv", "--units", "mm", "-o", pos, pcb)
        with pos.open(encoding="utf8", newline="") as f:
            sides = {r["Ref"]: r["Side"] for r in csv.DictReader(f)}
        problems["wrong_side"] = any(
            sides.get(ref) != "bottom"
            for ref, part in plan["parts"].items()
            if part.get("side") == "back"
        )
    summary = {
        "counts": problems,
        "nets": len(nets),
        "ignored_checks": {
            k: [i["key"] for i in data.get("ignored_checks", [])]
            for k, data in [("erc", erc), ("drc", drc)]
        },
    }
    (out / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf8")
    print(summary, flush=True)
    for view, flags in [
        ("top", []),
        ("bottom", ["--side", "bottom"]),
        ("angle", ["--rotate", "-38,0,22"]),
    ]:
        run("pcb", "render", *flags, "-o", out / f"{view}.png", pcb)
    if any(problems.values()):
        sys.exit("Review findings in summary.json and reports. No fabrication ZIP generated.")


def export(cli, pcb, out, plan):
    fab = out / "fab"
    fab.mkdir()
    layers = [*copper_layers(plan), "F.Mask", "B.Mask", "F.Silkscreen", "B.Silkscreen", "Edge.Cuts"]
    for job, flags in [
        ("gerbers", ["--no-protel-ext", "--check-zones", "-l", ",".join(layers)]),
        ("drill", ["--format", "excellon"]),
    ]:
        subprocess.run([cli, "pcb", "export", job, *flags, "-o", str(fab) + os.sep, pcb], check=True)
    plots = sorted(fab.glob("*.gbr"))
    drills = sorted(fab.glob("*.drl"))
    expected = {"board-" + layer.replace(".", "_") + ".gbr" for layer in layers}
    if (
        {f.name for f in plots} != expected
        or not drills
        or not all(p.stat().st_size for p in plots + drills)
    ):
        sys.exit("Incomplete fabrication output. Inspect fab/.")
    for zone in plan.get("zones", []):
        filename = "board-" + zone["layer"].replace(".", "_") + ".gbr"
        data = (fab / filename).read_text(encoding="utf8")
        if f"%TO.N,/{zone['net']}*%\nG36*" not in data:
            sys.exit(f"Could not verify filled zone in {filename}. No ZIP generated.")
    with ZipFile(out / "board-fab.zip", "x", ZIP_DEFLATED) as z:
        for f in plots + drills:
            z.write(f, f.name)
    print("Inspect board-fab.zip in Gerber Viewer. No upload performed.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["doctor", "demo", "bar", "sensor", "build", "review"])
    parser.add_argument("source", nargs="?", type=Path, help="plan JSON for build, PCB copy for review")
    parser.add_argument("--out", type=Path, help="new directory only")
    parser.add_argument("--fab", action="store_true", help="demo/bar/sensor/build only, bare board")
    args = parser.parse_args()
    if (args.mode in ("build", "review")) != bool(args.source):
        parser.error("Supply a source only for build or review")
    if args.fab and args.mode not in ("demo", "bar", "sensor", "build"):
        parser.error("--fab requires demo, bar, sensor or build")
    cli = locate()
    if args.mode != "review":
        symbols, footprints, models = libraries(cli)
        if not symbols or not footprints or (args.mode == "doctor" and not models):
            sys.exit("Install KiCad libraries or set the missing KICAD10_*_DIR paths above.")
        if args.mode == "doctor":
            return
    if not args.out or args.out.exists():
        parser.error("Choose a fresh --out directory. Existing paths will not be overwritten.")
    out = args.out.resolve()
    out.mkdir(parents=True)
    plan = None
    if args.mode == "review":
        pcb = args.source.resolve()
    else:
        src = {"demo": HERE / "led.json", "sensor": HERE / "sensor.json"}.get(args.mode, args.source)
        plan = led_bar() if args.mode == "bar" else json.loads(src.read_text(encoding="utf8"))
        create(plan, out, symbols, footprints)
        (out / "plan.json").write_text(json.dumps(plan, indent=2), encoding="utf8")
        pcb = out / "board.kicad_pcb"
    if args.mode == "sensor":
        shutil.copyfile(HERE / "sensor.c", out / "sensor.c")
    review(cli, pcb, out, plan)
    if args.fab:
        export(cli, pcb, out, plan)
    print(f"Outputs: {out}. Check ignored rules, models, dimensions and physical parts.")


if __name__ == "__main__":
    main()

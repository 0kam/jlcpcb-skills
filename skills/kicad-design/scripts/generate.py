"""Generate a flat KiCad 10 schematic and routed layout from a local plan."""

import itertools
import json
import math
import re
from uuid import uuid4

FONT = "(effects (font (size 1.27 1.27)))"


def q(text):
    if not isinstance(text, str) or not text.isprintable() or "${" in text:
        raise ValueError(f"Invalid text: {text!r}")
    return json.dumps(text, ensure_ascii=False)


def number(n):
    if type(n) not in (int, float) or not math.isfinite(n):
        raise ValueError("Expected a finite coordinate")
    return f"{n:.6f}"


def xy(x, y):
    return f"{number(x)} {number(y)}"


def blocks(text, key):
    """Slice complete named S-expressions, ignoring quoted parentheses."""
    depth = 0
    for m in re.finditer(r'"(?:[^"\\]|\\.)*"|\(|\)', text):
        if m[0] == "(":
            if depth or text.startswith(key + " ", m.end()):
                if not depth:
                    start = m.start()
                depth += 1
        elif m[0] == ")" and depth:
            depth -= 1
            if not depth:
                yield text[start : m.end()]
    if depth:
        raise ValueError(f"Incomplete {key}")


def library_id(name):
    if not re.fullmatch(r"[\w+-][\w.+-]*:[\w+-][\w.+-]*", name):
        raise ValueError(f"Unsupported library ID: {name}")
    return name.split(":")


def symbol(folder, name):
    lib, part = library_id(name)
    text = (folder / f"{lib}.kicad_sym").read_text(encoding="utf8")
    pos = text.index(f'(symbol "{part}"')
    body = next(blocks(text[pos:], "symbol"))
    if "(extends " in body or re.search(r'_[2-9]_\d+"', body):
        raise ValueError(f"Use a non-derived single-unit symbol: {name}")
    return body.replace(q(part), q(name), 1)


def sheet_layout(count):
    # Keep a free strip below the grid for the drawing title block.
    for paper, cols, rows in [("A4", 4, 4), ("A3", 6, 6), ("A2", 9, 9), ("A1", 13, 13), ("A0", 18, 20)]:
        if count <= cols * rows:
            return q(paper), cols
    cols = math.ceil(math.sqrt(count))
    return f'"User" {math.ceil(cols * 60.96 + 55)} {math.ceil(cols * 38.1 + 80)}', cols


def schematic_part(ref, part, uid, root, body, index, cols):
    x, y = 50.8 + index % cols * 60.96, 50.8 + index // cols * 38.1
    fields, wires, pins = [], [], set()
    for key, value, dy in [
        ("Reference", ref, -15.24),
        ("Value", part["value"], -12.7),
        ("Footprint", part["footprint"], 0),
    ]:
        hidden = "(hide yes)" if not dy else ""
        fields.append(f'(property "{key}" {q(value)} (at {xy(x, y + dy)} 0) {hidden} {FONT})')
    for pin in blocks(body, "pin"):
        n = re.search(r'\(number "([^"]+)"', pin)[1]
        if n in pins:
            raise ValueError(f"Duplicate pin: {ref}.{n}")
        pins.add(n)
        px, py, angle = map(float, re.search(r"\(at ([^()]+)\)", pin)[1].split())
        dx, dy = {0: (-5.08, 0), 180: (5.08, 0), 90: (0, 5.08), 270: (0, -5.08)}[angle]
        a, b = xy(x + px, y - py), xy(x + px + dx, y - py + dy)
        net = q(part["pins"][n])
        wires.append(f'(wire (pts (xy {a})(xy {b}))(stroke(width 0)(type default))(uuid "{uuid4()}"))')
        justify = "right" if dx < 0 else "left"
        wires.append(
            f'(label {net} (at {b} 0)(effects(font(size 1.27 1.27))(justify {justify} bottom))(uuid "{uuid4()}"))'
        )
    if pins != set(part["pins"]):
        raise ValueError(f"Symbol pin mismatch: {ref}")
    return f'''(symbol (lib_id {q(part["symbol"])}) (at {xy(x, y)} 0) (unit 1)
      (in_bom yes)(on_board yes)(dnp no)(uuid "{uid}")
      {" ".join(fields)}
      (instances (project "board" (path "/{root}" (reference "{ref}") (unit 1)))))
      {" ".join(wires)}'''


def footprint(folder, ref, part, uid):
    name = part["footprint"]
    lib, fp = library_id(name)
    text = (folder / f"{lib}.pretty" / f"{fp}.kicad_mod").read_text(encoding="utf8")
    text = text[text.index("(layer ") :].rstrip()[:-1]
    angle = part.get("rotation", 0)
    if type(angle) is not int or angle not in (0, 90, 180, 270):
        raise ValueError(f"Use 0, 90, 180 or 270 degrees for {ref}")
    text = text.replace('(layer "F.Cu")', f'(layer "F.Cu")(at {xy(*part["at"])} {angle})', 1)
    text = re.sub(r'\(property "Reference" "[^"]*"', f'(property "Reference" "{ref}" (hide yes)', text)
    text = re.sub(r'\(property "Value" "[^"]*"', lambda _: f'(property "Value" {q(part["value"])}', text)
    found = set()
    for pad in list(blocks(text, "pad")):
        # KiCad stores pad centres relative to the footprint but pad angles
        # relative to the board. Preserve library pad rotations.
        original = pad
        if angle:
            at = re.search(r"\(at ([^()]+)\)", pad)
            px, py, *rotation = at[1].split()
            degrees = (float(rotation[0]) if rotation else 0) + angle
            pad = pad.replace(at[0], f"(at {px} {py} {degrees:g})", 1)
        n = pad.split('"')[1]
        if n:
            found.add(n)
            net = q("/" + part["pins"][n])
            pad = pad[:-1] + f"(net {net}))"
        text = text.replace(original, pad, 1)
    if found != set(part["pins"]):
        raise ValueError(f"Footprint pad mismatch: {ref}")
    return f'(footprint {q(name)} {text} (path "/{uid}")(sheetname "/")(sheetfile "board.kicad_sch"))'


def copper_layers(plan):
    if plan.get("layers", 2) == 2:
        return {"F.Cu": 0, "B.Cu": 2}
    if plan["layers"] == 4:
        return {"F.Cu": 0, "In1.Cu": 4, "In2.Cu": 6, "B.Cu": 2}
    raise ValueError("Use 2 or 4 copper layers")


def create(plan, out, symbols, footprints):
    if set(plan) - {"vias", "widths", "layers"} != {"size", "parts", "silk", "tracks"}:
        raise ValueError("Expected size, parts, silk, tracks and optional vias/widths/layers")
    if not plan["parts"] or any(n <= 0 for n in plan["size"]):
        raise ValueError("Need parts and positive board dimensions")
    for ref, part in plan["parts"].items():
        if set(part) - {"rotation"} != {"symbol", "footprint", "at", "pins", "value"}:
            raise ValueError(f"Unsupported or missing fields for {ref}")
        x, y = part["at"]
        if not (0 <= x <= plan["size"][0] and 0 <= y <= plan["size"][1]):
            raise ValueError(f"Footprint anchor outside board: {ref}")
    root = uuid4()
    libs, components = {}, []
    w, h = plan["size"]
    copper = copper_layers(plan)
    stack = "".join(f'({idx} "{name}" signal)' for name, idx in copper.items())
    board = [
        '(kicad_pcb (version 20260206)(generator "kicad_skills")',
        f'(layers {stack}(5 "F.SilkS" user "F.Silkscreen")(7 "B.SilkS" user "B.Silkscreen")(1 "F.Mask" user)(3 "B.Mask" user)(25 "Edge.Cuts" user))',
        f'(gr_rect (start 0 0)(end {xy(w, h)})(stroke(width 0.05)(type default))(fill no)(layer "Edge.Cuts"))',
    ]
    nets = {v for p in plan["parts"].values() for v in p["pins"].values()}
    for net in sorted(nets):
        if not re.fullmatch("[A-Za-z0-9_]+", net):
            raise ValueError(f"Invalid net: {net}")
    paper, cols = sheet_layout(len(plan["parts"]))
    for i, (ref, part) in enumerate(plan["parts"].items()):
        if not re.fullmatch("[A-Za-z]+[0-9]+", ref):
            raise ValueError("Use numbered references")
        uid, name = uuid4(), part["symbol"]
        if name not in libs:
            libs[name] = symbol(symbols, name)
        components.append(schematic_part(ref, part, uid, root, libs[name], i, cols))
        board.append(footprint(footprints, ref, part, uid))
    for text, x, y in plan["silk"]:
        board.append(
            f'(gr_text {q(text)} (at {xy(x, y)})(layer "F.SilkS")(effects(font(size 1 1)(thickness 0.18))))'
        )
    widths = plan.get("widths", {})
    for net, width in widths.items():
        if net not in nets or float(number(width)) <= 0:
            raise ValueError(f"Invalid width or net: {net}")
    for net, x, y, diameter, drill in plan.get("vias", []):
        if net not in nets or not 0 < drill < diameter or not (0 < x < w and 0 < y < h):
            raise ValueError(f"Invalid through via: {net}")
        board.append(
            f"(via (at {xy(x, y)})(size {number(diameter)})(drill {number(drill)})"
            f'(layers "F.Cu" "B.Cu")(net "/{net}"))'
        )
    for net, layer, *points in plan["tracks"]:
        if net not in nets or layer not in copper or len(points) < 2:
            raise ValueError("Invalid track")
        for a, b in itertools.pairwise(points):
            board.append(
                f'(segment(start {xy(*a)})(end {xy(*b)})(width {number(widths.get(net, 0.3))})(layer "{layer}")(net "/{net}"))'
            )
    schematic = f'''(kicad_sch (version 20251024)(generator "kicad_skills")(uuid "{root}")
      (paper {paper})(lib_symbols {" ".join(libs.values())})
      {" ".join(components)} (sheet_instances(path "/" (page "1"))))'''
    (out / "board.kicad_pro").write_text("{}\n")
    (out / "board.kicad_sch").write_text(schematic, encoding="utf8")
    (out / "board.kicad_pcb").write_text("\n".join(board + [")"]), encoding="utf8")

#!/usr/bin/env python3
"""
Clash Detection 3D Multidisciplinar sobre modelos IFC (ISO 16739 / ISO 19650).
Extrai bounding boxes 3D exatas de todos os IfcFacetedBrep / IfcCartesianPoint por disciplina
e detecta interferências geométricas reais entre disciplinas distintas.
"""
import argparse
import json
import re
from pathlib import Path

INTERDISCIPLINARY_PAIRS = {
    ("EST", "HID"),
    ("FUN", "HID"),
    ("CER", "HID"),
    ("ARQ", "HID"),
    ("EST", "PAV"),
    ("FUN", "PAV"),
    ("CER", "PAV"),
}


def parse_ifc_bboxes(ifc_path: Path):
    text = ifc_path.read_text(errors="replace")
    points = {}
    for m in re.finditer(r"#(\d+)=IFCCARTESIANPOINT\(\(([^)]+)\)\);", text):
        coords = [float(x) for x in m.group(2).split(",")]
        if len(coords) >= 3:
            points[int(m.group(1))] = (coords[0], coords[1], coords[2])

    polyloops = {}
    for m in re.finditer(r"#(\d+)=IFCPOLYLOOP\(\(([^)]+)\)\);", text):
        polyloops[int(m.group(1))] = [int(x.strip()[1:]) for x in m.group(2).split(",") if x.strip().startswith("#")]

    bounds = {}
    for m in re.finditer(r"#(\d+)=IFCFACEOUTERBOUND\(#(\d+),", text):
        bounds[int(m.group(1))] = int(m.group(2))

    faces = {}
    for m in re.finditer(r"#(\d+)=IFCFACE\(\(([^)]+)\)\);", text):
        faces[int(m.group(1))] = [int(x.strip()[1:]) for x in m.group(2).split(",") if x.strip().startswith("#")]

    shells = {}
    for m in re.finditer(r"#(\d+)=IFCCLOSEDSHELL\(\(([^)]+)\)\);", text):
        shells[int(m.group(1))] = [int(x.strip()[1:]) for x in m.group(2).split(",") if x.strip().startswith("#")]

    breps = {}
    for m in re.finditer(r"#(\d+)=IFCFACETEDBREP\(#(\d+)\);", text):
        breps[int(m.group(1))] = int(m.group(2))

    reps = {}
    for m in re.finditer(r"#(\d+)=IFCSHAPEREPRESENTATION\([^,]*,[^,]*,[^,]*,\((#\d+)\)\);", text):
        reps[int(m.group(1))] = int(m.group(2)[1:])

    shapes = {}
    for m in re.finditer(r"#(\d+)=IFCPRODUCTDEFINITIONSHAPE\([^,]*,[^,]*,\((#\d+)\)\);", text):
        shapes[int(m.group(1))] = int(m.group(2)[1:])

    elements = []
    ent_pat = re.compile(
        r"#(\d+)=(IFCWALL|IFCBEAM|IFCCOLUMN|IFCSLAB|IFCFOOTING|IFCPILE|IFCRAILING|IFCDOOR|IFCMEMBER|IFCFLOWSEGMENT|IFCBUILDINGELEMENTPROXY)\(([^;]+)\);"
    )
    for m in ent_pat.finditer(text):
        eid = int(m.group(1))
        etype = m.group(2)
        args = m.group(3)
        # Extract name, object_type (discipline), shape ref
        parts = []
        cur = []
        in_q = False
        for ch in args:
            if ch == "'":
                in_q = not in_q
                cur.append(ch)
            elif ch == "," and not in_q:
                parts.append("".join(cur))
                cur = []
            else:
                cur.append(ch)
        parts.append("".join(cur))
        name = parts[2].strip("'") if len(parts) > 2 else f"Elem_{eid}"
        disc = parts[4].strip("'") if len(parts) > 4 and parts[4] != "$" else "GEN"
        shape_ref = int(parts[6][1:]) if len(parts) > 6 and parts[6].startswith("#") else None
        if not shape_ref or shape_ref not in shapes:
            continue
        rep_id = shapes[shape_ref]
        brep_id = reps.get(rep_id)
        shell_id = breps.get(brep_id)
        if not shell_id or shell_id not in shells:
            continue

        minx = miny = minz = float("inf")
        maxx = maxy = maxz = float("-inf")
        has_pts = False
        for fid in shells[shell_id]:
            for bid in faces.get(fid, []):
                pl_id = bounds.get(bid)
                for pid in polyloops.get(pl_id, []):
                    pt = points.get(pid)
                    if pt:
                        has_pts = True
                        x, y, z = pt
                        if x < minx: minx = x
                        if y < miny: miny = y
                        if z < minz: minz = z
                        if x > maxx: maxx = x
                        if y > maxy: maxy = y
                        if z > maxz: maxz = z
        if has_pts:
            elements.append({
                "id": eid,
                "ifc_class": etype,
                "discipline": disc,
                "name": name,
                "bbox": [round(minx, 3), round(miny, 3), round(minz, 3), round(maxx, 3), round(maxy, 3), round(maxz, 3)],
            })
    return elements


def detect_clashes(elements, tolerance: float = 0.02):
    clashes = []
    n = len(elements)
    for i in range(n):
        a = elements[i]
        ax0, ay0, az0, ax1, ay1, az1 = a["bbox"]
        for j in range(i + 1, n):
            b = elements[j]
            pair = tuple(sorted((a["discipline"], b["discipline"])))
            if pair not in INTERDISCIPLINARY_PAIRS:
                continue
            bx0, by0, bz0, bx1, by1, bz1 = b["bbox"]
            ox = min(ax1, bx1) - max(ax0, bx0)
            oy = min(ay1, by1) - max(ay0, by0)
            oz = min(az1, bz1) - max(az0, bz0)
            if ox > tolerance and oy > tolerance and oz > tolerance:
                vol = round(ox * oy * oz, 4)
                severity = "CRITICO" if "HID" in pair and ("EST" in pair or "FUN" in pair) else "ALTO"
                clashes.append({
                    "pair": f"{pair[0]} x {pair[1]}",
                    "severity": severity,
                    "elem_a": {"id": a["id"], "discipline": a["discipline"], "class": a["ifc_class"], "name": a["name"]},
                    "elem_b": {"id": b["id"], "discipline": b["discipline"], "class": b["ifc_class"], "name": b["name"]},
                    "overlap_m": [round(ox, 3), round(oy, 3), round(oz, 3)],
                    "overlap_vol_m3": vol,
                    "center": [
                        round((max(ax0, bx0) + min(ax1, bx1)) / 2, 3),
                        round((max(ay0, by0) + min(ay1, by1)) / 2, 3),
                        round((max(az0, bz0) + min(az1, bz1)) / 2, 3),
                    ],
                })
    clashes.sort(key=lambda c: (0 if c["severity"] == "CRITICO" else 1, -c["overlap_vol_m3"]))
    return clashes


def main():
    ap = argparse.ArgumentParser(description="Clash Detection 3D Multidisciplinar em IFC")
    ap.add_argument("--ifc", required=True, help="Arquivo .ifc")
    ap.add_argument("--out-json", required=True, help="JSON de saída com relatório de clashes e bboxes")
    ap.add_argument("--tolerance", type=float, default=0.05, help="Tolerância mínima de sobreposição em metros (padrão 0.05m)")
    args = ap.parse_args()

    elements = parse_ifc_bboxes(Path(args.ifc))
    clashes = detect_clashes(elements, tolerance=args.tolerance)
    out = {
        "ifc_file": Path(args.ifc).name,
        "total_elements": len(elements),
        "tolerance_m": args.tolerance,
        "total_clashes": len(clashes),
        "critical_clashes": sum(1 for c in clashes if c["severity"] == "CRITICO"),
        "high_clashes": sum(1 for c in clashes if c["severity"] == "ALTO"),
        "clashes": clashes[:200],
        "elements": elements,
    }
    Path(args.out_json).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out_json).write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Clash Detection 3D concluído: {len(elements)} elementos | {len(clashes)} interferências ({out['critical_clashes']} críticas, {out['high_clashes']} altas)")


if __name__ == "__main__":
    main()

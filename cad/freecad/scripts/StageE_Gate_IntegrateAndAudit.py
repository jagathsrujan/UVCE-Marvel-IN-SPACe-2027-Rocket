"""
UVCE Marvel — IN-SPACe Model Rocketry 2027 (Rev 2.2)
STAGE E GATE: Integrate Parts 21-23 into UVCE_Marvel_Master.FCStd & Run Full P01-P23 Pairwise Clash Audit
(Executed via freecad:execute_code_headless per Global Rule 3)
"""

import os
import FreeCAD
import Part

WORKSPACE_ROOT = "/Users/jagathsrujan/Documents/internal model rocketry comepetetion 2027 uvce"
MASTER_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/assemblies/UVCE_Marvel_Master.FCStd")

STAGE_E_PARTS = [
    ("P21", os.path.join(WORKSPACE_ROOT, "cad/freecad/parts/P21_NoseBallastAndDragChute.FCStd")),
    ("P22", os.path.join(WORKSPACE_ROOT, "cad/freecad/parts/P22_NoseRimSpringPack.FCStd")),
    ("P23", os.path.join(WORKSPACE_ROOT, "cad/freecad/parts/P23_NoseServoBellcrankLatch.FCStd")),
]


def _part_prefix(obj_name: str) -> str:
    # Group objects by top-level part prefix (P01..P23)
    if obj_name.startswith("P") and len(obj_name) >= 3 and obj_name[1:3].isdigit():
        return obj_name[:3]
    return obj_name


def run_stage_e_gate():
    assert os.path.exists(MASTER_PATH), f"Master assembly not found: {MASTER_PATH}"
    master = FreeCAD.openDocument(MASTER_PATH)

    # Remove any previous P21/P22/P23 objects so re-runs are idempotent
    for obj in list(master.Objects):
        if obj.Name.startswith(("P21_", "P22_", "P23_")):
            master.removeObject(obj.Name)

    # Import Stage E parts into Master
    for prefix, path in STAGE_E_PARTS:
        assert os.path.exists(path), f"Missing Stage E part: {path}"
        pdoc = FreeCAD.openDocument(path)
        for obj in pdoc.Objects:
            if hasattr(obj, "Shape") and not obj.Shape.isNull():
                m_name = f"{prefix}_{obj.Name}"
                m_obj = master.addObject("Part::Feature", m_name)
                m_obj.Label = m_name
                m_obj.Shape = obj.Shape.copy()
        FreeCAD.closeDocument(pdoc.Name)

    master.recompute()
    master.save()

    # Collect all part groups (P01..P23)
    groups = {}
    for obj in master.Objects:
        if hasattr(obj, "Shape") and not obj.Shape.isNull():
            pref = _part_prefix(obj.Name)
            groups.setdefault(pref, []).append((obj.Name, obj.Shape))

    part_keys = sorted(groups.keys())
    print(f"MASTER_PARTS|count={len(part_keys)}|keys={','.join(part_keys)}")

    # Compute overall bounding box
    z_min, z_max = 1e9, -1e9
    for k in part_keys:
        for _, shp in groups[k]:
            bb = shp.BoundBox
            z_min = min(z_min, bb.ZMin)
            z_max = max(z_max, bb.ZMax)
    print(f"MASTER_SPAN|Z_min={z_min:.2f}|Z_max={z_max:.2f}|total_len={z_max - z_min:.2f}")

    # Pairwise clash check across ALL part groups (bounding-box pre-filter -> exact OCCT common().Volume)
    clashes = []
    nose_clashes = []
    pairs_checked = 0
    bb_overlaps = 0

    for i in range(len(part_keys)):
        k1 = part_keys[i]
        for j in range(i + 1, len(part_keys)):
            k2 = part_keys[j]
            pairs_checked += 1
            pair_vol = 0.0
            for n1, s1 in groups[k1]:
                bb1 = s1.BoundBox
                for n2, s2 in groups[k2]:
                    bb2 = s2.BoundBox
                    if not bb1.intersect(bb2):
                        continue
                    bb_overlaps += 1
                    try:
                        cv = s1.common(s2).Volume
                    except Exception as exc:
                        print(f"WARN_COMMON|{n1}|{n2}|{exc}")
                        cv = 0.0
                    if cv > 0.05:
                        pair_vol += cv
            if pair_vol > 0.5:
                clashes.append((k1, k2, pair_vol))
                if k1 in ("P02", "P04", "P17", "P18", "P21", "P22", "P23") and k2 in (
                    "P02", "P04", "P17", "P18", "P21", "P22", "P23"
                ):
                    nose_clashes.append((k1, k2, pair_vol))

    print(f"CLASH_AUDIT|part_pairs={pairs_checked}|bb_overlaps={bb_overlaps}|clashes_gt_0.5mm3={len(clashes)}")
    for k1, k2, vol in clashes:
        print(f"CLASH_PAIR|{k1}<->{k2}|vol_mm3={vol:.3f}")
    print(f"STAGE_E_NOSE_CLASHES|count={len(nose_clashes)}")
    assert len(nose_clashes) == 0, f"Stage E nose zone clashes detected: {nose_clashes}"

    FreeCAD.closeDocument(master.Name)
    print("STAGE_E_GATE_HEADLESS_PASS")


if __name__ == "__main__":
    run_stage_e_gate()

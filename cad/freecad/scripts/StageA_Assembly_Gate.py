"""
UVCE Marvel — IN-SPACe Model Rocketry 2027 (Rev 2.2)
STAGE A GATE: Master Airframe Assembly & Pairwise Clash + Concentricity Verifier
Assembles P01..P04 into cad/freecad/assemblies/UVCE_Marvel_Master.FCStd
"""

import itertools
import math
import os
import FreeCAD
import Part

WORKSPACE_ROOT = "/Users/jagathsrujan/Documents/internal model rocketry comepetetion 2027 uvce"
PARTS_DIR = os.path.join(WORKSPACE_ROOT, "cad/freecad/parts")
MASTER_ASM_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/assemblies/UVCE_Marvel_Master.FCStd")

STAGE_A_SPECS = [
    ("P01_LowerBodyTube_PVC", (0.86, 0.88, 0.90), 0, 1.39),
    ("P02_UpperBodyTube_PVC", (0.86, 0.88, 0.90), 0, 1.39),
    ("P03_AvionicsCoupler_G10", (0.88, 0.72, 0.25), 0, 1.85),
    ("P04_NoseCone_Fiberglass", (0.88, 0.72, 0.25), 30, 1.85),
]


def _gauge_pin(dia: float, z_pos: float, az_deg: float, r_start: float = 68.0, r_end: float = 88.0) -> Part.Shape:
    rad = math.radians(az_deg)
    u = FreeCAD.Vector(math.cos(rad), math.sin(rad), 0.0)
    return Part.makeCylinder(dia / 2.0, r_end - r_start, FreeCAD.Vector(r_start * u.x, r_start * u.y, z_pos), u)


def build_stage_a_master():
    if "UVCE_Marvel_Master" in FreeCAD.listDocuments():
        FreeCAD.closeDocument("UVCE_Marvel_Master")

    asm_doc = FreeCAD.newDocument("UVCE_Marvel_Master")
    shapes = {}
    total_mass_g = 0.0

    for part_id, color_rgb, transparency, density in STAGE_A_SPECS:
        part_fcstd = os.path.join(PARTS_DIR, f"{part_id}.FCStd")
        assert os.path.exists(part_fcstd), f"Missing part file: {part_fcstd}"
        was_open = part_id in FreeCAD.listDocuments()
        src_doc = FreeCAD.getDocument(part_id) if was_open else FreeCAD.openDocument(part_fcstd)
        src_obj = src_doc.getObject(part_id)
        assert src_obj is not None, f"Object {part_id} missing inside {part_fcstd}"
        shp = src_obj.Shape.copy()
        if not was_open:
            FreeCAD.closeDocument(src_doc.Name)

        obj = asm_doc.addObject("Part::Feature", part_id)
        obj.Label = part_id
        obj.Shape = shp
        if FreeCAD.GuiUp and obj.ViewObject is not None:
            obj.ViewObject.ShapeColor = color_rgb
            obj.ViewObject.Transparency = transparency

        shapes[part_id] = shp
        mass_g = (shp.Volume / 1000.0) * density
        total_mass_g += mass_g
        bb = shp.BoundBox
        print(f"ASM_PART|{part_id}|Z=[{bb.ZMin:.2f},{bb.ZMax:.2f}]|mass_g={mass_g:.1f}")

    asm_doc.recompute()

    # 1. Verify total Stage A airframe axial span Z = 0.00 -> 1650.00 mm & PVC stack = 1400.00 mm
    compound = Part.makeCompound(list(shapes.values()))
    abb = compound.BoundBox
    pvc_span = (shapes["P01_LowerBodyTube_PVC"].BoundBox.ZLength
                + shapes["P02_UpperBodyTube_PVC"].BoundBox.ZLength)
    print(
        f"STAGE_A_ENVELOPE|X=[{abb.XMin:.2f},{abb.XMax:.2f}]|Y=[{abb.YMin:.2f},{abb.YMax:.2f}]"
        f"|Z=[{abb.ZMin:.2f},{abb.ZMax:.2f}]|PVC_total_mm={pvc_span:.2f}|StageA_mass_g={total_mass_g:.1f}"
    )
    assert abs(abb.ZMin - 0.00) <= 0.05, f"Stage A ZMin={abb.ZMin}"
    assert abs(abb.ZMax - 1650.00) <= 0.05, f"Stage A ZMax={abb.ZMax}"
    assert abs(pvc_span - 1400.00) <= 0.05, f"PVC span={pvc_span}"

    # 2. Pairwise boolean common() clash checks across all 6 pairs (must be 0.00 mm^3)
    for p_a, p_b in itertools.combinations([s[0] for s in STAGE_A_SPECS], 2):
        common_shp = shapes[p_a].common(shapes[p_b])
        clash_mm3 = common_shp.Volume
        print(f"CLASH_CHECK|{p_a}<->{p_b}|vol_mm3={clash_mm3:.4f}")
        assert clash_mm3 <= 1e-4, f"CLASH DETECTED between {p_a} and {p_b}: {clash_mm3:.4f} mm^3"

    # 3. Cross-part gauge-pin concentricity verification (0.02 mm under nominal hole diameter)
    gauge_tests = [
        ("Z=275_NoseLatch_90", 4.18, 275.0, 90.0, ("P02_UpperBodyTube_PVC", "P04_NoseCone_Fiberglass")),
        ("Z=275_NoseLatch_270", 4.18, 275.0, 270.0, ("P02_UpperBodyTube_PVC", "P04_NoseCone_Fiberglass")),
        ("Z=805_CouplerLock_45", 4.18, 805.0, 45.0, ("P02_UpperBodyTube_PVC", "P03_AvionicsCoupler_G10")),
        ("Z=805_CouplerLock_135", 4.18, 805.0, 135.0, ("P02_UpperBodyTube_PVC", "P03_AvionicsCoupler_G10")),
        ("Z=805_CouplerLock_225", 4.18, 805.0, 225.0, ("P02_UpperBodyTube_PVC", "P03_AvionicsCoupler_G10")),
        ("Z=805_CouplerLock_315", 4.18, 805.0, 315.0, ("P02_UpperBodyTube_PVC", "P03_AvionicsCoupler_G10")),
        ("Z=825_ArmingPort_180", 11.98, 825.0, 180.0, ("P02_UpperBodyTube_PVC", "P03_AvionicsCoupler_G10")),
        ("Z=875_ShearPin_0", 3.18, 875.0, 0.0, ("P01_LowerBodyTube_PVC", "P03_AvionicsCoupler_G10")),
        ("Z=875_ShearPin_90", 3.18, 875.0, 90.0, ("P01_LowerBodyTube_PVC", "P03_AvionicsCoupler_G10")),
        ("Z=875_ShearPin_180", 3.18, 875.0, 180.0, ("P01_LowerBodyTube_PVC", "P03_AvionicsCoupler_G10")),
        ("Z=875_ShearPin_270", 3.18, 875.0, 270.0, ("P01_LowerBodyTube_PVC", "P03_AvionicsCoupler_G10")),
        ("Z=935_RBFPort_135", 7.98, 935.0, 135.0, ("P01_LowerBodyTube_PVC", "P03_AvionicsCoupler_G10")),
    ]
    for label, g_dia, z_pos, az, part_pair in gauge_tests:
        pin = _gauge_pin(g_dia, z_pos, az)
        inter = sum(shapes[pid].common(pin).Volume for pid in part_pair)
        print(f"CONCENTRIC_CHECK|{label}|gauge_dia={g_dia:.2f}|interference_mm3={inter:.4f}")
        assert inter <= 1e-4, f"Concentricity misalignment on {label}: {inter:.4f} mm^3"

    os.makedirs(os.path.dirname(MASTER_ASM_PATH), exist_ok=True)
    asm_doc.saveAs(MASTER_ASM_PATH)
    print(f"SAVED_MASTER_ASM|{MASTER_ASM_PATH}")
    return asm_doc


if __name__ == "__main__":
    build_stage_a_master()

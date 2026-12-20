"""
UVCE Marvel — IN-SPACe Model Rocketry 2027 (Rev 2.2)
STAGE B GATE: Master Rocket Assembly (Parts 01 - 13), Full Pairwise Clash Matrix & Concentricity Verifier
Assembles P01..P13 (20 color-coded objects) into cad/freecad/assemblies/UVCE_Marvel_Master.FCStd
"""

import itertools
import math
import os
import FreeCAD
import Part

WORKSPACE_ROOT = "/Users/jagathsrujan/Documents/internal model rocketry comepetetion 2027 uvce"
PARTS_DIR = os.path.join(WORKSPACE_ROOT, "cad/freecad/parts")
MASTER_ASM_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/assemblies/UVCE_Marvel_Master.FCStd")

# (part_group_id, fcstd_stem, src_obj_name, asm_obj_name, color_rgb, transparency, density_g_cm3)
STAGE_AB_OBJECT_SPECS = [
    # Stage A (Parts 01 - 04)
    ("P01", "P01_LowerBodyTube_PVC", "P01_LowerBodyTube_PVC", "P01_LowerBodyTube_PVC", (0.86, 0.88, 0.90), 0, 1.39),
    ("P02", "P02_UpperBodyTube_PVC", "P02_UpperBodyTube_PVC", "P02_UpperBodyTube_PVC", (0.86, 0.88, 0.90), 0, 1.39),
    ("P03", "P03_AvionicsCoupler_G10", "P03_AvionicsCoupler_G10", "P03_AvionicsCoupler_G10", (0.88, 0.72, 0.25), 0, 1.85),
    ("P04", "P04_NoseCone_Fiberglass", "P04_NoseCone_Fiberglass", "P04_NoseCone_Fiberglass", (0.88, 0.72, 0.25), 30, 1.85),
    # Stage B (Parts 05 - 13)
    ("P05", "P05_MotorMountTube_FG", "P05_MotorMountTube_FG", "P05_MotorMountTube_FG", (0.88, 0.72, 0.25), 0, 1.85),
    ("P06", "P06_AftThrustLipFlange_Al", "P06_AftThrustLipFlange_Al", "P06_AftThrustLipFlange_Al", (0.72, 0.76, 0.82), 0, 2.70),
    ("P07", "P07_MotorRetentionCap_Al", "P07_MotorRetentionCap_Al", "P07_MotorRetentionCap_Al", (0.72, 0.76, 0.82), 0, 2.70),
    ("P08", "P08_AftThrustRing_Ply", "P08_AftThrustRing_Ply", "P08_AftThrustRing_Ply", (0.78, 0.60, 0.38), 0, 0.63),
    ("P09", "P09_MiddleCenteringRing_Ply", "P09_MiddleCenteringRing_Ply", "P09_MiddleCenteringRing_Ply", (0.78, 0.60, 0.38), 0, 0.63),
    ("P10", "P10_FwdThrustRing_Ply", "P10_FwdThrustRing_Ply", "P10_FwdThrustRing_Ply", (0.78, 0.60, 0.38), 0, 0.63),
    ("P11", "P11_FwdThrustBulkheadAndTieRods", "FwdThrustBulkhead_Ply", "P11_FwdThrustBulkhead_Ply", (0.78, 0.60, 0.38), 0, 0.63),
    ("P11", "P11_FwdThrustBulkheadAndTieRods", "FwdThrustPlate_Al", "P11_FwdThrustPlate_Al", (0.72, 0.76, 0.82), 0, 2.70),
    ("P11", "P11_FwdThrustBulkheadAndTieRods", "TieRods_4xM6_SS", "P11_TieRods_4xM6_SS", (0.42, 0.45, 0.50), 0, 7.85),
    ("P12", "P12_FinSet_4x_Al", "P12_TrapezoidalFin_Al_0deg", "P12_TrapezoidalFin_Al_0deg", (0.72, 0.76, 0.82), 0, 2.70),
    ("P12", "P12_FinSet_4x_Al", "P12_TrapezoidalFin_Al_90deg", "P12_TrapezoidalFin_Al_90deg", (0.72, 0.76, 0.82), 0, 2.70),
    ("P12", "P12_FinSet_4x_Al", "P12_TrapezoidalFin_Al_180deg", "P12_TrapezoidalFin_Al_180deg", (0.72, 0.76, 0.82), 0, 2.70),
    ("P12", "P12_FinSet_4x_Al", "P12_TrapezoidalFin_Al_270deg", "P12_TrapezoidalFin_Al_270deg", (0.72, 0.76, 0.82), 0, 2.70),
    ("P13", "P13_FinLBracketsAndRailButtons", "FinLAngles_8x_Al", "P13_FinLAngles_8x_Al", (0.72, 0.76, 0.82), 0, 2.70),
    ("P13", "P13_FinLBracketsAndRailButtons", "RailButtons_1010_2x_Delrin", "P13_RailButtons_1010_2x_Delrin", (0.15, 0.68, 0.55), 0, 1.42),
    ("P13", "P13_FinLBracketsAndRailButtons", "FwdRailBackingBlock_Ply", "P13_FwdRailBackingBlock_Ply", (0.78, 0.60, 0.38), 0, 0.63),
]


def _radial_pin(dia: float, z_pos: float, az_deg: float, r_start: float = 64.0, r_end: float = 94.0) -> Part.Shape:
    rad = math.radians(az_deg)
    u = FreeCAD.Vector(math.cos(rad), math.sin(rad), 0.0)
    return Part.makeCylinder(dia / 2.0, r_end - r_start, FreeCAD.Vector(r_start * u.x, r_start * u.y, z_pos), u)


def apply_gui_styles(asm_doc):
    if not FreeCAD.GuiUp:
        return
    for _, _, _, asm_obj_name, color_rgb, transparency, _ in STAGE_AB_OBJECT_SPECS:
        obj = asm_doc.getObject(asm_obj_name)
        if obj is not None and obj.ViewObject is not None:
            obj.ViewObject.ShapeColor = color_rgb
            obj.ViewObject.Transparency = transparency
            obj.ViewObject.Deviation = 0.08
            obj.ViewObject.AngularDeflection = 7.5


def build_stage_b_master():
    if "UVCE_Marvel_Master" in FreeCAD.listDocuments():
        FreeCAD.closeDocument("UVCE_Marvel_Master")

    asm_doc = FreeCAD.newDocument("UVCE_Marvel_Master")
    obj_shapes = {}
    part_group_shapes = {}
    part_group_masses = {}
    opened_cache = {}

    for p_grp, fcstd_stem, src_name, asm_name, color_rgb, transparency, density in STAGE_AB_OBJECT_SPECS:
        fcstd_path = os.path.join(PARTS_DIR, f"{fcstd_stem}.FCStd")
        assert os.path.exists(fcstd_path), f"Missing part file: {fcstd_path}"
        if fcstd_stem not in opened_cache:
            was_open = fcstd_stem in FreeCAD.listDocuments()
            sdoc = FreeCAD.getDocument(fcstd_stem) if was_open else FreeCAD.openDocument(fcstd_path)
            opened_cache[fcstd_stem] = (sdoc, was_open)
        sdoc, _ = opened_cache[fcstd_stem]
        sobj = sdoc.getObject(src_name)
        assert sobj is not None, f"Object {src_name} not found inside {fcstd_path}"
        shp = sobj.Shape.copy()

        obj = asm_doc.addObject("Part::Feature", asm_name)
        obj.Label = asm_name
        obj.Shape = shp
        obj_shapes[asm_name] = shp
        part_group_shapes.setdefault(p_grp, []).append(shp)

        mass_g = (shp.Volume / 1000.0) * density
        part_group_masses[p_grp] = part_group_masses.get(p_grp, 0.0) + mass_g
        bb = shp.BoundBox
        print(f"ASM_OBJ|{p_grp}|{asm_name}|Z=[{bb.ZMin:.2f},{bb.ZMax:.2f}]|mass_g={mass_g:.1f}")

    for fcstd_stem, (sdoc, was_open) in opened_cache.items():
        if not was_open:
            FreeCAD.closeDocument(sdoc.Name)

    asm_doc.recompute()
    apply_gui_styles(asm_doc)

    # 1. Envelope verification across all 20 objects (P01..P13)
    full_compound = Part.makeCompound(list(obj_shapes.values()))
    abb = full_compound.BoundBox
    total_cad_mass_g = sum(part_group_masses.values())
    print(
        f"STAGE_AB_ENVELOPE|objects={len(obj_shapes)}|parts={len(part_group_shapes)}"
        f"|X=[{abb.XMin:.2f},{abb.XMax:.2f}]|Y=[{abb.YMin:.2f},{abb.YMax:.2f}]|Z=[{abb.ZMin:.2f},{abb.ZMax:.2f}]"
        f"|total_cad_mass_g={total_cad_mass_g:.1f}"
    )
    assert abs(abb.ZMin - 0.00) <= 0.15, f"Assembly ZMin mismatch: {abb.ZMin}"
    assert abs(abb.ZMax - 1664.00) <= 0.15, f"Assembly ZMax mismatch (aft M6 tie-rod tip 1664): {abb.ZMax}"
    assert abs(abb.XMax - 342.50) <= 0.15 and abs(abb.YMax - 342.50) <= 0.15, "Fin tip span mismatch!"

    # 2. Full 190-pair object-level AND 78-pair part-level common().Volume clash audit
    max_obj_clash = 0.0
    clash_pairs = []
    obj_names = [s[3] for s in STAGE_AB_OBJECT_SPECS]
    for a_name, b_name in itertools.combinations(obj_names, 2):
        # Fast bounding-box pre-filter before exact OCCT boolean common()
        if not obj_shapes[a_name].BoundBox.intersect(obj_shapes[b_name].BoundBox):
            vol = 0.0
        else:
            vol = obj_shapes[a_name].common(obj_shapes[b_name]).Volume
        if vol > max_obj_clash:
            max_obj_clash = vol
        if vol > 1e-4:
            clash_pairs.append((a_name, b_name, vol))

    part_compounds = {k: Part.makeCompound(v) for k, v in part_group_shapes.items()}
    part_ids = sorted(part_compounds.keys())
    max_part_clash = 0.0
    for pa, pb in itertools.combinations(part_ids, 2):
        if not part_compounds[pa].BoundBox.intersect(part_compounds[pb].BoundBox):
            pvol = 0.0
        else:
            pvol = part_compounds[pa].common(part_compounds[pb]).Volume
        if pvol > max_part_clash:
            max_part_clash = pvol
        print(f"PART_CLASH|{pa}<->{pb}|vol_mm3={pvol:.6f}")

    print(
        f"CLASH_MATRIX_SUMMARY|object_pairs={len(obj_names)*(len(obj_names)-1)//2}"
        f"|part_pairs={len(part_ids)*(len(part_ids)-1)//2}"
        f"|max_obj_clash_mm3={max_obj_clash:.6f}|max_part_clash_mm3={max_part_clash:.6f}"
        f"|violations={len(clash_pairs)}"
    )
    assert len(clash_pairs) == 0, f"CLASH VIOLATIONS DETECTED: {clash_pairs}"

    # 3. Global Rule 8 Interior Bore Audits:
    #    - Motor Bore: Z = 1337.00 -> 1650.00 mm, ID = 94.00 mm (R = 47.00 mm)
    #    - Payload Bore: Z = 300.00 -> 750.00 mm, ID = 157.00 mm (R = 78.50 mm)
    motor_bore = Part.makeCylinder(
        47.00 - 1e-3, 313.00 - 2e-3, FreeCAD.Vector(0.0, 0.0, 1337.00 + 1e-3), FreeCAD.Vector(0.0, 0.0, 1.0)
    )
    payload_bore = Part.makeCylinder(
        78.50 - 1e-3, 450.00, FreeCAD.Vector(0.0, 0.0, 300.00), FreeCAD.Vector(0.0, 0.0, 1.0)
    )
    motor_intrusion = full_compound.common(motor_bore).Volume
    payload_intrusion = full_compound.common(payload_bore).Volume
    print(f"BORE_AUDIT|motor_bore_94mm_intrusion_mm3={motor_intrusion:.6f}|payload_bore_157mm_intrusion_mm3={payload_intrusion:.6f}")
    assert motor_intrusion <= 1e-4, f"Motor bore intrusion: {motor_intrusion:.6f} mm^3"
    assert payload_intrusion <= 1e-4, f"Payload bore intrusion: {payload_intrusion:.6f} mm^3"

    # 4. Stage B Fastener Concentricity Gauge-Pin Checks
    #    4a. 4x M5 Retention Cap bolts (Ø4.18 mm tap gauge through P06 + P07 @ Ø104 BCD, 0/90/180/270 deg)
    for az in (0.0, 90.0, 180.0, 270.0):
        rad = math.radians(az)
        pin = Part.makeCylinder(
            4.18 / 2.0, 12.0, FreeCAD.Vector(52.0 * math.cos(rad), 52.0 * math.sin(rad), 1649.0), FreeCAD.Vector(0.0, 0.0, 1.0)
        )
        inter = obj_shapes["P06_AftThrustLipFlange_Al"].common(pin).Volume + obj_shapes["P07_MotorRetentionCap_Al"].common(pin).Volume
        assert inter <= 1e-4, f"M5 cap bolt misalignment @ {az} deg: {inter}"

    #    4b. 16x M6 Radial Shear Bolts (Ø6.18 mm gauge through P01+P10 @ Z=1345 and P01+P08 @ Z=1640)
    for z_sb, ring_name in ((1345.0, "P10_FwdThrustRing_Ply"), (1640.0, "P08_AftThrustRing_Ply")):
        for k in range(8):
            az = 22.5 + 45.0 * k
            pin = _radial_pin(6.18, z_sb, az, r_start=62.0, r_end=85.0)
            inter = obj_shapes["P01_LowerBodyTube_PVC"].common(pin).Volume + obj_shapes[ring_name].common(pin).Volume
            assert inter <= 1e-4, f"M6 shear bolt misalignment @ Z={z_sb}, az={az}: {inter}"

    #    4c. 16x M5 TTW Fin-Tab Bolts (Ø5.28 mm gauge through FinLAngles + 4x Fins)
    fin_map = {
        0: ("P12_TrapezoidalFin_Al_0deg", lambda zb: (FreeCAD.Vector(61.0, -6.0, zb), FreeCAD.Vector(0.0, 1.0, 0.0))),
        90: ("P12_TrapezoidalFin_Al_90deg", lambda zb: (FreeCAD.Vector(-6.0, 61.0, zb), FreeCAD.Vector(1.0, 0.0, 0.0))),
        180: ("P12_TrapezoidalFin_Al_180deg", lambda zb: (FreeCAD.Vector(-61.0, -6.0, zb), FreeCAD.Vector(0.0, 1.0, 0.0))),
        270: ("P12_TrapezoidalFin_Al_270deg", lambda zb: (FreeCAD.Vector(-6.0, -61.0, zb), FreeCAD.Vector(1.0, 0.0, 0.0))),
    }
    for az, (fname, fn) in fin_map.items():
        for zb in (1486.0, 1526.0, 1566.0, 1606.0):
            p0, udir = fn(zb)
            pin = Part.makeCylinder(5.28 / 2.0, 12.0, p0, udir)
            inter = obj_shapes[fname].common(pin).Volume + obj_shapes["P13_FinLAngles_8x_Al"].common(pin).Volume
            assert inter <= 1e-4, f"Fin M5 bolt misalignment @ fin {az} deg, Z={zb}: {inter}"

    #    4d. 2x Rail Button Mount Bores @ 45 deg (Z = 1016.50 & 1639.50 mm)
    pin_rb_fwd = _radial_pin(4.18, 1016.50, 45.0, r_start=67.0, r_end=93.0)
    inter_rb_fwd = (
        obj_shapes["P13_RailButtons_1010_2x_Delrin"].common(pin_rb_fwd).Volume
        + obj_shapes["P01_LowerBodyTube_PVC"].common(pin_rb_fwd).Volume
        + obj_shapes["P13_FwdRailBackingBlock_Ply"].common(pin_rb_fwd).Volume
    )
    assert inter_rb_fwd <= 1e-4, f"Fwd rail button misalignment: {inter_rb_fwd}"

    pin_rb_aft = _radial_pin(4.28, 1639.50, 45.0, r_start=71.0, r_end=93.0)
    inter_rb_aft = (
        obj_shapes["P13_RailButtons_1010_2x_Delrin"].common(pin_rb_aft).Volume
        + obj_shapes["P01_LowerBodyTube_PVC"].common(pin_rb_aft).Volume
        + obj_shapes["P08_AftThrustRing_Ply"].common(pin_rb_aft).Volume
    )
    assert inter_rb_aft <= 1e-4, f"Aft rail button misalignment: {inter_rb_aft}"
    print("CONCENTRICITY_AUDIT|ALL_38_STAGE_B_FASTENER_AXES=PASS (0.0000 mm^3 interference)")

    os.makedirs(os.path.dirname(MASTER_ASM_PATH), exist_ok=True)
    asm_doc.saveAs(MASTER_ASM_PATH)
    print(f"SAVED_MASTER_ASM|{MASTER_ASM_PATH}")
    return asm_doc


if __name__ == "__main__":
    build_stage_b_master()

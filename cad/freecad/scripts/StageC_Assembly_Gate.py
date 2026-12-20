"""
UVCE Marvel — IN-SPACe Model Rocketry 2027 (Rev 2.2)
STAGE C GATE: Master Rocket Assembly (Parts 01 - 16), Full Pairwise Clash Matrix,
Avionics Radial Clearance Audit, Z=825 mm Arming Switch Alignment & Cutaway Generator.

Assembles P01..P16 (38 objects across 16 parts) into:
  - cad/freecad/assemblies/UVCE_Marvel_Master.FCStd
  - cad/freecad/assemblies/UVCE_Marvel_StageC_AvionicsCutaway.FCStd
"""

import itertools
import math
import os
import FreeCAD
import Part

WORKSPACE_ROOT = "/Users/jagathsrujan/Documents/internal model rocketry comepetetion 2027 uvce"
PARTS_DIR = os.path.join(WORKSPACE_ROOT, "cad/freecad/parts")
MASTER_ASM_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/assemblies/UVCE_Marvel_Master.FCStd")
CUTAWAY_ASM_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/assemblies/UVCE_Marvel_StageC_AvionicsCutaway.FCStd")

# (part_group_id, fcstd_stem, src_obj_name, asm_obj_name, color_rgb, transparency, density_or_None, fixed_mass_or_None)
STAGE_ABC_OBJECT_SPECS = [
    # Stage A (Parts 01 - 04)
    ("P01", "P01_LowerBodyTube_PVC", "P01_LowerBodyTube_PVC", "P01_LowerBodyTube_PVC", (0.86, 0.88, 0.90), 0, 1.39, None),
    ("P02", "P02_UpperBodyTube_PVC", "P02_UpperBodyTube_PVC", "P02_UpperBodyTube_PVC", (0.86, 0.88, 0.90), 0, 1.39, None),
    ("P03", "P03_AvionicsCoupler_G10", "P03_AvionicsCoupler_G10", "P03_AvionicsCoupler_G10", (0.88, 0.72, 0.25), 0, 1.85, None),
    ("P04", "P04_NoseCone_Fiberglass", "P04_NoseCone_Fiberglass", "P04_NoseCone_Fiberglass", (0.88, 0.72, 0.25), 30, 1.85, None),
    # Stage B (Parts 05 - 13)
    ("P05", "P05_MotorMountTube_FG", "P05_MotorMountTube_FG", "P05_MotorMountTube_FG", (0.88, 0.72, 0.25), 0, 1.85, None),
    ("P06", "P06_AftThrustLipFlange_Al", "P06_AftThrustLipFlange_Al", "P06_AftThrustLipFlange_Al", (0.72, 0.76, 0.82), 0, 2.70, None),
    ("P07", "P07_MotorRetentionCap_Al", "P07_MotorRetentionCap_Al", "P07_MotorRetentionCap_Al", (0.72, 0.76, 0.82), 0, 2.70, None),
    ("P08", "P08_AftThrustRing_Ply", "P08_AftThrustRing_Ply", "P08_AftThrustRing_Ply", (0.78, 0.60, 0.38), 0, 0.63, None),
    ("P09", "P09_MiddleCenteringRing_Ply", "P09_MiddleCenteringRing_Ply", "P09_MiddleCenteringRing_Ply", (0.78, 0.60, 0.38), 0, 0.63, None),
    ("P10", "P10_FwdThrustRing_Ply", "P10_FwdThrustRing_Ply", "P10_FwdThrustRing_Ply", (0.78, 0.60, 0.38), 0, 0.63, None),
    ("P11", "P11_FwdThrustBulkheadAndTieRods", "FwdThrustBulkhead_Ply", "P11_FwdThrustBulkhead_Ply", (0.78, 0.60, 0.38), 0, 0.63, None),
    ("P11", "P11_FwdThrustBulkheadAndTieRods", "FwdThrustPlate_Al", "P11_FwdThrustPlate_Al", (0.72, 0.76, 0.82), 0, 2.70, None),
    ("P11", "P11_FwdThrustBulkheadAndTieRods", "TieRods_4xM6_SS", "P11_TieRods_4xM6_SS", (0.42, 0.45, 0.50), 0, 7.85, None),
    ("P12", "P12_FinSet_4x_Al", "P12_TrapezoidalFin_Al_0deg", "P12_TrapezoidalFin_Al_0deg", (0.72, 0.76, 0.82), 0, 2.70, None),
    ("P12", "P12_FinSet_4x_Al", "P12_TrapezoidalFin_Al_90deg", "P12_TrapezoidalFin_Al_90deg", (0.72, 0.76, 0.82), 0, 2.70, None),
    ("P12", "P12_FinSet_4x_Al", "P12_TrapezoidalFin_Al_180deg", "P12_TrapezoidalFin_Al_180deg", (0.72, 0.76, 0.82), 0, 2.70, None),
    ("P12", "P12_FinSet_4x_Al", "P12_TrapezoidalFin_Al_270deg", "P12_TrapezoidalFin_Al_270deg", (0.72, 0.76, 0.82), 0, 2.70, None),
    ("P13", "P13_FinLBracketsAndRailButtons", "FinLAngles_8x_Al", "P13_FinLAngles_8x_Al", (0.72, 0.76, 0.82), 0, 2.70, None),
    ("P13", "P13_FinLBracketsAndRailButtons", "RailButtons_1010_2x_Delrin", "P13_RailButtons_1010_2x_Delrin", (0.15, 0.68, 0.55), 0, 1.42, None),
    ("P13", "P13_FinLBracketsAndRailButtons", "FwdRailBackingBlock_Ply", "P13_FwdRailBackingBlock_Ply", (0.78, 0.60, 0.38), 0, 0.63, None),
    # Stage C (Parts 14 - 16)
    ("P14", "P14_PayloadAftBulkhead_750", "P14_PayloadAftBulkhead_750", "P14_PayloadAftBulkhead_750", (0.78, 0.60, 0.38), 0, 0.63, None),
    ("P15", "P15_AvionicsAftBulkhead_960", "P15_BulkheadDisc_Ply", "P15_BulkheadDisc_Ply", (0.78, 0.60, 0.38), 0, 0.63, None),
    ("P15", "P15_AvionicsAftBulkhead_960", "P15_CO2HubInsert_Al", "P15_CO2HubInsert_Al", (0.72, 0.76, 0.82), 0, 2.70, None),
    ("P15", "P15_AvionicsAftBulkhead_960", "P15_VitonShaftORing", "P15_VitonShaftORing", (0.14, 0.14, 0.16), 0, 1.85, None),
    ("P15", "P15_AvionicsAftBulkhead_960", "P15_RecoveryEyeBolt_M8_SS", "P15_RecoveryEyeBolt_M8_SS", (0.42, 0.45, 0.50), 0, 7.85, None),
    ("P16", "P16_AvionicsSledAndElectronics", "P16_SledRails_2xM6_SS", "P16_SledRails_2xM6_SS", (0.46, 0.49, 0.54), 0, 7.85, None),
    ("P16", "P16_AvionicsSledAndElectronics", "P16_SledBoard_G10", "P16_SledBoard_G10", (0.86, 0.70, 0.26), 0, 1.85, None),
    ("P16", "P16_AvionicsSledAndElectronics", "P16_PrimaryFlightComputer", "P16_PrimaryFlightComputer", (0.09, 0.42, 0.18), 0, None, 70.0),
    ("P16", "P16_AvionicsSledAndElectronics", "P16_BackupAltimeter", "P16_BackupAltimeter", (0.76, 0.14, 0.10), 0, None, 60.0),
    ("P16", "P16_AvionicsSledAndElectronics", "P16_LiPo_2S_1500mAh_Primary", "P16_LiPo_2S_1500mAh_Primary", (0.16, 0.17, 0.20), 0, None, 85.0),
    ("P16", "P16_AvionicsSledAndElectronics", "P16_LiPo_2S_1500mAh_Backup", "P16_LiPo_2S_1500mAh_Backup", (0.10, 0.32, 0.72), 0, None, 85.0),
    ("P16", "P16_AvionicsSledAndElectronics", "P16_LiPoVelcroStraps_2x", "P16_LiPoVelcroStraps_2x", (0.12, 0.13, 0.15), 0, None, 6.0),
    ("P16", "P16_AvionicsSledAndElectronics", "P16_UBEC_Hobbywing5A", "P16_UBEC_Hobbywing5A", (0.12, 0.13, 0.15), 0, None, 21.0),
    ("P16", "P16_AvionicsSledAndElectronics", "P16_BarrierStrip_TB1504", "P16_BarrierStrip_TB1504", (0.12, 0.13, 0.15), 0, None, 16.0),
    ("P16", "P16_AvionicsSledAndElectronics", "P16_BarrierStripCover_Clear", "P16_BarrierStripCover_Clear", (0.82, 0.88, 0.94), 68, None, 2.0),
    ("P16", "P16_AvionicsSledAndElectronics", "P16_ArmingSwitchBracket_Al", "P16_ArmingSwitchBracket_Al", (0.74, 0.78, 0.84), 0, 2.70, None),
    ("P16", "P16_AvionicsSledAndElectronics", "P16_RotaryArmingSwitch_825", "P16_RotaryArmingSwitch_825", (0.12, 0.13, 0.15), 0, None, 18.0),
    ("P16", "P16_AvionicsSledAndElectronics", "P16_WiringHarness_Leads", "P16_WiringHarness_Leads", (0.84, 0.14, 0.14), 0, None, 14.0),
]


def _max_radial(shape):
    verts, _ = shape.tessellate(0.30)
    return max(math.hypot(v.x, v.y) for v in verts)


def build_stage_c_master_headless():
    """Run in freecadcmd (headless): assemble P01..P16, run 703-pair clash audit, & build Avionics Cutaway."""
    if "UVCE_Marvel_Master" in FreeCAD.listDocuments():
        FreeCAD.closeDocument("UVCE_Marvel_Master")

    asm_doc = FreeCAD.newDocument("UVCE_Marvel_Master")
    obj_shapes = {}
    part_group_masses = {}
    opened_cache = {}

    for p_grp, fcstd_stem, src_name, asm_name, color_rgb, transparency, density, fixed_mass in STAGE_ABC_OBJECT_SPECS:
        fcstd_path = os.path.join(PARTS_DIR, f"{fcstd_stem}.FCStd")
        assert os.path.exists(fcstd_path), f"Missing part file: {fcstd_path}"
        if fcstd_stem not in opened_cache:
            sdoc = FreeCAD.openDocument(fcstd_path)
            opened_cache[fcstd_stem] = sdoc
        sdoc = opened_cache[fcstd_stem]
        sobj = sdoc.getObject(src_name)
        assert sobj is not None, f"Object {src_name} not found inside {fcstd_path}"
        shp = sobj.Shape.copy()

        obj = asm_doc.addObject("Part::Feature", asm_name)
        obj.Label = asm_name
        obj.Shape = shp
        obj_shapes[asm_name] = shp

        mass_g = fixed_mass if fixed_mass is not None else (shp.Volume / 1000.0) * density
        part_group_masses[p_grp] = part_group_masses.get(p_grp, 0.0) + mass_g

    for sdoc in opened_cache.values():
        FreeCAD.closeDocument(sdoc.Name)

    asm_doc.recompute()

    # 1. Envelope & Mass Verification across all 38 objects (P01..P16)
    full_compound = Part.makeCompound(list(obj_shapes.values()))
    abb = full_compound.BoundBox
    total_mass_g = sum(part_group_masses.values())
    print(
        f"STAGE_ABC_ENVELOPE|objects={len(obj_shapes)}|parts={len(part_group_masses)}"
        f"|X=[{abb.XMin:.2f},{abb.XMax:.2f}]|Y=[{abb.YMin:.2f},{abb.YMax:.2f}]|Z=[{abb.ZMin:.2f},{abb.ZMax:.2f}]"
        f"|total_cad_mass_g={total_mass_g:.1f}"
    )
    for k in sorted(part_group_masses.keys()):
        print(f"PART_MASS|{k}|{part_group_masses[k]:.1f}g")
    assert abs(abb.ZMin - 0.00) <= 0.15, f"Assembly ZMin mismatch: {abb.ZMin}"
    assert abs(abb.ZMax - 1664.00) <= 0.15, f"Assembly ZMax mismatch: {abb.ZMax}"

    # 2. Full 703-Pair Object-Level OCCT common().Volume Clash Audit
    obj_names = [s[3] for s in STAGE_ABC_OBJECT_SPECS]
    total_pairs = len(obj_names) * (len(obj_names) - 1) // 2
    checked_occt = 0
    max_clash_vol = 0.0
    clash_pairs = []

    for a_name, b_name in itertools.combinations(obj_names, 2):
        sa, sb = obj_shapes[a_name], obj_shapes[b_name]
        bba, bbb = sa.BoundBox, sb.BoundBox
        if (
            bba.XMax < bbb.XMin - 0.05
            or bbb.XMax < bba.XMin - 0.05
            or bba.YMax < bbb.YMin - 0.05
            or bbb.YMax < bba.YMin - 0.05
            or bba.ZMax < bbb.ZMin - 0.05
            or bbb.ZMax < bba.ZMin - 0.05
        ):
            continue
        checked_occt += 1
        ov = sa.common(sb).Volume
        if ov > max_clash_vol:
            max_clash_vol = ov
        if ov > 0.50:
            clash_pairs.append((a_name, b_name, ov))
            print(f"CLASH_FAIL|{a_name} <-> {b_name}|vol={ov:.3f}mm^3")

    print(
        f"CLASH_AUDIT|total_pairs={total_pairs}|occt_checked={checked_occt}"
        f"|max_overlap_mm3={max_clash_vol:.4f}|clashes_gt_0.5mm3={len(clash_pairs)}"
    )
    assert len(clash_pairs) == 0, f"Stage C Gate FAILED with {len(clash_pairs)} unintended clashes!"

    # 3. Verify >= 2.00 mm Radial Clearance Between All P16 Components & P03 Coupler Wall (R_i = 76.65 mm)
    coupler_ri = 76.65
    p16_max_r = 0.0
    p16_worst = ""
    for p_grp, _, _, asm_name, _, _, _, _ in STAGE_ABC_OBJECT_SPECS:
        if p_grp == "P16":
            rmax = _max_radial(obj_shapes[asm_name])
            if rmax > p16_max_r:
                p16_max_r = rmax
                p16_worst = asm_name
    min_coupler_gap = coupler_ri - p16_max_r
    print(
        f"AVIONICS_RADIAL_CHECK|worst_obj={p16_worst}|max_R={p16_max_r:.2f}mm"
        f"|coupler_Ri={coupler_ri:.2f}mm|min_gap={min_coupler_gap:.2f}mm"
    )
    assert min_coupler_gap >= 2.00, f"Radial clearance < 2.00 mm: {min_coupler_gap:.2f} mm"

    # 4. Verify Exact Alignment of Z = 825.00 mm (180 deg / -X) Arming Switch Port (P02 <-> P03 <-> P16 Switch)
    # Pass a Ø11.50 mm radial screwdriver gauge from exterior X=-86.0 -> X=-74.2 at (Y=0.0, Z=825.0)
    arm_gauge = Part.makeCylinder(
        5.75, 11.8, FreeCAD.Vector(-86.0, 0.0, 825.0), FreeCAD.Vector(1.0, 0.0, 0.0)
    )
    ov_p02 = arm_gauge.common(obj_shapes["P02_UpperBodyTube_PVC"]).Volume
    ov_p03 = arm_gauge.common(obj_shapes["P03_AvionicsCoupler_G10"]).Volume
    sw_bb = obj_shapes["P16_RotaryArmingSwitch_825"].BoundBox
    sw_z_mid = 0.5 * (sw_bb.ZMin + sw_bb.ZMax)
    sw_y_mid = 0.5 * (sw_bb.YMin + sw_bb.YMax)
    print(
        f"ARMING_PORT_CHECK|gauge_vs_P02={ov_p02:.4f}mm3|gauge_vs_P03={ov_p03:.4f}mm3"
        f"|switch_center=({sw_bb.XMin:.2f},{sw_y_mid:.2f},{sw_z_mid:.2f})|target_port=(180deg,Y=0.00,Z=825.00)"
    )
    assert ov_p02 < 0.01 and ov_p03 < 0.01, "Arming switch port gauge clashes with P02 or P03!"
    assert abs(sw_z_mid - 825.00) < 0.10 and abs(sw_y_mid) < 0.10, "Rotary switch not centered on Z=825, Y=0!"

    # Save UVCE_Marvel_Master.FCStd
    os.makedirs(os.path.dirname(MASTER_ASM_PATH), exist_ok=True)
    asm_doc.saveAs(MASTER_ASM_PATH)
    print(f"SAVED_MASTER|{MASTER_ASM_PATH}")

    # 5. Build Dedicated Stage C Avionics Bay Zoom Cutaway (Z = 720 -> 1015 mm; P01/P02/P03 half-sectioned Y < 0)
    cut_doc = FreeCAD.newDocument("UVCE_Marvel_StageC_AvionicsCutaway")
    # Crop tubes to Z = 720..1015 and remove Y < 0 front half so both +X & -X avionics AND 180 deg port are visible!
    z_crop_box = Part.makeBox(220.0, 220.0, 295.0, FreeCAD.Vector(-110.0, -110.0, 720.0))
    y_neg_half = Part.makeBox(220.0, 110.0, 320.0, FreeCAD.Vector(-110.0, -110.0, 710.0))

    for p_grp, _, _, asm_name, _, _, _, _ in STAGE_ABC_OBJECT_SPECS:
        if p_grp in ("P01", "P02", "P03"):
            cropped = obj_shapes[asm_name].common(z_crop_box).cut(y_neg_half)
            if not cropped.isNull() and cropped.Volume > 1.0:
                cobj = cut_doc.addObject("Part::Feature", asm_name)
                cobj.Label = asm_name
                cobj.Shape = cropped
        elif p_grp in ("P14", "P15", "P16"):
            cobj = cut_doc.addObject("Part::Feature", asm_name)
            cobj.Label = asm_name
            cobj.Shape = obj_shapes[asm_name].copy()

    cut_doc.recompute()
    cut_doc.saveAs(CUTAWAY_ASM_PATH)
    print(f"SAVED_CUTAWAY|{CUTAWAY_ASM_PATH}")

    FreeCAD.closeDocument(cut_doc.Name)
    FreeCAD.closeDocument(asm_doc.Name)


def apply_gui_colors_and_save(doc, p16_diffuse_map=None):
    """Apply uniform colors + P16 multi-material DiffuseColor in FreeCAD GUI and re-save."""
    if not FreeCAD.GuiUp:
        return
    spec_map = {s[3]: (s[4], s[5]) for s in STAGE_ABC_OBJECT_SPECS}
    for obj in doc.Objects:
        if obj.Name in spec_map and obj.ViewObject is not None:
            rgb, transp = spec_map[obj.Name]
            obj.ViewObject.ShapeColor = rgb
            obj.ViewObject.Transparency = transp
            if p16_diffuse_map and obj.Name in p16_diffuse_map:
                if len(p16_diffuse_map[obj.Name]) == len(obj.Shape.Faces):
                    obj.ViewObject.DiffuseColor = p16_diffuse_map[obj.Name]
            obj.ViewObject.Deviation = 0.10
    doc.recompute()
    doc.save()


if __name__ == "__main__":
    build_stage_c_master_headless()

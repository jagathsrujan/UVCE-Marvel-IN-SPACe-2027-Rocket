"""
UVCE Marvel — IN-SPACe Model Rocketry 2027 (Rev 2.2)
STAGE D GATE: Master Rocket Assembly (Parts 01 - 20), Full 1,176-Pair Clash Matrix,
Payload Bay Clearance Audit, Dual-State Bayonet Cam-Ring Verification & Inspection Cutaways.

Assembles P01..P20 (49 objects across 20 parts) into:
  - cad/freecad/assemblies/UVCE_Marvel_Master.FCStd
  - cad/freecad/assemblies/UVCE_Marvel_StageD_PayloadCutaway.FCStd
  - cad/freecad/assemblies/UVCE_Marvel_StageD_Axial740.FCStd
  - cad/freecad/assemblies/UVCE_Marvel_StageD_CamKinematics.FCStd
"""

import itertools
import math
import os
import sys
import FreeCAD
import Part

WORKSPACE_ROOT = "/Users/jagathsrujan/Documents/internal model rocketry comepetetion 2027 uvce"
PARTS_DIR = os.path.join(WORKSPACE_ROOT, "cad/freecad/parts")
SCRIPTS_DIR = os.path.join(WORKSPACE_ROOT, "cad/freecad/scripts")
MASTER_ASM_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/assemblies/UVCE_Marvel_Master.FCStd")
CUTAWAY_PAYLOAD_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/assemblies/UVCE_Marvel_StageD_PayloadCutaway.FCStd")
AXIAL_740_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/assemblies/UVCE_Marvel_StageD_Axial740.FCStd")
CAM_KIN_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/assemblies/UVCE_Marvel_StageD_CamKinematics.FCStd")

sys.path.insert(0, SCRIPTS_DIR)
import StageC_Assembly_Gate
import P20_BayonetCamRingAndServo

# Append Stage D (Parts 17 - 20: 11 objects) to Stage A-C (38 objects) -> 49 objects total
STAGE_D_OBJECT_SPECS = [
    ("P17", "P17_CanSat_Payload_Envelope", "P17_CanSat_Payload_Envelope", "P17_CanSat_Payload_Envelope", (0.15, 0.45, 0.90), 50, None, 1000.0),
    ("P18", "P18_PTFE_GlideStrips_3x", "P18_PTFE_GlideStrips_3x", "P18_PTFE_GlideStrips_3x", (0.94, 0.96, 0.98), 0, 2.20, None),
    ("P19", "P19_PayloadPusherPlateAndSprings", "PusherPlate_BayonetPost", "P19_PusherPlate_BayonetPost", (0.15, 0.68, 0.55), 0, None, 139.4),
    ("P19", "P19_PayloadPusherPlateAndSprings", "BoostHardStops_3x_Al", "P19_BoostHardStops_3x_Al", (0.72, 0.76, 0.82), 0, 2.70, None),
    ("P19", "P19_PayloadPusherPlateAndSprings", "EjectionSprings_3x_MW", "P19_EjectionSprings_3x_MW", (0.42, 0.45, 0.50), 0, 7.85, None),
    ("P20", "P20_BayonetCamRingAndServo", "PTFE_ThrustWasher", "P20_PTFE_ThrustWasher", (0.94, 0.96, 0.98), 0, 2.20, None),
    ("P20", "P20_BayonetCamRingAndServo", "BayonetCamRing_Al", "P20_BayonetCamRing_Al", (0.85, 0.52, 0.14), 0, 2.70, None),
    ("P20", "P20_BayonetCamRingAndServo", "CamRetainerRing_Al", "P20_CamRetainerRing_Al", (0.72, 0.76, 0.82), 0, 2.70, None),
    ("P20", "P20_BayonetCamRingAndServo", "Servo_DS3218MG_P2", "P20_Servo_DS3218MG_P2", (0.14, 0.16, 0.20), 0, None, 60.0),
    ("P20", "P20_BayonetCamRingAndServo", "ServoBracket_Al", "P20_ServoBracket_Al", (0.72, 0.76, 0.82), 0, 2.70, None),
    ("P20", "P20_BayonetCamRingAndServo", "ServoHornAndPushrod_SS", "P20_ServoHornAndPushrod_SS", (0.42, 0.45, 0.50), 0, 7.85, None),
]

STAGE_ABCD_OBJECT_SPECS = StageC_Assembly_Gate.STAGE_ABC_OBJECT_SPECS + STAGE_D_OBJECT_SPECS


def build_stage_d_master_headless():
    """Run in freecadcmd (headless): assemble P01..P20, run 1,176-pair clash audit, & build Stage D views."""
    if "UVCE_Marvel_Master" in FreeCAD.listDocuments():
        FreeCAD.closeDocument("UVCE_Marvel_Master")

    asm_doc = FreeCAD.newDocument("UVCE_Marvel_Master")
    obj_shapes = {}
    part_group_masses = {}
    opened_cache = {}

    for p_grp, fcstd_stem, src_name, asm_name, color_rgb, transparency, density, fixed_mass in STAGE_ABCD_OBJECT_SPECS:
        fcstd_path = os.path.join(PARTS_DIR, f"{fcstd_stem}.FCStd")
        assert os.path.exists(fcstd_path), f"Missing part file: {fcstd_path}"
        if fcstd_stem not in opened_cache:
            opened_cache[fcstd_stem] = FreeCAD.openDocument(fcstd_path)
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

    # 1. Envelope & Mass Verification across all 49 objects (P01..P20)
    full_compound = Part.makeCompound(list(obj_shapes.values()))
    abb = full_compound.BoundBox
    total_mass_g = sum(part_group_masses.values())
    print(
        f"STAGE_ABCD_ENVELOPE|objects={len(obj_shapes)}|parts={len(part_group_masses)}"
        f"|X=[{abb.XMin:.2f},{abb.XMax:.2f}]|Y=[{abb.YMin:.2f},{abb.YMax:.2f}]|Z=[{abb.ZMin:.2f},{abb.ZMax:.2f}]"
        f"|total_cad_mass_g={total_mass_g:.1f}"
    )
    for k in sorted(part_group_masses.keys()):
        if k in ("P17", "P18", "P19", "P20"):
            print(f"STAGE_D_PART_MASS|{k}|{part_group_masses[k]:.1f}g")
    assert abs(abb.ZMin - 0.00) <= 0.15, f"Assembly ZMin mismatch: {abb.ZMin}"
    assert abs(abb.ZMax - 1664.00) <= 0.15, f"Assembly ZMax mismatch: {abb.ZMax}"

    # 2. Full 1,176-Pair Object-Level OCCT common().Volume Clash Audit
    obj_names = [s[3] for s in STAGE_ABCD_OBJECT_SPECS]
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
    assert len(clash_pairs) == 0, f"Stage D Gate FAILED with {len(clash_pairs)} unintended clashes!"

    # 3. Save UVCE_Marvel_Master.FCStd
    os.makedirs(os.path.dirname(MASTER_ASM_PATH), exist_ok=True)
    asm_doc.saveAs(MASTER_ASM_PATH)
    print(f"SAVED_MASTER|{MASTER_ASM_PATH}")

    # 4. Build Dedicated Stage D Payload Bay Cutaway (Z = 250 -> 825 mm; P02 & P03 half-sectioned Y < 0)
    cut_doc = FreeCAD.newDocument("UVCE_Marvel_StageD_PayloadCutaway")
    z_crop_box = Part.makeBox(220.0, 220.0, 575.0, FreeCAD.Vector(-110.0, -110.0, 250.0))
    y_neg_half = Part.makeBox(220.0, 110.0, 600.0, FreeCAD.Vector(-110.0, -110.0, 240.0))

    for p_grp, _, _, asm_name, _, _, _, _ in STAGE_ABCD_OBJECT_SPECS:
        if p_grp in ("P02", "P03"):
            cropped = obj_shapes[asm_name].common(z_crop_box).cut(y_neg_half)
            if not cropped.isNull() and cropped.Volume > 1.0:
                cobj = cut_doc.addObject("Part::Feature", asm_name)
                cobj.Label = asm_name
                cobj.Shape = cropped
        elif p_grp in ("P14", "P17", "P18", "P19", "P20"):
            cobj = cut_doc.addObject("Part::Feature", asm_name)
            cobj.Label = asm_name
            cobj.Shape = obj_shapes[asm_name].copy()

    cut_doc.recompute()
    cut_doc.saveAs(CUTAWAY_PAYLOAD_PATH)
    print(f"SAVED_PAYLOAD_CUTAWAY|{CUTAWAY_PAYLOAD_PATH}")
    FreeCAD.closeDocument(cut_doc.Name)

    # 5. Build Dedicated Axial Slice @ Z = 740 mm (Z = 735..745 mm cross-section of mechanism zone)
    ax_doc = FreeCAD.newDocument("UVCE_Marvel_StageD_Axial740")
    slice_box = Part.makeBox(220.0, 220.0, 10.0, FreeCAD.Vector(-110.0, -110.0, 735.0))
    for p_grp, _, _, asm_name, _, _, _, _ in STAGE_ABCD_OBJECT_SPECS:
        if p_grp in ("P02", "P19"):
            sl = obj_shapes[asm_name].common(slice_box)
            if not sl.isNull() and sl.Volume > 0.1:
                aobj = ax_doc.addObject("Part::Feature", asm_name)
                aobj.Label = asm_name
                aobj.Shape = sl
    ax_doc.recompute()
    ax_doc.saveAs(AXIAL_740_PATH)
    print(f"SAVED_AXIAL_740|{AXIAL_740_PATH}")
    FreeCAD.closeDocument(ax_doc.Name)

    # 6. Build Dedicated Side-by-Side Cam-Ring LOCKED (0 deg, X=0) vs UNLOCKED (60 deg, X=+62 mm) View
    kin_doc = FreeCAD.newDocument("UVCE_Marvel_StageD_CamKinematics")
    # Crop P19 bayonet post to Z = 755..768 mm so lugs are crystal clear from Bottom (-Z) / Top (+Z) view
    lug_crop = Part.makeBox(60.0, 60.0, 16.0, FreeCAD.Vector(-30.0, -30.0, 754.0))
    p19_lugs = obj_shapes["P19_PusherPlate_BayonetPost"].common(lug_crop)
    cam_locked, _ = P20_BayonetCamRingAndServo.build_cam_ring_shape(0.0)
    cam_unlocked, _ = P20_BayonetCamRingAndServo.build_cam_ring_shape(60.0)
    washer_locked = obj_shapes["P20_PTFE_ThrustWasher"].copy()

    # Left side (X = 0): LOCKED (0 deg)
    o_l_cam = kin_doc.addObject("Part::Feature", "CamRing_LOCKED_0deg")
    o_l_cam.Shape = cam_locked
    o_l_lug = kin_doc.addObject("Part::Feature", "BayonetLugs_LOCKED_0deg")
    o_l_lug.Shape = p19_lugs.copy()
    o_l_wsh = kin_doc.addObject("Part::Feature", "PTFEWasher_LOCKED_0deg")
    o_l_wsh.Shape = washer_locked.copy()

    # Right side (X = +62 mm): UNLOCKED (60 deg)
    shift = FreeCAD.Vector(62.0, 0.0, 0.0)
    cam_u_s = cam_unlocked.copy()
    cam_u_s.translate(shift)
    lugs_u_s = p19_lugs.copy()
    lugs_u_s.translate(shift)
    wsh_u_s = washer_locked.copy()
    wsh_u_s.translate(shift)

    o_u_cam = kin_doc.addObject("Part::Feature", "CamRing_UNLOCKED_60deg")
    o_u_cam.Shape = cam_u_s
    o_u_lug = kin_doc.addObject("Part::Feature", "BayonetLugs_UNLOCKED_60deg")
    o_u_lug.Shape = lugs_u_s
    o_u_wsh = kin_doc.addObject("Part::Feature", "PTFEWasher_UNLOCKED_60deg")
    o_u_wsh.Shape = wsh_u_s

    kin_doc.recompute()
    kin_doc.saveAs(CAM_KIN_PATH)
    print(f"SAVED_CAM_KINEMATICS|{CAM_KIN_PATH}")
    FreeCAD.closeDocument(kin_doc.Name)

    FreeCAD.closeDocument(asm_doc.Name)


def apply_gui_colors_and_save(doc):
    if not FreeCAD.GuiUp:
        return
    spec_map = {s[3]: (s[4], s[5]) for s in STAGE_ABCD_OBJECT_SPECS}
    extra_map = {
        "CamRing_LOCKED_0deg": ((0.85, 0.52, 0.14), 0),
        "BayonetLugs_LOCKED_0deg": ((0.15, 0.68, 0.55), 0),
        "PTFEWasher_LOCKED_0deg": ((0.94, 0.96, 0.98), 0),
        "CamRing_UNLOCKED_60deg": ((0.20, 0.72, 0.30), 0),
        "BayonetLugs_UNLOCKED_60deg": ((0.15, 0.68, 0.55), 0),
        "PTFEWasher_UNLOCKED_60deg": ((0.94, 0.96, 0.98), 0),
    }
    spec_map.update(extra_map)
    for obj in doc.Objects:
        if obj.Name in spec_map and obj.ViewObject is not None:
            rgb, transp = spec_map[obj.Name]
            obj.ViewObject.ShapeColor = rgb
            obj.ViewObject.Transparency = transp
            obj.ViewObject.Deviation = 0.10
    doc.recompute()
    doc.save()


if __name__ == "__main__":
    build_stage_d_master_headless()

"""
UVCE Marvel — IN-SPACe Model Rocketry 2027 (Rev 2.2)
Stage B | Part 13: P13_FinLBracketsAndRailButtons

Coordinate System (Global Rule 1 & Rule 13 Section 12 COTS Verified Dimensions):
  Origin (0, 0, 0) = Nose Cone external tip (Z = 0.00 mm)
  +Z = Aft axis:
    1. FinLAngles_8x_Al (6061-T6 Al, 2.70 g/cm^3):
       8x extruded 20 x 15 x 2.0 mm L-angles (2 per fin @ 0, 90, 180, 270 deg),
       Length = 160.00 mm (Z = 1466.00 -> 1626.00 mm; +6.00 mm clear of P09 @ 1460 & P08 @ 1632).
       On Fin 0 deg (+X):
         - Radial vertical leg: X = 49.00 -> 69.00 mm (20.0 mm), Y = ±2.00 -> ±4.00 mm (2.0 mm)
         - Tangential base foot: X = 49.00 -> 51.00 mm (2.0 mm), Y = ±2.00 -> ±17.00 mm (15.0 mm)
         - 4x Ø5.30 mm M5 bolt holes along Y at X = 61.00 mm, Z = [1486.0, 1526.0, 1566.0, 1606.0] mm
         - 3x Ø4.00 mm epoxy-rivet holes along X in foot at Y = ±10.50 mm, Z = [1506.0, 1546.0, 1586.0] mm
    2. RailButtons_1010_2x_Delrin (Delrin POM, 1.42 g/cm^3 — Section 12 COTS 1010 Spool):
       2x conformal-seated 1010 rail buttons at 45 deg azimuth, Z = 1016.50 & 1639.50 mm:
         - Base flange Ø9.65 x 2.50 mm, Waist Ø5.33 x 4.50 mm, Outer flange Ø9.65 x 2.50 mm (Total H = 9.50 mm above R = 82.50 mm)
         - Central countersunk fastener bore (Ø4.30 mm shaft + 90 deg countersink to Ø8.20 mm)
    3. FwdRailBackingBlock_Ply (Birch Plywood, 0.63 g/cm^3):
       1x curved internal 25.0 x 25.0 x 12.0 mm backing block bonded inside P01 at Z = 1016.50 mm, 45 deg
       (R = 66.50 -> 78.50 mm, Z = 1004.00 -> 1029.00 mm, central Ø4.20 mm radial tap bore).

Phase II Onshape ShapeForge Mate Connectors (Global Rule 12):
  MC_LANGLE_0_POS_BOLT1 : origin=(61.00,  2.00, 1486.00), normal=(0.0, 1.0, 0.0) [+Y]
  MC_RAIL_BTN_FWD       : origin=(58.336, 58.336, 1016.50), normal=(0.707107, 0.707107, 0.0) [+45 deg]
  MC_RAIL_BTN_AFT       : origin=(58.336, 58.336, 1639.50), normal=(0.707107, 0.707107, 0.0) [+45 deg]
"""

import math
import os
import FreeCAD
import Part

PARAMS = {
    "part_id": "P13_FinLBracketsAndRailButtons",
    # 1. 8x 6061-T6 Aluminum Fin L-Angles (20 x 15 x 2.0 mm, L = 160.00 mm)
    "langle_name": "FinLAngles_8x_Al",
    "al_density_g_cm3": 2.70,
    "al_color_rgb": (0.72, 0.76, 0.82),
    "langle_target_mass_g": 230.0,
    "langle_z_min": 1466.00,
    "langle_z_max": 1626.00,
    "langle_length": 160.00,
    "langle_x_base": 49.00,
    "langle_vert_leg": 20.00,
    "langle_horiz_foot": 15.00,
    "langle_thickness": 2.00,
    "fin_half_thickness": 2.00,
    "bolt_x": 61.00,
    "bolt_dia": 5.30,
    "bolt_z_list": (1486.00, 1526.00, 1566.00, 1606.00),
    "rivet_y_offset": 10.50,
    "rivet_dia": 4.00,
    "rivet_z_list": (1506.00, 1546.00, 1586.00),
    "fin_azimuths_deg": (0.0, 90.0, 180.0, 270.0),
    # 2. 2x 1010 Delrin POM Launch Rail Buttons (Section 12 COTS datasheet dimensions)
    "rail_btn_name": "RailButtons_1010_2x_Delrin",
    "delrin_density_g_cm3": 1.42,
    "delrin_color_rgb": (0.15, 0.68, 0.55),
    "pvc_r_o": 82.50,
    "pvc_r_i": 78.50,
    "rail_azimuth_deg": 45.0,
    "rail_z_list": (1016.50, 1639.50),
    "btn_flange_dia": 9.65,
    "btn_flange_h": 2.50,
    "btn_waist_dia": 5.33,
    "btn_waist_h": 4.50,
    "btn_total_h": 9.50,
    "btn_bore_dia": 4.30,
    "btn_csk_dia": 8.20,
    # 3. Forward Rail Button Internal Curved Backing Block (25 x 25 x 12 mm @ Z = 1016.50 mm, 45 deg)
    "backing_name": "FwdRailBackingBlock_Ply",
    "ply_density_g_cm3": 0.63,
    "ply_color_rgb": (0.78, 0.60, 0.38),
    "backing_z_center": 1016.50,
    "backing_axial_len": 25.00,
    "backing_arc_width": 25.00,
    "backing_radial_t": 12.00,
    "backing_tap_dia": 4.20,
}

WORKSPACE_ROOT = "/Users/jagathsrujan/Documents/internal model rocketry comepetetion 2027 uvce"
FCSTD_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/parts/P13_FinLBracketsAndRailButtons.FCStd")
STEP_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/step/P13_FinLBracketsAndRailButtons.step")


def _build_fin0_langle_pair(p: dict) -> list:
    x0 = p["langle_x_base"]          # 49.00 mm
    t = p["langle_thickness"]        # 2.00 mm
    v_leg = p["langle_vert_leg"]     # 20.00 mm -> X = 69.00 mm
    h_foot = p["langle_horiz_foot"]  # 15.00 mm -> Y = ±2.00 -> ±17.00 mm
    y0 = p["fin_half_thickness"]     # 2.00 mm
    z0 = p["langle_z_min"]           # 1466.00 mm
    L = p["langle_length"]           # 160.00 mm

    pair = []
    for sign in (+1.0, -1.0):
        # 6-vertex L-profile in X-Y plane at Z = z0 extruded +Z by 160.00 mm
        pts = [
            FreeCAD.Vector(x0, sign * y0, z0),
            FreeCAD.Vector(x0 + v_leg, sign * y0, z0),
            FreeCAD.Vector(x0 + v_leg, sign * (y0 + t), z0),
            FreeCAD.Vector(x0 + t, sign * (y0 + t), z0),
            FreeCAD.Vector(x0 + t, sign * (y0 + h_foot), z0),
            FreeCAD.Vector(x0, sign * (y0 + h_foot), z0),
            FreeCAD.Vector(x0, sign * y0, z0),
        ]
        face = Part.Face(Part.makePolygon(pts))
        bracket = face.extrude(FreeCAD.Vector(0.0, 0.0, L))

        cutters = []
        # 4x Ø5.30 mm M5 bolt holes in vertical leg along Y
        for zb in p["bolt_z_list"]:
            cutters.append(
                Part.makeCylinder(
                    p["bolt_dia"] / 2.0,
                    10.0,
                    FreeCAD.Vector(p["bolt_x"], sign * (y0 - 2.0), zb),
                    FreeCAD.Vector(0.0, sign * 1.0, 0.0),
                )
            )
        # 3x Ø4.00 mm epoxy-rivet holes in horizontal foot along X
        for zr in p["rivet_z_list"]:
            cutters.append(
                Part.makeCylinder(
                    p["rivet_dia"] / 2.0,
                    6.0,
                    FreeCAD.Vector(x0 - 1.0, sign * p["rivet_y_offset"], zr),
                    FreeCAD.Vector(1.0, 0.0, 0.0),
                )
            )

        pair.append(bracket.cut(cutters).removeSplitter())
    return pair


def _build_rail_button(z_pos: float, p: dict) -> Part.Shape:
    rad = math.radians(p["rail_azimuth_deg"])
    u = FreeCAD.Vector(math.cos(rad), math.sin(rad), 0.0)
    r_pvc = p["pvc_r_o"]  # 82.50 mm

    rf = p["btn_flange_dia"] / 2.0   # 4.825 mm
    rw = p["btn_waist_dia"] / 2.0    # 2.665 mm
    hf = p["btn_flange_h"]           # 2.50 mm
    hw = p["btn_waist_h"]            # 4.50 mm
    ht = p["btn_total_h"]            # 9.50 mm

    # Start base 0.30 mm below R_o and trim cleanly against R_o = 82.50 mm cylinder for conformal 0-clash seat
    r_base_start = r_pvc - 0.30
    base_flange = Part.makeCylinder(
        rf, hf + 0.30, FreeCAD.Vector(r_base_start * u.x, r_base_start * u.y, z_pos), u
    )
    r_w0 = r_pvc + hf
    waist = Part.makeCylinder(rw, hw, FreeCAD.Vector(r_w0 * u.x, r_w0 * u.y, z_pos), u)
    r_f2 = r_w0 + hw
    outer_flange = Part.makeCylinder(rf, hf, FreeCAD.Vector(r_f2 * u.x, r_f2 * u.y, z_pos), u)

    spool = base_flange.fuse([waist, outer_flange]).removeSplitter()

    # Conformal underside trim against PVC outer wall R_o = 82.50 mm
    pvc_trim = Part.makeCylinder(
        r_pvc, 30.0, FreeCAD.Vector(0.0, 0.0, z_pos - 15.0), FreeCAD.Vector(0.0, 0.0, 1.0)
    )
    spool = spool.cut(pvc_trim)

    # Central countersunk screw bore (Ø4.30 mm shaft + 90 deg countersink to Ø8.20 mm at R = 92.00 mm)
    rb = p["btn_bore_dia"] / 2.0
    rc = p["btn_csk_dia"] / 2.0
    csk_depth = rc - rb  # 1.95 mm for 90 deg countersink
    r_top = r_pvc + ht   # 92.00 mm
    r_csk_start = r_top - csk_depth

    bore = Part.makeCylinder(rb, ht + 4.0, FreeCAD.Vector((r_pvc - 2.0) * u.x, (r_pvc - 2.0) * u.y, z_pos), u)
    csk = Part.makeCone(
        rb, rc + 0.50, csk_depth + 0.50, FreeCAD.Vector(r_csk_start * u.x, r_csk_start * u.y, z_pos), u
    )
    return spool.cut([bore, csk]).removeSplitter()


def _build_fwd_backing_block(p: dict) -> Part.Shape:
    r_out = p["pvc_r_i"]                          # 78.50 mm (flush against P01 inner wall)
    r_in = r_out - p["backing_radial_t"]          # 66.50 mm (12.00 mm thick)
    zc = p["backing_z_center"]                    # 1016.50 mm
    z0 = zc - p["backing_axial_len"] / 2.0        # 1004.00 mm
    hz = p["backing_axial_len"]                   # 25.00 mm

    half_ang_deg = math.degrees((p["backing_arc_width"] / 2.0) / r_out)
    az_start = p["rail_azimuth_deg"] - half_ang_deg
    span_ang = 2.0 * half_ang_deg

    outer_sec = Part.makeCylinder(
        r_out, hz, FreeCAD.Vector(0.0, 0.0, z0), FreeCAD.Vector(0.0, 0.0, 1.0), span_ang
    )
    inner_sec = Part.makeCylinder(
        r_in, hz + 2.0, FreeCAD.Vector(0.0, 0.0, z0 - 1.0), FreeCAD.Vector(0.0, 0.0, 1.0), 360.0
    )
    block = outer_sec.cut(inner_sec)
    block.rotate(FreeCAD.Vector(0.0, 0.0, 0.0), FreeCAD.Vector(0.0, 0.0, 1.0), az_start)

    rad = math.radians(p["rail_azimuth_deg"])
    u = FreeCAD.Vector(math.cos(rad), math.sin(rad), 0.0)
    tap_hole = Part.makeCylinder(
        p["backing_tap_dia"] / 2.0,
        p["backing_radial_t"] + 6.0,
        FreeCAD.Vector((r_in - 3.0) * u.x, (r_in - 3.0) * u.y, zc),
        u,
    )
    return block.cut(tap_hole).removeSplitter()


def _style_and_check(doc, name: str, shape: Part.Shape, density: float, color_rgb: tuple, target_mass_g=None):
    shape.tessellate(0.005)
    obj = doc.addObject("Part::Feature", name)
    obj.Label = name
    obj.Shape = shape
    if FreeCAD.GuiUp and obj.ViewObject is not None:
        obj.ViewObject.ShapeColor = color_rgb
        obj.ViewObject.Transparency = 0
        obj.ViewObject.Deviation = 0.05
        obj.ViewObject.AngularDeflection = 5.0
    doc.recompute()
    obj.Shape.tessellate(0.005)
    shp = obj.Shape

    assert shp.isValid(), f"{name}: OCCT Shape INVALID!"
    assert len(shp.Solids) >= 1, f"{name}: Not a closed solid!"
    bb = shp.BoundBox
    vol_cm3 = shp.Volume / 1000.0
    mass_g = vol_cm3 * density
    print(
        f"CADCHECK|{name}|valid={shp.isValid()}|solids={len(shp.Solids)}"
        f"|X=[{bb.XMin:.2f},{bb.XMax:.2f}]|Y=[{bb.YMin:.2f},{bb.YMax:.2f}]|Z=[{bb.ZMin:.2f},{bb.ZMax:.2f}]"
        f"|vol_cm3={vol_cm3:.2f}|mass_g={mass_g:.1f}"
    )
    if target_mass_g is not None:
        err_pct = abs(mass_g - target_mass_g) / target_mass_g * 100.0
        assert err_pct <= 5.0, f"{name} mass {mass_g:.1f} g outside ±5% of {target_mass_g} g ({err_pct:.2f}%)"
    return obj, vol_cm3, mass_g


def build_p13(doc=None):
    p = PARAMS
    if doc is None:
        doc = FreeCAD.ActiveDocument
        if doc is None or doc.Name != p["part_id"]:
            if p["part_id"] in FreeCAD.listDocuments():
                doc = FreeCAD.getDocument(p["part_id"])
            else:
                doc = FreeCAD.newDocument(p["part_id"])

    for existing in list(doc.Objects):
        doc.removeObject(existing.Name)

    # 1. Build 8x 20x15x2.0 mm 6061-T6 Al L-angles (2 per fin @ 0, 90, 180, 270 deg)
    base_pair = _build_fin0_langle_pair(p)
    all_langles = []
    for az in p["fin_azimuths_deg"]:
        for b_shp in base_pair:
            inst = b_shp.copy()
            if abs(az) > 1e-9:
                inst.rotate(FreeCAD.Vector(0.0, 0.0, 0.0), FreeCAD.Vector(0.0, 0.0, 1.0), az)
            all_langles.append(inst)
    langle_comp = Part.makeCompound(all_langles)
    obj_la, _, mass_la = _style_and_check(
        doc, p["langle_name"], langle_comp, p["al_density_g_cm3"], p["al_color_rgb"], p["langle_target_mass_g"]
    )
    langle_err_pct = abs(mass_la - p["langle_target_mass_g"]) / p["langle_target_mass_g"] * 100.0

    # 2. Build 2x 1010 Delrin POM Launch Rail Buttons @ 45 deg, Z = 1016.50 & 1639.50 mm
    btns = [_build_rail_button(zb, p) for zb in p["rail_z_list"]]
    btn_comp = Part.makeCompound(btns)
    obj_rb, _, mass_rb = _style_and_check(
        doc, p["rail_btn_name"], btn_comp, p["delrin_density_g_cm3"], p["delrin_color_rgb"], target_mass_g=None
    )

    # 3. Build Curved Internal 25 x 25 x 12 mm Backing Block @ 45 deg, Z = 1016.50 mm
    backing_shp = _build_fwd_backing_block(p)
    obj_bk, _, mass_bk = _style_and_check(
        doc, p["backing_name"], backing_shp, p["ply_density_g_cm3"], p["ply_color_rgb"], target_mass_g=None
    )

    # 4. Mandatory Clearance & Zero-Clash Assertions:
    #    (a) Zero intrusion inside ID = 94.00 mm (R = 47.00 mm) motor bore (Rule 8)
    all_comp = Part.makeCompound([obj_la.Shape, obj_rb.Shape, obj_bk.Shape])
    motor_bore = Part.makeCylinder(
        47.00 - 1e-3, 320.00, FreeCAD.Vector(0.0, 0.0, 1335.00), FreeCAD.Vector(0.0, 0.0, 1.0)
    )
    bore_intrusion_mm3 = all_comp.common(motor_bore).Volume
    assert bore_intrusion_mm3 <= 1e-4, f"Motor bore intrusion detected: {bore_intrusion_mm3:.4f} mm^3"

    #    (b) Zero collision with 45 deg M6 Tie-Rod (r = 64.00 mm, Z = 1314 -> 1664 mm, Ø12.0 mm washer envelope)
    rad45 = math.radians(45.0)
    tr45_env = Part.makeCylinder(
        6.00, 352.00, FreeCAD.Vector(64.0 * math.cos(rad45), 64.0 * math.sin(rad45), 1313.00), FreeCAD.Vector(0.0, 0.0, 1.0)
    )
    tierod45_clash_mm3 = all_comp.common(tr45_env).Volume
    assert tierod45_clash_mm3 <= 1e-4, f"45 deg Tie-Rod collision detected: {tierod45_clash_mm3:.4f} mm^3"

    abb = all_comp.BoundBox
    print(
        f"CADCHECK|{p['part_id']}|valid=True|solids={len(all_comp.Solids)}"
        f"|X=[{abb.XMin:.2f},{abb.XMax:.2f}]|Y=[{abb.YMin:.2f},{abb.YMax:.2f}]|Z=[{abb.ZMin:.2f},{abb.ZMax:.2f}]"
        f"|langles_8x_g={mass_la:.1f}|rail_btns_2x_g={mass_rb:.2f}|backing_block_g={mass_bk:.1f}"
        f"|bore_intrusion_mm3={bore_intrusion_mm3:.4f}|tierod45_clash_mm3={tierod45_clash_mm3:.4f}"
    )

    os.makedirs(os.path.dirname(FCSTD_PATH), exist_ok=True)
    os.makedirs(os.path.dirname(STEP_PATH), exist_ok=True)
    doc.saveAs(FCSTD_PATH)
    export_objs = [obj_la, obj_rb, obj_bk]
    try:
        import ImportGui
        ImportGui.export(export_objs, STEP_PATH)
    except Exception:
        import Import
        Import.export(export_objs, STEP_PATH)

    print(
        f"SAVED|fcstd={FCSTD_PATH}|step={STEP_PATH}"
        f"|langle_mass_err_pct={langle_err_pct:.2f}%"
    )
    return export_objs


if __name__ == "__main__":
    build_p13()

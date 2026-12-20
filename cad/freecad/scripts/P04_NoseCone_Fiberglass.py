"""
UVCE Marvel — IN-SPACe Model Rocketry 2027 (Rev 2.2)
Stage A | Part 04: P04_NoseCone_Fiberglass

Coordinate System (Global Rule 1):
  Origin (0, 0, 0) = Nose Cone external tip (Z = 0.00 mm)
  +Z = Aft axis:
    Z = 0.00 -> 250.00 mm : External Tangent Ogive (R_base = 82.50 mm, rho = 420.0379 mm, R_tip = 2.50 mm)
    Z = 250.00 -> 300.00 mm : Open Slip-Fit Shoulder (OD = 156.40 mm / ID = 152.40 mm, 2.00 mm wall)
  Uniform normal wall thickness = 2.00 mm, open base for 800 mm drag chute & Phase 1 rim-spring carrier.

Phase II Onshape ShapeForge Mate Connectors (Global Rule 12):
  MC_BASE_RIM : origin=(0.00, 0.00, 250.00), normal=(0.0, 0.0, 1.0) [+Z]
"""

import math
import os
import FreeCAD
import Part

PARAMS = {
    "part_id": "P04_NoseCone_Fiberglass",
    "material": "Fiberglass",
    "density_g_cm3": 1.85,
    "color_rgb": (0.88, 0.72, 0.25),
    "transparency": 30,
    "target_mass_g": 423.5,
    # External Tangent Ogive (Z = 0.00 -> 250.00 mm)
    "z_min": 0.00,
    "z_base": 250.00,
    "z_max": 300.00,
    "ogive_length": 250.00,
    "r_base": 82.50,
    "ogive_rho": 420.0378787879,
    "ogive_rc": -337.5378787879,
    "tip_radius": 2.50,
    "tip_blend_z": 8.00,
    "inner_tip_fillet_r": 4.00,
    "wall": 2.00,
    # Open Slip-Fit Shoulder (Z = 250.00 -> 300.00 mm, 0.30 mm radial clearance inside 157.00 mm PVC)
    "shoulder_length": 50.00,
    "shoulder_od": 156.40,
    "shoulder_r_o": 78.20,
    "shoulder_id": 152.40,
    "shoulder_r_i": 76.20,
    "shoulder_chamfer_mm": 0.50,
    "inner_step_z": 248.00,
    # 2x Phase 1 Latch Pin Bushing Holes (aligns with P02 @ Z = 275.00 mm, 90 & 270 deg)
    "latch_pin_azimuths_deg": (90.0, 270.0),
    "latch_pin_z": 275.00,
    "latch_pin_dia": 4.20,
    # 3x Phase 1 Rim-Spring Guide Foot Relief Notches (0, 120, 240 deg @ Z = 248 -> 252, R = 75 -> 80)
    "foot_notch_azimuths_deg": (0.0, 120.0, 240.0),
    "foot_notch_width": 6.00,
    "foot_notch_z_min": 248.00,
    "foot_notch_z_max": 252.00,
    "foot_notch_r_min": 75.00,
    "foot_notch_r_max": 80.00,
}

WORKSPACE_ROOT = "/Users/jagathsrujan/Documents/internal model rocketry comepetetion 2027 uvce"
FCSTD_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/parts/P04_NoseCone_Fiberglass.FCStd")
STEP_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/step/P04_NoseCone_Fiberglass.step")


def _build_meridian_face(p: dict) -> Part.Face:
    V = lambda r, z: FreeCAD.Vector(r, 0.0, z)

    r_base = p["r_base"]
    zc = p["z_base"]
    rho = (r_base**2 + zc**2) / (2.0 * r_base)
    rc = r_base - rho
    wall = p["wall"]
    r_tip = p["tip_radius"]

    # 1. Convex G1 tip blend (Z = 0.00 -> 8.00 mm) with exact tip curvature radius R = 2.50 mm at (0, 0.00)
    z_join = p["tip_blend_z"]
    dz_join = zc - z_join
    dr_join = math.sqrt(rho**2 - dz_join**2)
    r_join = dr_join + rc
    t_len = math.hypot(dz_join, dr_join)
    tr, tz = dz_join / t_len, dr_join / t_len
    d2 = 3.20
    r2 = r_join - d2 * tr
    z2 = z_join - d2 * tz
    d1 = math.sqrt((2.0 / 3.0) * r_tip * z2)

    bz_tip = Part.BezierCurve()
    bz_tip.setPoles([V(0.0, 0.0), V(d1, 0.0), V(r2, z2), V(r_join, z_join)])
    e_tip_out = bz_tip.toShape()

    # 2. Exact external tangent ogive arc (Z = 8.00 -> 250.00 mm, rho = 420.0379 mm)
    z_mid_out = 0.5 * (z_join + zc)
    r_mid_out = math.sqrt(rho**2 - (zc - z_mid_out)**2) + rc
    e_ogive_out = Part.Arc(V(r_join, z_join), V(r_mid_out, z_mid_out), V(r_base, zc)).toShape()

    # 3. Flat 4.30 mm base step @ Z = 250.00 mm + 50.00 mm open shoulder w/ 0.50 mm x 45 deg chamfer
    r_so = p["shoulder_r_o"]
    r_si = p["shoulder_r_i"]
    z_max = p["z_max"]
    c = p["shoulder_chamfer_mm"]
    z_step_in = p["inner_step_z"]

    e_step_out = Part.LineSegment(V(r_base, zc), V(r_so, zc)).toShape()
    e_sh_out = Part.LineSegment(V(r_so, zc), V(r_so, z_max - c)).toShape()
    e_sh_chamfer = Part.LineSegment(V(r_so, z_max - c), V(r_so - c, z_max)).toShape()
    e_sh_aft = Part.LineSegment(V(r_so - c, z_max), V(r_si, z_max)).toShape()
    e_sh_in = Part.LineSegment(V(r_si, z_max), V(r_si, z_step_in)).toShape()

    # 4. Inner 2.00 mm normal-offset ogive curve meeting +Z axis smoothly around Z ~ 7.6 mm
    rho_in = rho - wall
    r_in_step = math.sqrt(rho_in**2 - (zc - z_step_in)**2) + rc
    e_step_in = Part.LineSegment(V(r_si, z_step_in), V(r_in_step, z_step_in)).toShape()

    r_in_tip = p["inner_tip_fillet_r"]
    z_in_center = zc - math.sqrt((rho_in - r_in_tip) ** 2 - rc**2)
    dist_in = rho_in - r_in_tip
    ur_in = (0.0 - rc) / dist_in
    uz_in = (z_in_center - zc) / dist_in
    r_in_tan = r_in_tip * ur_in
    z_in_tan = z_in_center + r_in_tip * uz_in
    z_in_apex = z_in_center - r_in_tip

    z_mid_in = 0.5 * (z_step_in + z_in_tan)
    r_mid_in = math.sqrt(rho_in**2 - (zc - z_mid_in)**2) + rc
    e_ogive_in = Part.Arc(V(r_in_step, z_step_in), V(r_mid_in, z_mid_in), V(r_in_tan, z_in_tan)).toShape()

    ang_in = math.atan2(r_in_tan, z_in_center - z_in_tan)
    p_in_mid = V(r_in_tip * math.sin(ang_in / 2.0), z_in_center - r_in_tip * math.cos(ang_in / 2.0))
    e_tip_in = Part.Arc(V(r_in_tan, z_in_tan), p_in_mid, V(0.0, z_in_apex)).toShape()

    e_axis = Part.LineSegment(V(0.0, z_in_apex), V(0.0, 0.0)).toShape()

    wire = Part.Wire(
        [
            e_tip_out,
            e_ogive_out,
            e_step_out,
            e_sh_out,
            e_sh_chamfer,
            e_sh_aft,
            e_sh_in,
            e_step_in,
            e_ogive_in,
            e_tip_in,
            e_axis,
        ]
    )
    return Part.Face(wire)


def build_p04(doc=None):
    p = PARAMS
    if doc is None:
        doc = FreeCAD.ActiveDocument
        if doc is None or doc.Name != p["part_id"]:
            doc = FreeCAD.newDocument(p["part_id"])

    for existing in list(doc.Objects):
        doc.removeObject(existing.Name)

    # 1 & 2. Construct closed 2D X-Z meridian profile and revolve 360 deg around +Z
    face = _build_meridian_face(p)
    shape = face.revolve(FreeCAD.Vector(0.0, 0.0, 0.0), FreeCAD.Vector(0.0, 0.0, 1.0), 360.0)

    cutters = []

    # 3a. 2x Ø4.20 mm radial Phase 1 latch pin bushing holes @ Z = 275.00 mm (90, 270 deg)
    for az in p["latch_pin_azimuths_deg"]:
        rad = math.radians(az)
        u = FreeCAD.Vector(math.cos(rad), math.sin(rad), 0.0)
        cutters.append(
            Part.makeCylinder(
                p["latch_pin_dia"] / 2.0,
                20.0,
                FreeCAD.Vector(70.0 * u.x, 70.0 * u.y, p["latch_pin_z"]),
                u,
            )
        )

    # 3b. 3x rim-foot pass-through notches (6.0 mm wide x 4.0 mm axial @ Z = 248->252, R = 75->80 mm)
    r_min = p["foot_notch_r_min"]
    r_span = p["foot_notch_r_max"] - r_min
    w = p["foot_notch_width"]
    z_n0 = p["foot_notch_z_min"]
    z_span = p["foot_notch_z_max"] - z_n0
    for az in p["foot_notch_azimuths_deg"]:
        notch = Part.makeBox(r_span, w, z_span, FreeCAD.Vector(r_min, -w / 2.0, z_n0))
        if abs(az) > 1e-9:
            notch.rotate(FreeCAD.Vector(0.0, 0.0, 0.0), FreeCAD.Vector(0.0, 0.0, 1.0), az)
        cutters.append(notch)

    shape = shape.cut(cutters)

    obj = doc.addObject("Part::Feature", p["part_id"])
    obj.Label = p["part_id"]
    obj.Shape = shape
    doc.recompute()

    if FreeCAD.GuiUp and obj.ViewObject is not None:
        obj.ViewObject.ShapeColor = p["color_rgb"]
        obj.ViewObject.Transparency = p["transparency"]

    # 4. Mandatory CADCHECK Verification (Global Rule 4)
    PART_ID = p["part_id"]
    DENSITY_G_CM3 = p["density_g_cm3"]
    assert shape.isValid(), "OCCT Shape INVALID!"
    assert len(shape.Solids) >= 1, "Not a closed solid!"
    assert len(shape.Solids) == 1, f"Expected 1 solid, got {len(shape.Solids)}!"
    bb = shape.BoundBox
    vol_cm3 = shape.Volume / 1000.0
    mass_g = vol_cm3 * DENSITY_G_CM3
    print(
        f"CADCHECK|{PART_ID}|valid={shape.isValid()}|solids={len(shape.Solids)}"
        f"|X=[{bb.XMin:.2f},{bb.XMax:.2f}]|Y=[{bb.YMin:.2f},{bb.YMax:.2f}]|Z=[{bb.ZMin:.2f},{bb.ZMax:.2f}]"
        f"|vol_cm3={vol_cm3:.2f}|mass_g={mass_g:.1f}"
    )

    assert abs(bb.XMin - (-p["r_base"])) <= 0.15, f"XMin mismatch: {bb.XMin}"
    assert abs(bb.XMax - p["r_base"]) <= 0.15, f"XMax mismatch: {bb.XMax}"
    assert abs(bb.YMin - (-p["r_base"])) <= 0.15, f"YMin mismatch: {bb.YMin}"
    assert abs(bb.YMax - p["r_base"]) <= 0.15, f"YMax mismatch: {bb.YMax}"
    assert abs(bb.ZMin - p["z_min"]) <= 0.15, f"ZMin mismatch: {bb.ZMin}"
    assert abs(bb.ZMax - p["z_max"]) <= 0.15, f"ZMax mismatch: {bb.ZMax}"
    mass_err_pct = abs(mass_g - p["target_mass_g"]) / p["target_mass_g"] * 100.0
    assert mass_err_pct <= 5.0, f"Mass {mass_g:.1f} g outside ±5% of {p['target_mass_g']} g ({mass_err_pct:.2f}%)"

    os.makedirs(os.path.dirname(FCSTD_PATH), exist_ok=True)
    os.makedirs(os.path.dirname(STEP_PATH), exist_ok=True)
    doc.saveAs(FCSTD_PATH)
    import Import
    Import.export([obj], STEP_PATH)

    print(f"SAVED|fcstd={FCSTD_PATH}|step={STEP_PATH}|mass_err_pct={mass_err_pct:.2f}%")
    return obj


if __name__ == "__main__":
    build_p04()

"""
UVCE Marvel — IN-SPACe Model Rocketry 2027 (Rev 2.2)
Stage B | Part 08: P08_AftThrustRing_Ply

Coordinate System (Global Rule 1):
  Origin (0, 0, 0) = Nose Cone external tip (Z = 0.00 mm)
  +Z = Aft axis (Z = 1632.00 -> 1650.00 mm for 18.00 mm Birch Plywood Aft Thrust/Shear Ring)
  Forward face (Z = 1632.00 mm) forms the positive aft stop for all 4x 172.00 mm TTW fin tabs.
  Aft face (Z = 1650.00 mm) sits flush with P01 Lower PVC rim and P06 Aft Thrust Lip Flange.

Phase II Onshape ShapeForge Mate Connectors (Global Rule 12):
  MC_FIN_TAB_AFT : origin=(0.00, 0.00, 1632.00), normal=(0.0, 0.0, 1.0) [+Z]
  MC_AFT_FLUSH   : origin=(0.00, 0.00, 1650.00), normal=(0.0, 0.0, 1.0) [+Z]
"""

import math
import os
import FreeCAD
import Part

PARAMS = {
    "part_id": "P08_AftThrustRing_Ply",
    "material": "Birch Plywood",
    "density_g_cm3": 0.63,
    "color_rgb": (0.78, 0.60, 0.38),
    "transparency": 0,
    "target_mass_g": 134.0,
    # Main Birch Plywood ring geometry (mm) — 0.20 mm radial slip fit in 157.0 PVC, 0.10 mm around 98.0 MMT
    "z_min": 1632.00,
    "z_max": 1650.00,
    "thickness": 18.00,
    "od": 156.60,
    "r_o": 78.30,
    "id": 98.20,
    "r_i": 49.10,
    # 4x M6 Tie-Rod axial through-holes on Ø128.00 mm BCD (r = 64.00 mm @ 45, 135, 225, 315 deg)
    "tierod_bcd": 128.00,
    "tierod_r": 64.00,
    "tierod_hole_dia": 6.50,
    "tierod_azimuths_deg": (45.0, 135.0, 225.0, 315.0),
    # 8x Radial M6 Shear Bolt bores (22.5 + 45*k deg @ Z = 1640.00 mm, 18.0 mm inward from OD: R = 60.3 -> 78.3 mm)
    "shear_bolt_z": 1640.00,
    "shear_bolt_dia": 6.40,
    "shear_bolt_depth": 18.00,
    "shear_bolt_azimuths_deg": (22.5, 67.5, 112.5, 157.5, 202.5, 247.5, 292.5, 337.5),
    # 1x Aft Rail Button M5 insert blind radial bore (45 deg @ Z = 1639.50 mm, Ø6.50 x 8.00 mm deep: R = 70.3 -> 78.3 mm)
    "rail_button_z": 1639.50,
    "rail_button_azimuth_deg": 45.0,
    "rail_button_insert_dia": 6.50,
    "rail_button_insert_depth": 8.00,
    "min_rail_to_tierod_wall_mm": 3.00,
}

WORKSPACE_ROOT = "/Users/jagathsrujan/Documents/internal model rocketry comepetetion 2027 uvce"
FCSTD_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/parts/P08_AftThrustRing_Ply.FCStd")
STEP_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/step/P08_AftThrustRing_Ply.step")


def build_p08(doc=None):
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

    r_i = p["r_i"]
    r_o = p["r_o"]
    z0 = p["z_min"]
    z1 = p["z_max"]

    # 1. Concentric Birch Plywood ring (Z = 1632.00 -> 1650.00 mm, OD 156.60 / ID 98.20 mm)
    outer_cyl = Part.makeCylinder(r_o, p["thickness"], FreeCAD.Vector(0.0, 0.0, z0), FreeCAD.Vector(0.0, 0.0, 1.0))
    inner_cyl = Part.makeCylinder(
        r_i, p["thickness"] + 2.0, FreeCAD.Vector(0.0, 0.0, z0 - 1.0), FreeCAD.Vector(0.0, 0.0, 1.0)
    )
    shape = outer_cyl.cut(inner_cyl)

    cutters = []
    tierod_45_cyl = None

    # 2a. 4x Ø6.50 mm axial tie-rod through-holes on Ø128.00 mm BCD @ 45, 135, 225, 315 deg
    for az in p["tierod_azimuths_deg"]:
        rad = math.radians(az)
        cx = p["tierod_r"] * math.cos(rad)
        cy = p["tierod_r"] * math.sin(rad)
        hole_cyl = Part.makeCylinder(
            p["tierod_hole_dia"] / 2.0,
            p["thickness"] + 2.0,
            FreeCAD.Vector(cx, cy, z0 - 1.0),
            FreeCAD.Vector(0.0, 0.0, 1.0),
        )
        if abs(az - 45.0) < 1e-6:
            tierod_45_cyl = hole_cyl
        cutters.append(hole_cyl)

    # 2b. 8x radial Ø6.40 mm shear bolt bores at Z = 1640.00 mm (22.5 + 45*k deg), 18.00 mm deep from OD
    r_shear_inner = r_o - p["shear_bolt_depth"]
    for az in p["shear_bolt_azimuths_deg"]:
        rad = math.radians(az)
        u = FreeCAD.Vector(math.cos(rad), math.sin(rad), 0.0)
        p_start = FreeCAD.Vector(r_shear_inner * u.x, r_shear_inner * u.y, p["shear_bolt_z"])
        cutters.append(Part.makeCylinder(p["shear_bolt_dia"] / 2.0, p["shear_bolt_depth"] + 2.0, p_start, u))

    # 2c. 1x blind radial Ø6.50 x 8.00 mm M5 insert bore at 45 deg, Z = 1639.50 mm (R = 70.30 -> 78.30 mm)
    rad_rb = math.radians(p["rail_button_azimuth_deg"])
    u_rb = FreeCAD.Vector(math.cos(rad_rb), math.sin(rad_rb), 0.0)
    r_rb_inner = r_o - p["rail_button_insert_depth"]
    p_rb = FreeCAD.Vector(r_rb_inner * u_rb.x, r_rb_inner * u_rb.y, p["rail_button_z"])
    rail_insert_cyl = Part.makeCylinder(
        p["rail_button_insert_dia"] / 2.0,
        p["rail_button_insert_depth"] + 2.0,
        p_rb,
        u_rb,
    )
    cutters.append(rail_insert_cyl)

    # 3. Verify minimum solid plywood wall between 45 deg rail-button insert bore and 45 deg M6 tie-rod hole >= 3.0 mm
    min_wall_3d_mm = tierod_45_cyl.distToShape(rail_insert_cyl)[0]
    min_wall_radial_mm = r_rb_inner - (p["tierod_r"] + p["tierod_hole_dia"] / 2.0)
    assert min_wall_3d_mm >= p["min_rail_to_tierod_wall_mm"], (
        f"Wall thickness {min_wall_3d_mm:.3f} mm < {p['min_rail_to_tierod_wall_mm']:.2f} mm!"
    )

    shape = shape.cut(cutters)
    shape.tessellate(0.005)

    obj = doc.addObject("Part::Feature", p["part_id"])
    obj.Label = p["part_id"]
    obj.Shape = shape
    if FreeCAD.GuiUp and obj.ViewObject is not None:
        obj.ViewObject.ShapeColor = p["color_rgb"]
        obj.ViewObject.Transparency = p["transparency"]
        obj.ViewObject.Deviation = 0.05
        obj.ViewObject.AngularDeflection = 5.0
    doc.recompute()
    obj.Shape.tessellate(0.005)
    shape = obj.Shape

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

    assert abs(bb.XMin - (-p["r_o"])) <= 0.05, f"XMin mismatch: {bb.XMin}"
    assert abs(bb.XMax - p["r_o"]) <= 0.05, f"XMax mismatch: {bb.XMax}"
    assert abs(bb.YMin - (-p["r_o"])) <= 0.05, f"YMin mismatch: {bb.YMin}"
    assert abs(bb.YMax - p["r_o"]) <= 0.05, f"YMax mismatch: {bb.YMax}"
    assert abs(bb.ZMin - p["z_min"]) <= 0.05, f"ZMin mismatch: {bb.ZMin}"
    assert abs(bb.ZMax - p["z_max"]) <= 0.05, f"ZMax mismatch: {bb.ZMax}"
    mass_err_pct = abs(mass_g - p["target_mass_g"]) / p["target_mass_g"] * 100.0
    assert mass_err_pct <= 5.0, f"Mass {mass_g:.1f} g outside ±5% of {p['target_mass_g']} g ({mass_err_pct:.2f}%)"

    os.makedirs(os.path.dirname(FCSTD_PATH), exist_ok=True)
    os.makedirs(os.path.dirname(STEP_PATH), exist_ok=True)
    doc.saveAs(FCSTD_PATH)
    try:
        import ImportGui
        ImportGui.export([obj], STEP_PATH)
    except Exception:
        import Import
        Import.export([obj], STEP_PATH)

    print(
        f"SAVED|fcstd={FCSTD_PATH}|step={STEP_PATH}"
        f"|min_wall_3d_mm={min_wall_3d_mm:.2f}|min_wall_radial_mm={min_wall_radial_mm:.2f}"
        f"|mass_err_pct={mass_err_pct:.2f}%"
    )
    return obj


if __name__ == "__main__":
    build_p08()

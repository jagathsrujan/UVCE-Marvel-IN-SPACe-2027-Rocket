"""
UVCE Marvel — IN-SPACe Model Rocketry 2027 (Rev 2.2)
Stage B | Part 09: P09_MiddleCenteringRing_Ply

Coordinate System (Global Rule 1):
  Origin (0, 0, 0) = Nose Cone external tip (Z = 0.00 mm)
  +Z = Aft axis (Z = 1454.00 -> 1460.00 mm for 6.00 mm Birch Plywood Middle Centering Ring)
  Aft face (Z = 1460.00 mm) sits flush (+0.00 mm) against the forward leading edge of all 4x 172.00 mm fin tabs.

Phase II Onshape ShapeForge Mate Connectors (Global Rule 12):
  MC_FWD_FACE    : origin=(0.00, 0.00, 1454.00), normal=(0.0, 0.0, 1.0) [+Z]
  MC_FIN_TAB_FWD : origin=(0.00, 0.00, 1460.00), normal=(0.0, 0.0, 1.0) [+Z]
"""

import math
import os
import FreeCAD
import Part

PARAMS = {
    "part_id": "P09_MiddleCenteringRing_Ply",
    "material": "Birch Plywood",
    "density_g_cm3": 0.63,
    "color_rgb": (0.78, 0.60, 0.38),
    "transparency": 0,
    "target_mass_g": 44.7,
    # Middle centering ring geometry (mm)
    "z_min": 1454.00,
    "z_max": 1460.00,
    "thickness": 6.00,
    "od": 156.60,
    "r_o": 78.30,
    "id": 98.20,
    "r_i": 49.10,
    # 4x M6 Tie-Rod axial through-holes on Ø128.00 mm BCD (r = 64.00 mm @ 45, 135, 225, 315 deg)
    "tierod_bcd": 128.00,
    "tierod_r": 64.00,
    "tierod_hole_dia": 6.50,
    "tierod_azimuths_deg": (45.0, 135.0, 225.0, 315.0),
}

WORKSPACE_ROOT = "/Users/jagathsrujan/Documents/internal model rocketry comepetetion 2027 uvce"
FCSTD_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/parts/P09_MiddleCenteringRing_Ply.FCStd")
STEP_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/step/P09_MiddleCenteringRing_Ply.step")


def build_p09(doc=None):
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

    # 1. Concentric Birch Plywood centering ring (Z = 1454.00 -> 1460.00 mm, OD 156.60 / ID 98.20 mm)
    outer_cyl = Part.makeCylinder(r_o, p["thickness"], FreeCAD.Vector(0.0, 0.0, z0), FreeCAD.Vector(0.0, 0.0, 1.0))
    inner_cyl = Part.makeCylinder(
        r_i, p["thickness"] + 2.0, FreeCAD.Vector(0.0, 0.0, z0 - 1.0), FreeCAD.Vector(0.0, 0.0, 1.0)
    )
    shape = outer_cyl.cut(inner_cyl)

    # 2. 4x Ø6.50 mm axial M6 tie-rod through-holes on Ø128.00 mm BCD @ 45, 135, 225, 315 deg
    cutters = []
    for az in p["tierod_azimuths_deg"]:
        rad = math.radians(az)
        cx = p["tierod_r"] * math.cos(rad)
        cy = p["tierod_r"] * math.sin(rad)
        cutters.append(
            Part.makeCylinder(
                p["tierod_hole_dia"] / 2.0,
                p["thickness"] + 2.0,
                FreeCAD.Vector(cx, cy, z0 - 1.0),
                FreeCAD.Vector(0.0, 0.0, 1.0),
            )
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

    # 3. Mandatory CADCHECK Verification (Global Rule 4)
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

    print(f"SAVED|fcstd={FCSTD_PATH}|step={STEP_PATH}|mass_err_pct={mass_err_pct:.2f}%")
    return obj


if __name__ == "__main__":
    build_p09()

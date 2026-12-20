"""
UVCE Marvel — IN-SPACe Model Rocketry 2027 (Rev 2.2)
Stage A | Part 03: P03_AvionicsCoupler_G10

Coordinate System (Global Rule 1):
  Origin (0, 0, 0) = Nose Cone external tip (Z = 0.00 mm)
  +Z = Aft axis (Z = 760.00 -> 960.00 mm for Avionics Separation Coupler)
  Upper 90 mm (Z = 760 -> 850) permanently pinned to P02_UpperBodyTube_PVC
  Lower 110 mm (Z = 850 -> 960) slip-fitted & M3 shear-pinned to P01_LowerBodyTube_PVC

Phase II Onshape ShapeForge Mate Connectors (Global Rule 12):
  MC_SEAM   : origin=(0.00, 0.00, 850.00), normal=(0.0, 0.0, 1.0) [+Z]
  MC_AFT_BH : origin=(0.00, 0.00, 960.00), normal=(0.0, 0.0, 1.0) [+Z]
"""

import math
import os
import FreeCAD
import Part

PARAMS = {
    "part_id": "P03_AvionicsCoupler_G10",
    "material": "G10 Fiberglass",
    "density_g_cm3": 1.85,
    "color_rgb": (0.88, 0.72, 0.25),
    "transparency": 0,
    "target_mass_g": 286.0,
    # Main hollow tube geometry (mm) — 0.25 mm radial slip fit inside 157.00 mm PVC ID
    "z_min": 760.00,
    "z_max": 960.00,
    "length": 200.00,
    "od": 156.50,
    "r_o": 78.25,
    "id": 153.30,
    "r_i": 76.65,
    "wall": 1.60,
    "aft_chamfer_mm": 0.50,
    # 4x Permanent Upper Lock Holes (aligns with P02 @ Z = 805.00 mm)
    "coupler_lock_azimuths_deg": (45.0, 135.0, 225.0, 315.0),
    "coupler_lock_z": 805.00,
    "coupler_lock_dia": 4.20,
    # 4x M3 Nylon 6/6 Shear Pin Holes (aligns with P01 @ Z = 875.00 mm)
    "shear_pin_azimuths_deg": (0.0, 90.0, 180.0, 270.0),
    "shear_pin_z": 875.00,
    "shear_pin_dia": 3.20,
    # 1x Avionics Rotary Arming Switch Port (aligns with P02 @ Z = 825.00 mm, 180 deg)
    "arming_port_azimuth_deg": 180.0,
    "arming_port_z": 825.00,
    "arming_port_dia": 12.00,
    # 1x Phase 3 CO2 RBF Safety Pin Access Port (aligns with P01 @ Z = 935.00 mm, 135 deg)
    "rbf_port_azimuth_deg": 135.0,
    "rbf_port_z": 935.00,
    "rbf_port_dia": 8.00,
}

WORKSPACE_ROOT = "/Users/jagathsrujan/Documents/internal model rocketry comepetetion 2027 uvce"
FCSTD_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/parts/P03_AvionicsCoupler_G10.FCStd")
STEP_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/step/P03_AvionicsCoupler_G10.step")


def _radial_hole(dia: float, z_pos: float, az_deg: float, r_start: float = 70.0, r_end: float = 85.0) -> Part.Shape:
    rad = math.radians(az_deg)
    u = FreeCAD.Vector(math.cos(rad), math.sin(rad), 0.0)
    p0 = FreeCAD.Vector(r_start * u.x, r_start * u.y, z_pos)
    return Part.makeCylinder(dia / 2.0, r_end - r_start, p0, u)


def build_p03(doc=None):
    p = PARAMS
    if doc is None:
        doc = FreeCAD.ActiveDocument
        if doc is None or doc.Name != p["part_id"]:
            doc = FreeCAD.newDocument(p["part_id"])

    for existing in list(doc.Objects):
        doc.removeObject(existing.Name)

    # 1. Revolved hollow G10 tube (Z = 760.00 -> 960.00 mm) with exact 0.50 mm x 45 deg outer aft chamfer
    r_i = p["r_i"]
    r_o = p["r_o"]
    z0 = p["z_min"]
    z1 = p["z_max"]
    c = p["aft_chamfer_mm"]

    pts = [
        FreeCAD.Vector(r_i, 0.0, z0),
        FreeCAD.Vector(r_o, 0.0, z0),
        FreeCAD.Vector(r_o, 0.0, z1 - c),
        FreeCAD.Vector(r_o - c, 0.0, z1),
        FreeCAD.Vector(r_i, 0.0, z1),
        FreeCAD.Vector(r_i, 0.0, z0),
    ]
    wire = Part.makePolygon(pts)
    face = Part.Face(wire)
    shape = face.revolve(FreeCAD.Vector(0.0, 0.0, 0.0), FreeCAD.Vector(0.0, 0.0, 1.0), 360.0)

    cutters = []

    # 2a. 4x Ø4.20 mm permanent upper coupler lock holes @ Z = 805.00 mm (45 + 90*k deg)
    for az in p["coupler_lock_azimuths_deg"]:
        cutters.append(_radial_hole(p["coupler_lock_dia"], p["coupler_lock_z"], az))

    # 2b. 4x Ø3.20 mm M3 shear pin holes @ Z = 875.00 mm (0 + 90*k deg)
    for az in p["shear_pin_azimuths_deg"]:
        cutters.append(_radial_hole(p["shear_pin_dia"], p["shear_pin_z"], az))

    # 2c. 1x Ø12.00 mm arming switch port @ Z = 825.00 mm (180 deg)
    cutters.append(_radial_hole(p["arming_port_dia"], p["arming_port_z"], p["arming_port_azimuth_deg"]))

    # 2d. 1x Ø8.00 mm RBF safety pin access port @ Z = 935.00 mm (135 deg)
    cutters.append(_radial_hole(p["rbf_port_dia"], p["rbf_port_z"], p["rbf_port_azimuth_deg"]))

    shape = shape.cut(cutters)

    obj = doc.addObject("Part::Feature", p["part_id"])
    obj.Label = p["part_id"]
    obj.Shape = shape
    doc.recompute()

    if FreeCAD.GuiUp and obj.ViewObject is not None:
        obj.ViewObject.ShapeColor = p["color_rgb"]
        obj.ViewObject.Transparency = p["transparency"]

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
    build_p03()

"""
UVCE Marvel — IN-SPACe Model Rocketry 2027 (Rev 2.2)
Stage A | Part 02: P02_UpperBodyTube_PVC

Coordinate System (Global Rule 1):
  Origin (0, 0, 0) = Nose Cone external tip (Z = 0.00 mm)
  +Z = Aft axis (Z = 250.00 -> 850.00 mm for Upper Body Tube)
  +X = 0 deg (Tether Anchor), +Y = 90 deg (Nose Latch Pin #1),
  -X = 180 deg (Arming Switch Port), -Y = 270 deg (Nose Latch Pin #2)

Phase II Onshape ShapeForge Mate Connectors (Global Rule 12):
  MC_NOSE_RIM : origin=(0.00, 0.00, 250.00), normal=(0.0, 0.0, 1.0) [+Z]
  MC_AFT_SEAM : origin=(0.00, 0.00, 850.00), normal=(0.0, 0.0, 1.0) [+Z]
"""

import math
import os
import FreeCAD
import Part

PARAMS = {
    "part_id": "P02_UpperBodyTube_PVC",
    "material": "uPVC",
    "density_g_cm3": 1.39,
    "color_rgb": (0.86, 0.88, 0.90),
    "transparency": 0,
    "target_mass_g": 1680.0,
    # Main cylinder geometry (mm) — dead-flat squared rims at Z = 250.00 & 850.00
    "z_min": 250.00,
    "z_max": 850.00,
    "length": 600.00,
    "od": 165.00,
    "r_o": 82.50,
    "id": 157.00,
    "r_i": 78.50,
    "wall": 4.00,
    # 4x Static Barometric Vent Holes (Global Rule 9)
    "static_vent_azimuths_deg": (45.0, 135.0, 225.0, 315.0),
    "static_vent_z": 305.00,
    "static_vent_dia": 3.00,
    # 2x Phase 1 Nose Latch Pin Holes
    "nose_latch_azimuths_deg": (90.0, 270.0),
    "nose_latch_z": 275.00,
    "nose_latch_dia": 4.20,
    # 1x Phase 1 Kevlar Tether Anchor Hole
    "tether_anchor_azimuth_deg": 0.0,
    "tether_anchor_z": 258.00,
    "tether_anchor_dia": 5.30,
    # 4x Upper Coupler Permanent Pinning Holes
    "coupler_lock_azimuths_deg": (45.0, 135.0, 225.0, 315.0),
    "coupler_lock_z": 805.00,
    "coupler_lock_dia": 4.20,
    # 1x Avionics Rotary Arming Switch Port
    "arming_port_azimuth_deg": 180.0,
    "arming_port_z": 825.00,
    "arming_port_dia": 12.00,
}

WORKSPACE_ROOT = "/Users/jagathsrujan/Documents/internal model rocketry comepetetion 2027 uvce"
FCSTD_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/parts/P02_UpperBodyTube_PVC.FCStd")
STEP_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/step/P02_UpperBodyTube_PVC.step")


def _radial_hole(dia: float, z_pos: float, az_deg: float, r_start: float = 72.0, r_end: float = 90.0) -> Part.Shape:
    rad = math.radians(az_deg)
    u = FreeCAD.Vector(math.cos(rad), math.sin(rad), 0.0)
    p0 = FreeCAD.Vector(r_start * u.x, r_start * u.y, z_pos)
    return Part.makeCylinder(dia / 2.0, r_end - r_start, p0, u)


def build_p02(doc=None):
    p = PARAMS
    if doc is None:
        doc = FreeCAD.ActiveDocument
        if doc is None or doc.Name != p["part_id"]:
            doc = FreeCAD.newDocument(p["part_id"])

    for existing in list(doc.Objects):
        doc.removeObject(existing.Name)

    # 1. Concentric hollow PVC cylinder (Z = 250.00 -> 850.00 mm) with dead-flat end faces
    outer_cyl = Part.makeCylinder(
        p["r_o"],
        p["length"],
        FreeCAD.Vector(0.0, 0.0, p["z_min"]),
        FreeCAD.Vector(0.0, 0.0, 1.0),
    )
    inner_cyl = Part.makeCylinder(
        p["r_i"],
        p["length"] + 2.0,
        FreeCAD.Vector(0.0, 0.0, p["z_min"] - 1.0),
        FreeCAD.Vector(0.0, 0.0, 1.0),
    )
    shape = outer_cyl.cut(inner_cyl)

    cutters = []

    # 2a. 4x Ø3.00 mm static barometric vents @ Z = 305.00 mm (45, 135, 225, 315 deg)
    for az in p["static_vent_azimuths_deg"]:
        cutters.append(_radial_hole(p["static_vent_dia"], p["static_vent_z"], az))

    # 2b. 2x Ø4.20 mm Phase 1 nose latch pin holes @ Z = 275.00 mm (90, 270 deg)
    for az in p["nose_latch_azimuths_deg"]:
        cutters.append(_radial_hole(p["nose_latch_dia"], p["nose_latch_z"], az))

    # 2c. 1x Ø5.30 mm Phase 1 Kevlar tether anchor hole @ Z = 258.00 mm (0 deg)
    cutters.append(_radial_hole(p["tether_anchor_dia"], p["tether_anchor_z"], p["tether_anchor_azimuth_deg"]))

    # 2d. 4x Ø4.20 mm upper coupler permanent lock holes @ Z = 805.00 mm (45, 135, 225, 315 deg)
    for az in p["coupler_lock_azimuths_deg"]:
        cutters.append(_radial_hole(p["coupler_lock_dia"], p["coupler_lock_z"], az))

    # 2e. 1x Ø12.00 mm avionics rotary arming switch port @ Z = 825.00 mm (180 deg)
    cutters.append(_radial_hole(p["arming_port_dia"], p["arming_port_z"], p["arming_port_azimuth_deg"]))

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
    build_p02()

"""
UVCE Marvel — IN-SPACe Model Rocketry 2027 (Rev 2.2)
Stage B | Part 07: P07_MotorRetentionCap_Al

Coordinate System (Global Rule 1):
  Origin (0, 0, 0) = Nose Cone external tip (Z = 0.00 mm)
  +Z = Aft axis (Z = 1656.00 -> 1659.00 mm for Removable 6061-T6 Al Motor Retention Cap)
  OD = 114.00 mm (R = 57.00 mm) clears M6 tie-rod washers (R = 58.00 -> 70.00 mm) by +1.00 mm radially & 45 deg azimuthally.
  ID = 90.00 mm (R = 45.00 mm) forms a 2.00 mm radial inner retention lip over the 94.00 mm motor aft closure.

Phase II Onshape ShapeForge Mate Connectors (Global Rule 12):
  MC_LIP_MOUNT : origin=(0.00, 0.00, 1656.00), normal=(0.0, 0.0, 1.0) [+Z]
  MC_AFT_FACE  : origin=(0.00, 0.00, 1659.00), normal=(0.0, 0.0, 1.0) [+Z]
"""

import math
import os
import FreeCAD
import Part

PARAMS = {
    "part_id": "P07_MotorRetentionCap_Al",
    "material": "6061-T6 Aluminum",
    "density_g_cm3": 2.70,
    "color_rgb": (0.72, 0.76, 0.82),
    "transparency": 0,
    "target_mass_g": 31.0,
    # Annular retention cap geometry (mm)
    "z_min": 1656.00,
    "z_max": 1659.00,
    "thickness": 3.00,
    "od": 114.00,
    "r_o": 57.00,
    "id": 90.00,
    "r_i": 45.00,
    "aft_outer_chamfer_mm": 0.30,
    # Tie-rod washer clearance envelope on Ø128.00 mm BCD (Ø12.0 mm washer => r_min = 64.0 - 6.0 = 58.0 mm)
    "tierod_bcd_r": 64.00,
    "tierod_washer_od": 12.00,
    "r_washer_min": 58.00,
    # 4x M5 SHCS clearance holes on Ø104.00 mm BCD (r = 52.00 mm @ 0, 90, 180, 270 deg)
    "cap_bcd": 104.00,
    "cap_r": 52.00,
    "cap_hole_dia": 5.30,
    "cap_azimuths_deg": (0.0, 90.0, 180.0, 270.0),
}

WORKSPACE_ROOT = "/Users/jagathsrujan/Documents/internal model rocketry comepetetion 2027 uvce"
FCSTD_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/parts/P07_MotorRetentionCap_Al.FCStd")
STEP_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/step/P07_MotorRetentionCap_Al.step")


def build_p07(doc=None):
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

    # 1. Revolved annular retention ring (Z = 1656.00 -> 1659.00 mm, OD 114.00 / ID 90.00 mm)
    r_i = p["r_i"]
    r_o = p["r_o"]
    z0 = p["z_min"]
    z1 = p["z_max"]
    c = p["aft_outer_chamfer_mm"]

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

    # 2. 4x Ø5.30 mm M5 SHCS clearance holes on Ø104.00 mm BCD @ 0, 90, 180, 270 deg
    cutters = []
    for az in p["cap_azimuths_deg"]:
        rad = math.radians(az)
        cx = p["cap_r"] * math.cos(rad)
        cy = p["cap_r"] * math.sin(rad)
        cutters.append(
            Part.makeCylinder(
                p["cap_hole_dia"] / 2.0,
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

    # 3. Explicit radial clearance assertion vs M6 tie-rod washers (R_max = 57.0 < R_washer_min = 58.0 mm)
    r_washer_min = p["tierod_bcd_r"] - (p["tierod_washer_od"] / 2.0)
    radial_washer_gap_mm = r_washer_min - r_o
    assert r_o < r_washer_min, f"Cap R_max ({r_o}) encroaches on tie-rod washer R_min ({r_washer_min})!"
    assert radial_washer_gap_mm >= 1.0 - 1e-6, f"Radial washer gap {radial_washer_gap_mm:.2f} mm < 1.00 mm!"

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
        f"|R_max={r_o:.2f}|R_washer_min={r_washer_min:.2f}|washer_gap_mm={radial_washer_gap_mm:.2f}"
        f"|mass_err_pct={mass_err_pct:.2f}%"
    )
    return obj


if __name__ == "__main__":
    build_p07()

"""
UVCE Marvel — IN-SPACe Model Rocketry 2027 (Rev 2.2)
Stage B | Part 06: P06_AftThrustLipFlange_Al

Coordinate System (Global Rule 1):
  Origin (0, 0, 0) = Nose Cone external tip (Z = 0.00 mm)
  +Z = Aft axis (Z = 1650.00 -> 1656.00 mm for 6061-T6 Al Aft Thrust Lip Flange)
  Outer 4.00 mm radial annulus (R = 78.50 -> 82.50 mm, 2023 mm^2) bears directly on squared PVC aft rim.
  Forward MMT pilot pocket (Z = 1650.00 -> 1651.50 mm, OD 98.30 / ID 94.00 mm) centers the 98 mm MMT.

Phase II Onshape ShapeForge Mate Connectors (Global Rule 12):
  MC_PVC_SEAT  : origin=(0.00, 0.00, 1650.00), normal=(0.0, 0.0, 1.0) [+Z]
  MC_CAP_MOUNT : origin=(0.00, 0.00, 1656.00), normal=(0.0, 0.0, 1.0) [+Z]
"""

import math
import os
import FreeCAD
import Part

PARAMS = {
    "part_id": "P06_AftThrustLipFlange_Al",
    "material": "6061-T6 Aluminum",
    "density_g_cm3": 2.70,
    "color_rgb": (0.72, 0.76, 0.82),
    "transparency": 0,
    "target_mass_g": 234.0,
    # Main thrust lip flange geometry (mm)
    "z_min": 1650.00,
    "z_max": 1656.00,
    "thickness": 6.00,
    "od": 165.00,
    "r_o": 82.50,
    "id": 94.00,
    "r_i": 47.00,
    "aft_outer_chamfer_mm": 0.50,
    # Forward face concentric MMT pilot pocket (Z = 1650.00 -> 1651.50 mm)
    "pilot_depth": 1.50,
    "pilot_od": 98.30,
    "pilot_r_o": 49.15,
    # 4x M6 Tie-Rod through-holes on Ø128.00 mm BCD (r = 64.00 mm @ 45, 135, 225, 315 deg)
    "tierod_bcd": 128.00,
    "tierod_r": 64.00,
    "tierod_hole_dia": 6.50,
    "tierod_azimuths_deg": (45.0, 135.0, 225.0, 315.0),
    # 4x M5 Retention Cap tap-drill holes on Ø104.00 mm BCD (r = 52.00 mm @ 0, 90, 180, 270 deg)
    "cap_bcd": 104.00,
    "cap_r": 52.00,
    "cap_tap_dia": 4.20,
    "cap_azimuths_deg": (0.0, 90.0, 180.0, 270.0),
}

WORKSPACE_ROOT = "/Users/jagathsrujan/Documents/internal model rocketry comepetetion 2027 uvce"
FCSTD_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/parts/P06_AftThrustLipFlange_Al.FCStd")
STEP_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/step/P06_AftThrustLipFlange_Al.step")


def _axial_hole(dia: float, r_bcd: float, az_deg: float, z0: float, z1: float) -> Part.Shape:
    rad = math.radians(az_deg)
    cx = r_bcd * math.cos(rad)
    cy = r_bcd * math.sin(rad)
    return Part.makeCylinder(
        dia / 2.0,
        (z1 - z0) + 2.0,
        FreeCAD.Vector(cx, cy, z0 - 1.0),
        FreeCAD.Vector(0.0, 0.0, 1.0),
    )


def build_p06(doc=None):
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

    # 1. Revolved main flange with forward Ø98.30 x 1.50 mm MMT pilot pocket & 0.50 mm outer aft chamfer
    r_i = p["r_i"]
    r_p = p["pilot_r_o"]
    r_o = p["r_o"]
    z0 = p["z_min"]
    z_p = z0 + p["pilot_depth"]
    z1 = p["z_max"]
    c = p["aft_outer_chamfer_mm"]

    pts = [
        FreeCAD.Vector(r_p, 0.0, z0),
        FreeCAD.Vector(r_o, 0.0, z0),
        FreeCAD.Vector(r_o, 0.0, z1 - c),
        FreeCAD.Vector(r_o - c, 0.0, z1),
        FreeCAD.Vector(r_i, 0.0, z1),
        FreeCAD.Vector(r_i, 0.0, z_p),
        FreeCAD.Vector(r_p, 0.0, z_p),
        FreeCAD.Vector(r_p, 0.0, z0),
    ]
    wire = Part.makePolygon(pts)
    face = Part.Face(wire)
    shape = face.revolve(FreeCAD.Vector(0.0, 0.0, 0.0), FreeCAD.Vector(0.0, 0.0, 1.0), 360.0)

    cutters = []
    # 2a. 4x Ø6.50 mm M6 tie-rod holes on Ø128.00 mm BCD @ 45, 135, 225, 315 deg
    for az in p["tierod_azimuths_deg"]:
        cutters.append(_axial_hole(p["tierod_hole_dia"], p["tierod_r"], az, z0, z1))

    # 2b. 4x Ø4.20 mm M5 tap-drill holes on Ø104.00 mm BCD @ 0, 90, 180, 270 deg
    for az in p["cap_azimuths_deg"]:
        cutters.append(_axial_hole(p["cap_tap_dia"], p["cap_r"], az, z0, z1))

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

    # 3. Verify 360 deg PVC bearing annulus & zero motor bore intrusion (Rule 8)
    pvc_bearing_area_mm2 = math.pi * (82.50**2 - 78.50**2)
    bore_gauge = Part.makeCylinder(
        r_i - 1e-3,
        p["thickness"] + 4.0,
        FreeCAD.Vector(0.0, 0.0, z0 - 2.0),
        FreeCAD.Vector(0.0, 0.0, 1.0),
    )
    bore_intrusion_mm3 = shape.common(bore_gauge).Volume
    assert bore_intrusion_mm3 <= 1e-4, f"Motor bore intrusion: {bore_intrusion_mm3:.4f} mm^3"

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
        f"|pvc_bearing_mm2={pvc_bearing_area_mm2:.1f}|bore_intrusion_mm3={bore_intrusion_mm3:.4f}"
        f"|mass_err_pct={mass_err_pct:.2f}%"
    )
    return obj


if __name__ == "__main__":
    build_p06()

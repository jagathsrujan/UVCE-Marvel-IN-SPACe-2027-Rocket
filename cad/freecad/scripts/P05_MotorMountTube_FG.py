"""
UVCE Marvel — IN-SPACe Model Rocketry 2027 (Rev 2.2)
Stage B | Part 05: P05_MotorMountTube_FG

Coordinate System (Global Rule 1):
  Origin (0, 0, 0) = Nose Cone external tip (Z = 0.00 mm)
  +Z = Aft axis (Z = 1337.00 -> 1650.00 mm for Fiberglass Motor Mount Tube)
  Zero radial holes: ID = 94.00 mm (R_i = 47.00 mm) motor bore is 100% smooth & gas-sealed.

Phase II Onshape ShapeForge Mate Connectors (Global Rule 12):
  MC_FWD : origin=(0.00, 0.00, 1337.00), normal=(0.0, 0.0, 1.0) [+Z]
  MC_AFT : origin=(0.00, 0.00, 1650.00), normal=(0.0, 0.0, 1.0) [+Z]
"""

import os
import FreeCAD
import Part

PARAMS = {
    "part_id": "P05_MotorMountTube_FG",
    "material": "Fiberglass",
    "density_g_cm3": 1.85,
    "color_rgb": (0.88, 0.72, 0.25),
    "transparency": 0,
    "target_mass_g": 349.3,
    # Concentric motor mount tube geometry (mm) — houses 94 x 313 mm motor envelope
    "z_min": 1337.00,
    "z_max": 1650.00,
    "length": 313.00,
    "od": 98.00,
    "r_o": 49.00,
    "id": 94.00,
    "r_i": 47.00,
    "wall": 2.00,
    # 0.50 mm x 45 deg internal lead-in chamfer at Z = 1650.00 mm for smooth rear motor insertion
    "aft_inner_chamfer_mm": 0.50,
}

WORKSPACE_ROOT = "/Users/jagathsrujan/Documents/internal model rocketry comepetetion 2027 uvce"
FCSTD_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/parts/P05_MotorMountTube_FG.FCStd")
STEP_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/step/P05_MotorMountTube_FG.step")


def build_p05(doc=None):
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

    # 1. Revolved concentric fiberglass tube (Z = 1337.00 -> 1650.00 mm)
    #    with 0.50 mm x 45 deg internal lead-in chamfer at Z = 1650.00 mm (zero radial holes)
    r_i = p["r_i"]
    r_o = p["r_o"]
    z0 = p["z_min"]
    z1 = p["z_max"]
    c = p["aft_inner_chamfer_mm"]

    pts = [
        FreeCAD.Vector(r_i, 0.0, z0),
        FreeCAD.Vector(r_o, 0.0, z0),
        FreeCAD.Vector(r_o, 0.0, z1),
        FreeCAD.Vector(r_i + c, 0.0, z1),
        FreeCAD.Vector(r_i, 0.0, z1 - c),
        FreeCAD.Vector(r_i, 0.0, z0),
    ]
    wire = Part.makePolygon(pts)
    face = Part.Face(wire)
    shape = face.revolve(FreeCAD.Vector(0.0, 0.0, 0.0), FreeCAD.Vector(0.0, 0.0, 1.0), 360.0)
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

    # 2. Global Rule 8 check: Zero intrusion inside ID = 94.00 mm (R = 47.00 mm) motor bore
    bore_gauge = Part.makeCylinder(
        r_i - 1e-3,
        p["length"] + 4.0,
        FreeCAD.Vector(0.0, 0.0, z0 - 2.0),
        FreeCAD.Vector(0.0, 0.0, 1.0),
    )
    bore_intrusion_mm3 = shape.common(bore_gauge).Volume
    assert bore_intrusion_mm3 <= 1e-4, f"Motor bore intrusion detected: {bore_intrusion_mm3:.4f} mm^3"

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

    print(
        f"SAVED|fcstd={FCSTD_PATH}|step={STEP_PATH}"
        f"|bore_intrusion_mm3={bore_intrusion_mm3:.4f}|mass_err_pct={mass_err_pct:.2f}%"
    )
    return obj


if __name__ == "__main__":
    build_p05()

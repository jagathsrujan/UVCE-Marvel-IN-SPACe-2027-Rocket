"""
UVCE Marvel — IN-SPACe Model Rocketry 2027 (Rev 2.2)
Stage A | Part 01: P01_LowerBodyTube_PVC (Grounded Master Datum)

Coordinate System (Global Rule 1):
  Origin (0, 0, 0) = Nose Cone external tip (Z = 0.00 mm)
  +Z = Aft axis (Z = 850.00 -> 1650.00 mm for Lower Body Tube)
  +X = 0 deg (Fin #1), +Y = 90 deg (Fin #2), -X = 180 deg (Fin #3), -Y = 270 deg (Fin #4)
  45 deg (+X, +Y) = Launch Rail Buttons & NE M6 Thrust Tie-Rod

Phase II Onshape ShapeForge Mate Connectors (Global Rule 12):
  MC_FWD_SEAM : origin=(0.00, 0.00, 850.00),  normal=(0.0, 0.0, 1.0)  [+Z]
  MC_AFT_RIM  : origin=(0.00, 0.00, 1650.00), normal=(0.0, 0.0, 1.0)  [+Z]
  MC_FIN_0    : origin=(82.50, 0.00, 1632.00), normal=(1.0, 0.0, 0.0) [+X]
"""

import math
import os
import FreeCAD
import Part

PARAMS = {
    "part_id": "P01_LowerBodyTube_PVC",
    "material": "uPVC",
    "density_g_cm3": 1.39,
    "color_rgb": (0.86, 0.88, 0.90),
    "transparency": 0,
    "target_mass_g": 2215.0,
    # Main cylinder geometry (mm)
    "z_min": 850.00,
    "z_max": 1650.00,
    "length": 800.00,
    "od": 165.00,
    "r_o": 82.50,
    "id": 157.00,
    "r_i": 78.50,
    "wall": 4.00,
    # 4x Through-The-Wall (TTW) Fin Slots + crack-arrest end relief holes
    "fin_slot_azimuths_deg": (0.0, 90.0, 180.0, 270.0),
    "fin_slot_width": 4.20,
    "fin_slot_z_min": 1460.00,
    "fin_slot_z_max": 1632.00,
    "fin_slot_relief_dia": 6.00,
    # 4x M3 Nylon 6/6 Shear Pin Holes
    "shear_pin_azimuths_deg": (0.0, 90.0, 180.0, 270.0),
    "shear_pin_z": 875.00,
    "shear_pin_dia": 3.20,
    # 1x Phase 3 CO2 Remove-Before-Flight (RBF) Safety Pin Access Port
    "rbf_port_azimuth_deg": 135.0,
    "rbf_port_z": 935.00,
    "rbf_port_dia": 8.00,
    # 2x Delrin 1010 Launch Rail Button Mount Holes
    "rail_button_azimuth_deg": 45.0,
    "rail_button_z_list": (1016.50, 1639.50),
    "rail_button_dia": 5.30,
    # 16x DIN 7991 M6 Countersunk Radial Shear Bolt Holes (8x @ 1345, 8x @ 1640)
    "shear_bolt_azimuths_deg": tuple(22.5 + 45.0 * k for k in range(8)),
    "shear_bolt_z_list": (1345.00, 1640.00),
    "shear_bolt_bore_dia": 6.20,
    "shear_bolt_csk_od": 11.50,
    "shear_bolt_csk_angle_deg": 90.0,
}

WORKSPACE_ROOT = "/Users/jagathsrujan/Documents/internal model rocketry comepetetion 2027 uvce"
FCSTD_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/parts/P01_LowerBodyTube_PVC.FCStd")
STEP_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/step/P01_LowerBodyTube_PVC.step")


def _radial_hole(dia: float, z_pos: float, az_deg: float, r_start: float = 72.0, r_end: float = 90.0) -> Part.Shape:
    rad = math.radians(az_deg)
    u = FreeCAD.Vector(math.cos(rad), math.sin(rad), 0.0)
    p0 = FreeCAD.Vector(r_start * u.x, r_start * u.y, z_pos)
    return Part.makeCylinder(dia / 2.0, r_end - r_start, p0, u)


def _radial_countersunk_hole_parts(
    bore_dia: float,
    csk_od: float,
    csk_angle_deg: float,
    r_outer: float,
    z_pos: float,
    az_deg: float,
) -> tuple:
    rad = math.radians(az_deg)
    u = FreeCAD.Vector(math.cos(rad), math.sin(rad), 0.0)
    r_bore = bore_dia / 2.0
    r_csk = csk_od / 2.0
    half_angle_rad = math.radians(csk_angle_deg / 2.0)
    tan_half = math.tan(half_angle_rad)

    csk_depth = (r_csk - r_bore) / tan_half
    r_trans = r_outer - csk_depth
    r_cone_end = r_outer + 3.50
    r_cone_end_rad = r_bore + (r_cone_end - r_trans) * tan_half

    bore = Part.makeCylinder(
        r_bore,
        (r_outer + 6.0) - 72.0,
        FreeCAD.Vector(72.0 * u.x, 72.0 * u.y, z_pos),
        u,
    )
    cone = Part.makeCone(
        r_bore - 0.02 * tan_half,
        r_cone_end_rad,
        (r_cone_end - r_trans) + 0.02,
        FreeCAD.Vector((r_trans - 0.02) * u.x, (r_trans - 0.02) * u.y, z_pos),
        u,
    )
    return bore, cone


def _fin_slot_cutter(width: float, z_min: float, z_max: float, relief_dia: float, az_deg: float) -> Part.Shape:
    r_start = 72.0
    r_span = 18.0
    r_relief = relief_dia / 2.0
    box = Part.makeBox(
        r_span,
        width,
        z_max - z_min,
        FreeCAD.Vector(r_start, -width / 2.0, z_min),
    )
    relief_fwd = Part.makeCylinder(
        r_relief,
        r_span,
        FreeCAD.Vector(r_start, 0.0, z_min),
        FreeCAD.Vector(1.0, 0.0, 0.0),
    )
    relief_aft = Part.makeCylinder(
        r_relief,
        r_span,
        FreeCAD.Vector(r_start, 0.0, z_max),
        FreeCAD.Vector(1.0, 0.0, 0.0),
    )
    cutter = box.fuse([relief_fwd, relief_aft])
    if abs(az_deg) > 1e-9:
        cutter.rotate(FreeCAD.Vector(0.0, 0.0, 0.0), FreeCAD.Vector(0.0, 0.0, 1.0), az_deg)
    return cutter


def build_p01(doc=None):
    p = PARAMS
    if doc is None:
        doc = FreeCAD.ActiveDocument
        if doc is None or doc.Name != p["part_id"]:
            doc = FreeCAD.newDocument(p["part_id"])

    # Clear existing objects if rebuilding in-place
    for existing in list(doc.Objects):
        doc.removeObject(existing.Name)

    # 1. Base concentric hollow PVC cylinder (Z = 850.0 -> 1650.0 mm)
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

    # 2. 4x TTW fin slots (0, 90, 180, 270 deg) + Ø6.00 mm crack-arrest end relief holes
    for az in p["fin_slot_azimuths_deg"]:
        cutters.append(
            _fin_slot_cutter(
                p["fin_slot_width"],
                p["fin_slot_z_min"],
                p["fin_slot_z_max"],
                p["fin_slot_relief_dia"],
                az,
            )
        )

    # 3a. 4x Ø3.20 mm M3 shear pin holes @ Z = 875.00 mm
    for az in p["shear_pin_azimuths_deg"]:
        cutters.append(_radial_hole(p["shear_pin_dia"], p["shear_pin_z"], az))

    # 3b. 1x Ø8.00 mm RBF safety pin access port @ Z = 935.00 mm (135 deg)
    cutters.append(_radial_hole(p["rbf_port_dia"], p["rbf_port_z"], p["rbf_port_azimuth_deg"]))

    # 3c. 2x Ø5.30 mm launch rail button holes @ Z = 1016.50 & 1639.50 mm (45 deg)
    for z_rb in p["rail_button_z_list"]:
        cutters.append(_radial_hole(p["rail_button_dia"], z_rb, p["rail_button_azimuth_deg"]))

    # 3d. 16x countersunk M6 radial bolt holes @ Z = 1345.00 & 1640.00 mm (22.5 + 45*k deg)
    for z_sb in p["shear_bolt_z_list"]:
        for az in p["shear_bolt_azimuths_deg"]:
            cutters.extend(
                _radial_countersunk_hole_parts(
                    p["shear_bolt_bore_dia"],
                    p["shear_bolt_csk_od"],
                    p["shear_bolt_csk_angle_deg"],
                    p["r_o"],
                    z_sb,
                    az,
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

    # Bounding-box & mass assertions (±0.05 mm & ±5%)
    assert abs(bb.XMin - (-p["r_o"])) <= 0.05, f"XMin mismatch: {bb.XMin}"
    assert abs(bb.XMax - p["r_o"]) <= 0.05, f"XMax mismatch: {bb.XMax}"
    assert abs(bb.YMin - (-p["r_o"])) <= 0.05, f"YMin mismatch: {bb.YMin}"
    assert abs(bb.YMax - p["r_o"]) <= 0.05, f"YMax mismatch: {bb.YMax}"
    assert abs(bb.ZMin - p["z_min"]) <= 0.05, f"ZMin mismatch: {bb.ZMin}"
    assert abs(bb.ZMax - p["z_max"]) <= 0.05, f"ZMax mismatch: {bb.ZMax}"
    mass_err_pct = abs(mass_g - p["target_mass_g"]) / p["target_mass_g"] * 100.0
    assert mass_err_pct <= 5.0, f"Mass {mass_g:.1f} g outside ±5% of {p['target_mass_g']} g ({mass_err_pct:.2f}%)"

    # Save native .FCStd and AP214 .step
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
    build_p01()

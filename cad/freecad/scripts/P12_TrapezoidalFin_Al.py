"""
UVCE Marvel — IN-SPACe Model Rocketry 2027 (Rev 2.2)
Stage B | Part 12: P12_TrapezoidalFin_Al (Base Instance @ 0 deg / +X + 4x Polar Array)

Coordinate System (Global Rule 1 — Rev 2.2 Locked 1,000 m Flush Geometry):
  Origin (0, 0, 0) = Nose Cone external tip (Z = 0.00 mm)
  +Z = Aft axis, +X = 0 deg Fin #1 radial span axis:
    - External Fin Planform: X = 82.50 -> 342.50 mm (Span b = 260.00 mm)
      Root LE = (82.50, 1460.00), Root TE = (82.50, 1650.00) [c_r = 190.00 mm, 0.00 mm aft overhang]
      Tip  LE = (342.50, 1565.00), Tip  TE = (342.50, 1650.00) [c_t = 85.00 mm, Sweep = 105.00 mm / 22.0 deg]
    - Symmetric Double-Bevel Airfoil Section:
      t_max = 4.00 mm (Y = ±2.00 mm) across middle 60% chord; 20% LE & 20% TE symmetric tapers to 0.40 mm lands.
    - Through-The-Wall (TTW) Tab:
      X = 49.00 -> 82.50 mm (33.50 mm radial depth), Z = 1460.00 -> 1632.00 mm (172.00 mm flush between P09 & P08),
      uniform 4.00 mm thickness (Y = ±2.00 mm), with 4x Ø5.30 mm M5 bolt holes along Y at X = 61.00 mm,
      Z = [1486.0, 1526.0, 1566.0, 1606.0] mm (40.0 mm pitch).

Phase II Onshape ShapeForge Mate Connectors (Global Rule 12):
  MC_TAB_MMT_ROOT : origin=(49.00, 0.00, 1546.00), normal=(-1.0, 0.0, 0.0) [-X]
  MC_FIN_BODY_ROOT: origin=(82.50, 0.00, 1632.00), normal=(1.0, 0.0, 0.0)  [+X]
  MC_TAB_BOLT_1   : origin=(61.00, 0.00, 1486.00), normal=(0.0, 1.0, 0.0)  [+Y]
"""

import os
import FreeCAD
import Part

PARAMS = {
    "part_id": "P12_TrapezoidalFin_Al",
    "finset_id": "P12_FinSet_4x_Al",
    "material": "6061-T6 Aluminum",
    "density_g_cm3": 2.70,
    "color_rgb": (0.72, 0.76, 0.82),
    "transparency": 0,
    "target_mass_g": 368.0,  # Single fin target (~350-380 g; 4 fins ~1,471-1,512 g)
    # External fin planform (mm) — Base instance at 0 deg (+X)
    "x_root": 82.50,
    "span": 260.00,
    "x_tip": 342.50,
    "z_root_le": 1460.00,
    "z_root_te": 1650.00,
    "root_chord": 190.00,
    "sweep": 105.00,
    "z_tip_le": 1565.00,
    "z_tip_te": 1650.00,
    "tip_chord": 85.00,
    # Airfoil cross-section (mm)
    "thickness_max": 4.00,
    "edge_land_thickness": 0.40,
    "le_taper_frac": 0.20,
    "te_taper_frac": 0.20,
    # Through-The-Wall (TTW) rectangular tab (mm)
    "tab_x_min": 49.00,
    "tab_x_max": 82.50,
    "tab_z_min": 1460.00,
    "tab_z_max": 1632.00,
    "tab_thickness": 4.00,
    # 4x M5 bolt holes through tab along Y axis
    "bolt_x": 61.00,
    "bolt_dia": 5.30,
    "bolt_z_list": (1486.00, 1526.00, 1566.00, 1606.00),
    "polar_azimuths_deg": (0.0, 90.0, 180.0, 270.0),
}

WORKSPACE_ROOT = "/Users/jagathsrujan/Documents/internal model rocketry comepetetion 2027 uvce"
FCSTD_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/parts/P12_TrapezoidalFin_Al.FCStd")
STEP_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/step/P12_TrapezoidalFin_Al.step")
FINSET_FCSTD_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/parts/P12_FinSet_4x_Al.FCStd")
FINSET_STEP_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/step/P12_FinSet_4x_Al.step")


def _airfoil_wire(x_pos: float, z_le: float, chord: float, t_max: float, t_edge: float, f_le: float, f_te: float) -> Part.Wire:
    y_max = t_max / 2.0
    y_edge = t_edge / 2.0
    z1 = z_le + f_le * chord
    z2 = z_le + (1.0 - f_te) * chord
    z_te = z_le + chord

    # Counter-clockwise closed 6-vertex symmetric airfoil wire in the Y-Z plane at station X = x_pos
    pts = [
        FreeCAD.Vector(x_pos, -y_edge, z_le),
        FreeCAD.Vector(x_pos, +y_edge, z_le),
        FreeCAD.Vector(x_pos, +y_max, z1),
        FreeCAD.Vector(x_pos, +y_max, z2),
        FreeCAD.Vector(x_pos, +y_edge, z_te),
        FreeCAD.Vector(x_pos, -y_edge, z_te),
        FreeCAD.Vector(x_pos, -y_max, z2),
        FreeCAD.Vector(x_pos, -y_max, z1),
        FreeCAD.Vector(x_pos, -y_edge, z_le),
    ]
    return Part.makePolygon(pts)


def build_p12():
    p = PARAMS

    # 1. Loft external symmetric airfoil fin between Root (X = 82.50) and Tip (X = 342.50)
    w_root = _airfoil_wire(
        p["x_root"],
        p["z_root_le"],
        p["root_chord"],
        p["thickness_max"],
        p["edge_land_thickness"],
        p["le_taper_frac"],
        p["te_taper_frac"],
    )
    w_tip = _airfoil_wire(
        p["x_tip"],
        p["z_tip_le"],
        p["tip_chord"],
        p["thickness_max"],
        p["edge_land_thickness"],
        p["le_taper_frac"],
        p["te_taper_frac"],
    )
    ext_fin = Part.makeLoft([w_root, w_tip], True, True)

    # 2. Rectangular TTW tab (X = 49.00 -> 82.50 mm, Z = 1460.00 -> 1632.00 mm, Y = -2.00 -> +2.00 mm)
    ttw_tab = Part.makeBox(
        p["tab_x_max"] - p["tab_x_min"],
        p["tab_thickness"],
        p["tab_z_max"] - p["tab_z_min"],
        FreeCAD.Vector(p["tab_x_min"], -p["tab_thickness"] / 2.0, p["tab_z_min"]),
    )

    fin_solid = ext_fin.fuse(ttw_tab).removeSplitter()

    # 3. Cut 4x Ø5.30 mm M5 bolt holes along Y at X = 61.00 mm, Z = [1486.0, 1526.0, 1566.0, 1606.0] mm
    cutters = []
    for z_b in p["bolt_z_list"]:
        cutters.append(
            Part.makeCylinder(
                p["bolt_dia"] / 2.0,
                p["tab_thickness"] + 4.0,
                FreeCAD.Vector(p["bolt_x"], -(p["tab_thickness"] / 2.0 + 2.0), z_b),
                FreeCAD.Vector(0.0, 1.0, 0.0),
            )
        )

    shape = fin_solid.cut(cutters).removeSplitter()
    shape.tessellate(0.005)

    # 4. Global Rule 8 check: Zero intrusion inside ID = 94.00 mm (R = 47.00 mm) motor bore
    motor_bore = Part.makeCylinder(
        47.00 - 1e-3, 320.00, FreeCAD.Vector(0.0, 0.0, 1335.00), FreeCAD.Vector(0.0, 0.0, 1.0)
    )
    bore_intrusion_mm3 = shape.common(motor_bore).Volume
    assert bore_intrusion_mm3 <= 1e-4, f"Motor bore intrusion: {bore_intrusion_mm3:.4f} mm^3"

    # 5. Mandatory CADCHECK Verification (Global Rule 4)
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

    assert abs(bb.XMin - p["tab_x_min"]) <= 0.05, f"XMin mismatch: {bb.XMin}"
    assert abs(bb.XMax - p["x_tip"]) <= 0.05, f"XMax mismatch: {bb.XMax}"
    assert abs(bb.YMin - (-p["thickness_max"] / 2.0)) <= 0.05, f"YMin mismatch: {bb.YMin}"
    assert abs(bb.YMax - (p["thickness_max"] / 2.0)) <= 0.05, f"YMax mismatch: {bb.YMax}"
    assert abs(bb.ZMin - p["z_root_le"]) <= 0.05, f"ZMin mismatch: {bb.ZMin}"
    assert abs(bb.ZMax - p["z_root_te"]) <= 0.05, f"ZMax mismatch: {bb.ZMax}"
    mass_err_pct = abs(mass_g - p["target_mass_g"]) / p["target_mass_g"] * 100.0
    assert mass_err_pct <= 5.0, f"Mass {mass_g:.1f} g outside ±5% of {p['target_mass_g']} g ({mass_err_pct:.2f}%)"

    # Save single-fin .FCStd and .step
    os.makedirs(os.path.dirname(FCSTD_PATH), exist_ok=True)
    os.makedirs(os.path.dirname(STEP_PATH), exist_ok=True)
    if p["part_id"] in FreeCAD.listDocuments():
        FreeCAD.closeDocument(p["part_id"])
    doc_single = FreeCAD.newDocument(p["part_id"])
    obj_single = doc_single.addObject("Part::Feature", p["part_id"])
    obj_single.Label = p["part_id"]
    obj_single.Shape = shape
    doc_single.recompute()
    doc_single.saveAs(FCSTD_PATH)

    import Import
    Import.export([obj_single], STEP_PATH)

    # 6. Build & verify 4-fin polar array (0, 90, 180, 270 deg) for Master Assembly
    if p["finset_id"] in FreeCAD.listDocuments():
        FreeCAD.closeDocument(p["finset_id"])
    doc_set = FreeCAD.newDocument(p["finset_id"])
    set_objs = []
    set_shapes = []
    for az in p["polar_azimuths_deg"]:
        fin_rot = shape.copy()
        if abs(az) > 1e-9:
            fin_rot.rotate(FreeCAD.Vector(0.0, 0.0, 0.0), FreeCAD.Vector(0.0, 0.0, 1.0), az)
        fname = f"P12_TrapezoidalFin_Al_{int(az)}deg"
        fobj = doc_set.addObject("Part::Feature", fname)
        fobj.Label = fname
        fobj.Shape = fin_rot
        set_objs.append(fobj)
        set_shapes.append(fin_rot)
    doc_set.recompute()
    doc_set.saveAs(FINSET_FCSTD_PATH)
    Import.export(set_objs, FINSET_STEP_PATH)

    comp4 = Part.makeCompound(set_shapes)
    bb4 = comp4.BoundBox
    mass4_g = (comp4.Volume / 1000.0) * DENSITY_G_CM3
    print(
        f"CADCHECK|{p['finset_id']}|valid={comp4.isValid()}|solids={len(comp4.Solids)}"
        f"|X=[{bb4.XMin:.2f},{bb4.XMax:.2f}]|Y=[{bb4.YMin:.2f},{bb4.YMax:.2f}]|Z=[{bb4.ZMin:.2f},{bb4.ZMax:.2f}]"
        f"|vol_cm3={comp4.Volume/1000.0:.2f}|mass_g={mass4_g:.1f}"
    )
    print(
        f"SAVED|fcstd={FCSTD_PATH}|step={STEP_PATH}|finset_fcstd={FINSET_FCSTD_PATH}"
        f"|bore_intrusion_mm3={bore_intrusion_mm3:.4f}|mass_err_pct={mass_err_pct:.2f}%"
    )


if __name__ == "__main__":
    build_p12()

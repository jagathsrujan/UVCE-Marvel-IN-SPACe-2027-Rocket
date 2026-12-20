"""
UVCE Marvel — IN-SPACe Model Rocketry 2027 (Rev 2.2)
Stage B | Part 11: P11_FwdThrustBulkheadAndTieRods

Coordinate System (Global Rule 1):
  Origin (0, 0, 0) = Nose Cone external tip (Z = 0.00 mm)
  +Z = Aft axis:
    1. FwdThrustBulkhead_Ply : Z = 1322.00 -> 1334.00 mm (12.00 mm Birch Ply, OD 156.60 mm)
    2. FwdThrustPlate_Al     : Z = 1334.00 -> 1337.00 mm (3.00 mm 6061-T6 Al, OD 148.00 mm)
    3. TieRods_4xM6_SS       : 4x Ø6.00 mm smooth rods (Z = 1314.00 -> 1664.00 mm @ r = 64.00 mm, 45+90*k deg)
                               with Ø12.0 x 1.6 mm washers & M6 hex nuts seated at Z = 1322.00 and Z = 1656.00 mm,
                               plus 1x Ø6.00 mm forged U-bolt loop protruding -20.00 mm (Z = 1302.00 -> 1322.00 mm,
                               legs terminating flush at Z = 1337.00 mm so 0.00 mm^3 enters the motor bore).

Phase II Onshape ShapeForge Mate Connectors (Global Rule 12):
  MC_RECOVERY_ANCHOR : origin=(0.00, 0.00, 1305.00), normal=(0.0, 0.0, -1.0) [-Z]
  MC_BH_FWD_FACE     : origin=(0.00, 0.00, 1322.00), normal=(0.0, 0.0, 1.0)  [+Z]
  MC_MMT_THRUST_SEAT : origin=(0.00, 0.00, 1337.00), normal=(0.0, 0.0, 1.0)  [+Z]
  MC_AFT_CLAMP_PLANE : origin=(0.00, 0.00, 1656.00), normal=(0.0, 0.0, 1.0)  [+Z]
"""

import math
import os
import FreeCAD
import Part

PARAMS = {
    "part_id": "P11_FwdThrustBulkheadAndTieRods",
    # Sub-solid 1: Birch Plywood Forward Thrust Bulkhead
    "ply_name": "FwdThrustBulkhead_Ply",
    "ply_density_g_cm3": 0.63,
    "ply_color_rgb": (0.78, 0.60, 0.38),
    "ply_target_mass_g": 146.4,
    "ply_z_min": 1322.00,
    "ply_z_max": 1334.00,
    "ply_od": 156.60,
    "ply_r_o": 78.30,
    # Sub-solid 2: 6061-T6 Aluminum Load-Spreader Plate
    "al_name": "FwdThrustPlate_Al",
    "al_density_g_cm3": 2.70,
    "al_color_rgb": (0.72, 0.76, 0.82),
    "al_target_mass_g": 139.3,
    "al_z_min": 1334.00,
    "al_z_max": 1337.00,
    "al_od": 148.00,
    "al_r_o": 74.00,
    # Shared hole pattern (mm)
    "tierod_bcd": 128.00,
    "tierod_r": 64.00,
    "tierod_hole_dia": 6.50,
    "tierod_azimuths_deg": (45.0, 135.0, 225.0, 315.0),
    "ubolt_x_offset": 18.00,
    "ubolt_hole_dia": 6.50,
    # Sub-solid 3: 4x M6 Tie-Rods + Washers/Nuts + Forged Ø6 mm U-Bolt (A2-70 Stainless Steel)
    "ss_name": "TieRods_4xM6_SS",
    "ss_density_g_cm3": 7.85,
    "ss_color_rgb": (0.42, 0.45, 0.50),
    "ss_ork_tierod_target_mass_g": 232.0,  # OpenRocket ISO M6 threaded-rod (A_s = 20.1 mm^2) hardware budget
    "rod_dia": 6.00,
    "rod_z_min": 1314.00,
    "rod_z_max": 1664.00,
    "clamp_z_fwd": 1322.00,
    "clamp_z_aft": 1656.00,
    "washer_od": 12.00,
    "washer_t": 1.60,
    "nut_af": 10.00,
    "nut_t": 5.00,
    # Forged U-bolt geometry (protrudes -20.00 mm: Z = 1302.00 -> 1322.00 mm; legs flush at Z = 1337.00 mm)
    "ubolt_wire_dia": 6.00,
    "ubolt_z_tip": 1302.00,
    "ubolt_z_aft_flush": 1337.00,
    "ubolt_bend_r": 10.00,
    "ubolt_collar_od": 11.00,
    "ubolt_collar_t": 2.00,
}

WORKSPACE_ROOT = "/Users/jagathsrujan/Documents/internal model rocketry comepetetion 2027 uvce"
FCSTD_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/parts/P11_FwdThrustBulkheadAndTieRods.FCStd")
STEP_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/step/P11_FwdThrustBulkheadAndTieRods.step")


def _make_hex_prism(cx: float, cy: float, z0: float, height: float, across_flats: float) -> Part.Shape:
    r_circ = across_flats / math.sqrt(3.0)
    pts = []
    for k in range(6):
        ang = math.radians(60.0 * k)
        pts.append(FreeCAD.Vector(cx + r_circ * math.cos(ang), cy + r_circ * math.sin(ang), z0))
    pts.append(pts[0])
    face = Part.Face(Part.makePolygon(pts))
    return face.extrude(FreeCAD.Vector(0.0, 0.0, height))


def _build_single_tierod(cx: float, cy: float, p: dict) -> Part.Shape:
    r_rod = p["rod_dia"] / 2.0
    z_r0 = p["rod_z_min"]
    z_r1 = p["rod_z_max"]
    z_cf = p["clamp_z_fwd"]
    z_ca = p["clamp_z_aft"]
    wt = p["washer_t"]
    nt = p["nut_t"]

    rod = Part.makeCylinder(r_rod, z_r1 - z_r0, FreeCAD.Vector(cx, cy, z_r0), FreeCAD.Vector(0.0, 0.0, 1.0))

    # Forward washer (Z = 1320.40 -> 1322.00) & M6 hex nut (Z = 1315.40 -> 1320.40)
    w_fwd = Part.makeCylinder(
        p["washer_od"] / 2.0, wt, FreeCAD.Vector(cx, cy, z_cf - wt), FreeCAD.Vector(0.0, 0.0, 1.0)
    )
    n_fwd = _make_hex_prism(cx, cy, z_cf - wt - nt, nt, p["nut_af"])

    # Aft washer (Z = 1656.00 -> 1657.60) & M6 hex nut (Z = 1657.60 -> 1662.60)
    w_aft = Part.makeCylinder(
        p["washer_od"] / 2.0, wt, FreeCAD.Vector(cx, cy, z_ca), FreeCAD.Vector(0.0, 0.0, 1.0)
    )
    n_aft = _make_hex_prism(cx, cy, z_ca + wt, nt, p["nut_af"])

    return rod.fuse([w_fwd, n_fwd, w_aft, n_aft]).removeSplitter()


def _build_forged_ubolt(p: dict) -> Part.Shape:
    rw = p["ubolt_wire_dia"] / 2.0
    x_off = p["ubolt_x_offset"]
    r_bend = p["ubolt_bend_r"]
    # Centerline Z of crossbar = 1302.00 + 3.00 = 1305.00 mm; bend transition Z = 1305.00 + 10.00 = 1315.00 mm
    z_bar_cl = p["ubolt_z_tip"] + rw
    z_bend_start = z_bar_cl + r_bend
    z_aft = p["ubolt_z_aft_flush"]

    # Two straight parallel legs (X = -18.00 and X = +18.00) from Z = 1315.00 to Z = 1337.00 mm
    leg_len = z_aft - z_bend_start
    leg_neg = Part.makeCylinder(rw, leg_len, FreeCAD.Vector(-x_off, 0.0, z_bend_start), FreeCAD.Vector(0.0, 0.0, 1.0))
    leg_pos = Part.makeCylinder(rw, leg_len, FreeCAD.Vector(x_off, 0.0, z_bend_start), FreeCAD.Vector(0.0, 0.0, 1.0))

    # Left 90 deg elbow: revolve disk at (-18, 0, 1315) around (-8, 0, 1315) along -Y axis by 90 deg -> (-8, 0, 1305)
    x_inner = x_off - r_bend  # 8.00 mm
    disk_neg = Part.Face(
        Part.Wire([Part.makeCircle(rw, FreeCAD.Vector(-x_off, 0.0, z_bend_start), FreeCAD.Vector(0.0, 0.0, 1.0))])
    )
    elbow_neg = disk_neg.revolve(
        FreeCAD.Vector(-x_inner, 0.0, z_bend_start), FreeCAD.Vector(0.0, -1.0, 0.0), 90.0
    )

    # Right 90 deg elbow: revolve disk at (+18, 0, 1315) around (+8, 0, 1315) along +Y axis by 90 deg -> (+8, 0, 1305)
    disk_pos = Part.Face(
        Part.Wire([Part.makeCircle(rw, FreeCAD.Vector(x_off, 0.0, z_bend_start), FreeCAD.Vector(0.0, 0.0, 1.0))])
    )
    elbow_pos = disk_pos.revolve(
        FreeCAD.Vector(x_inner, 0.0, z_bend_start), FreeCAD.Vector(0.0, 1.0, 0.0), 90.0
    )

    # Straight horizontal crossbar along X from (-8, 0, 1305) to (+8, 0, 1305)
    crossbar = Part.makeCylinder(
        rw, 2.0 * x_inner, FreeCAD.Vector(-x_inner, 0.0, z_bar_cl), FreeCAD.Vector(1.0, 0.0, 0.0)
    )

    # Forged shoulder collars seated on Z = 1322.00 mm forward face (Z = 1320.00 -> 1322.00 mm)
    z_col = p["clamp_z_fwd"] - p["ubolt_collar_t"]
    col_neg = Part.makeCylinder(
        p["ubolt_collar_od"] / 2.0,
        p["ubolt_collar_t"],
        FreeCAD.Vector(-x_off, 0.0, z_col),
        FreeCAD.Vector(0.0, 0.0, 1.0),
    )
    col_pos = Part.makeCylinder(
        p["ubolt_collar_od"] / 2.0,
        p["ubolt_collar_t"],
        FreeCAD.Vector(x_off, 0.0, z_col),
        FreeCAD.Vector(0.0, 0.0, 1.0),
    )

    return leg_neg.fuse([elbow_neg, crossbar, elbow_pos, leg_pos, col_neg, col_pos])


def _hole_cutters(p: dict, z0: float, z1: float) -> list:
    cutters = []
    h = (z1 - z0) + 4.0
    for az in p["tierod_azimuths_deg"]:
        rad = math.radians(az)
        cx = p["tierod_r"] * math.cos(rad)
        cy = p["tierod_r"] * math.sin(rad)
        cutters.append(
            Part.makeCylinder(
                p["tierod_hole_dia"] / 2.0, h, FreeCAD.Vector(cx, cy, z0 - 2.0), FreeCAD.Vector(0.0, 0.0, 1.0)
            )
        )
    for sx in (-p["ubolt_x_offset"], p["ubolt_x_offset"]):
        cutters.append(
            Part.makeCylinder(
                p["ubolt_hole_dia"] / 2.0, h, FreeCAD.Vector(sx, 0.0, z0 - 2.0), FreeCAD.Vector(0.0, 0.0, 1.0)
            )
        )
    return cutters


def _style_and_check(doc, name: str, shape: Part.Shape, density: float, color_rgb: tuple, target_mass_g=None):
    shape.tessellate(0.005)
    obj = doc.addObject("Part::Feature", name)
    obj.Label = name
    obj.Shape = shape
    if FreeCAD.GuiUp and obj.ViewObject is not None:
        obj.ViewObject.ShapeColor = color_rgb
        obj.ViewObject.Transparency = 0
        obj.ViewObject.Deviation = 0.05
        obj.ViewObject.AngularDeflection = 5.0
    doc.recompute()
    obj.Shape.tessellate(0.005)
    shp = obj.Shape

    assert shp.isValid(), f"{name}: OCCT Shape INVALID!"
    assert len(shp.Solids) >= 1, f"{name}: Not a closed solid!"
    bb = shp.BoundBox
    vol_cm3 = shp.Volume / 1000.0
    mass_g = vol_cm3 * density
    print(
        f"CADCHECK|{name}|valid={shp.isValid()}|solids={len(shp.Solids)}"
        f"|X=[{bb.XMin:.2f},{bb.XMax:.2f}]|Y=[{bb.YMin:.2f},{bb.YMax:.2f}]|Z=[{bb.ZMin:.2f},{bb.ZMax:.2f}]"
        f"|vol_cm3={vol_cm3:.2f}|mass_g={mass_g:.1f}"
    )
    if target_mass_g is not None:
        err_pct = abs(mass_g - target_mass_g) / target_mass_g * 100.0
        assert err_pct <= 5.0, f"{name} mass {mass_g:.1f} g outside ±5% of {target_mass_g} g ({err_pct:.2f}%)"
    return obj, vol_cm3, mass_g


def build_p11(doc=None):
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

    # 1. FwdThrustBulkhead_Ply (Z = 1322.00 -> 1334.00 mm, OD = 156.60 mm)
    ply_disc = Part.makeCylinder(
        p["ply_r_o"],
        p["ply_z_max"] - p["ply_z_min"],
        FreeCAD.Vector(0.0, 0.0, p["ply_z_min"]),
        FreeCAD.Vector(0.0, 0.0, 1.0),
    )
    ply_shape = ply_disc.cut(_hole_cutters(p, p["ply_z_min"], p["ply_z_max"]))
    obj_ply, _, mass_ply = _style_and_check(
        doc, p["ply_name"], ply_shape, p["ply_density_g_cm3"], p["ply_color_rgb"], p["ply_target_mass_g"]
    )

    # 2. FwdThrustPlate_Al (Z = 1334.00 -> 1337.00 mm, OD = 148.00 mm)
    al_disc = Part.makeCylinder(
        p["al_r_o"],
        p["al_z_max"] - p["al_z_min"],
        FreeCAD.Vector(0.0, 0.0, p["al_z_min"]),
        FreeCAD.Vector(0.0, 0.0, 1.0),
    )
    al_shape = al_disc.cut(_hole_cutters(p, p["al_z_min"], p["al_z_max"]))
    obj_al, _, mass_al = _style_and_check(
        doc, p["al_name"], al_shape, p["al_density_g_cm3"], p["al_color_rgb"], p["al_target_mass_g"]
    )

    # 3. TieRods_4xM6_SS (4x Ø6.00 mm smooth rods Z = 1314 -> 1664 + washers/nuts + forged Ø6 mm U-bolt Z = 1302 -> 1337)
    ss_solids = []
    tierods_only = []
    for az in p["tierod_azimuths_deg"]:
        rad = math.radians(az)
        cx = p["tierod_r"] * math.cos(rad)
        cy = p["tierod_r"] * math.sin(rad)
        tr = _build_single_tierod(cx, cy, p)
        ss_solids.append(tr)
        tierods_only.append(tr)
    ubolt = _build_forged_ubolt(p)
    ss_solids.append(ubolt)
    ss_compound = Part.makeCompound(ss_solids)

    obj_ss, _, mass_ss_smooth = _style_and_check(
        doc, p["ss_name"], ss_compound, p["ss_density_g_cm3"], p["ss_color_rgb"], target_mass_g=None
    )

    # Analytical ISO 261 M6 thread-groove & U-bolt mass reconciliation (Rule 4 detail delta breakdown):
    #   Target 232.0 g = 4x M6 threaded tie-rods across 334 mm clamped span (1322->1656, A_s=20.12 mm^2) + 8 nuts/washers.
    #   Smooth CAD solid adds: (a) +16 mm thread overhang (350 vs 334 mm), (b) unmodeled helical thread grooves
    #   (smooth Ø6.00 A_nom=28.274 mm^2 vs A_s=20.12 mm^2), and (c) the Ø6.00 mm forged recovery U-bolt.
    clamped_span_mm = p["clamp_z_aft"] - p["clamp_z_fwd"]  # 334.00 mm
    overhang_span_mm = (p["rod_z_max"] - p["rod_z_min"]) - clamped_span_mm  # 16.00 mm
    a_nom_mm2 = math.pi * ((p["rod_dia"] / 2.0) ** 2)  # 28.274 mm^2
    a_iso_m6_mm2 = 20.12  # ISO 261 M6x1.0 tensile stress area

    tierods_comp_vol_cm3 = Part.makeCompound(tierods_only).Volume / 1000.0
    unmodeled_thread_grooves_cm3 = 4.0 * (a_nom_mm2 - a_iso_m6_mm2) * (p["rod_z_max"] - p["rod_z_min"]) / 1000.0
    overhang_16mm_iso_cm3 = 4.0 * a_iso_m6_mm2 * overhang_span_mm / 1000.0

    tierods_clamped_iso_m6_mass_g = (
        tierods_comp_vol_cm3 - unmodeled_thread_grooves_cm3 - overhang_16mm_iso_cm3
    ) * p["ss_density_g_cm3"]
    ubolt_mass_g = (ubolt.Volume / 1000.0) * p["ss_density_g_cm3"]
    tierod_iso_err_pct = (
        abs(tierods_clamped_iso_m6_mass_g - p["ss_ork_tierod_target_mass_g"])
        / p["ss_ork_tierod_target_mass_g"]
        * 100.0
    )
    assert tierod_iso_err_pct <= 5.0, (
        f"ISO M6 clamped tie-rod mass {tierods_clamped_iso_m6_mass_g:.1f} g outside ±5% of {p['ss_ork_tierod_target_mass_g']} g"
    )

    # 4. Internal zero-clash & Global Rule 8 motor-bore check (Z = 1337 -> 1650 mm, R = 47.00 mm)
    assert obj_ply.Shape.common(obj_al.Shape).Volume <= 1e-4, "Ply/Al overlap!"
    assert obj_ply.Shape.common(obj_ss.Shape).Volume <= 1e-4, "Ply/SS overlap!"
    assert obj_al.Shape.common(obj_ss.Shape).Volume <= 1e-4, "Al/SS overlap!"

    motor_bore = Part.makeCylinder(
        47.00 - 1e-3, 313.00, FreeCAD.Vector(0.0, 0.0, 1337.00 + 1e-3), FreeCAD.Vector(0.0, 0.0, 1.0)
    )
    all_comp = Part.makeCompound([obj_ply.Shape, obj_al.Shape, obj_ss.Shape])
    bore_intrusion_mm3 = all_comp.common(motor_bore).Volume
    assert bore_intrusion_mm3 <= 1e-4, f"Motor bore intrusion detected: {bore_intrusion_mm3:.4f} mm^3"

    abb = all_comp.BoundBox
    assert abs(abb.ZMin - 1302.00) <= 0.05, f"U-bolt ZMin mismatch: {abb.ZMin}"
    assert abs(abb.ZMax - 1664.00) <= 0.05, f"Tie-rod ZMax mismatch: {abb.ZMax}"
    assert abs(abb.XMax - 78.30) <= 0.05 and abs(abb.YMax - 78.30) <= 0.05, "Bulkhead radial envelope mismatch!"

    print(
        f"CADCHECK|{p['part_id']}|valid=True|solids={len(all_comp.Solids)}"
        f"|X=[{abb.XMin:.2f},{abb.XMax:.2f}]|Y=[{abb.YMin:.2f},{abb.YMax:.2f}]|Z=[{abb.ZMin:.2f},{abb.ZMax:.2f}]"
        f"|ply_g={mass_ply:.1f}|al_g={mass_al:.1f}|tierods_clamped_iso_m6_g={tierods_clamped_iso_m6_mass_g:.1f}"
        f"|ubolt_g={ubolt_mass_g:.1f}|ss_smooth_cad_g={mass_ss_smooth:.1f}|bore_intrusion_mm3={bore_intrusion_mm3:.4f}"
    )

    os.makedirs(os.path.dirname(FCSTD_PATH), exist_ok=True)
    os.makedirs(os.path.dirname(STEP_PATH), exist_ok=True)
    doc.saveAs(FCSTD_PATH)
    export_objs = [obj_ply, obj_al, obj_ss]
    try:
        import ImportGui
        ImportGui.export(export_objs, STEP_PATH)
    except Exception:
        import Import
        Import.export(export_objs, STEP_PATH)

    print(
        f"SAVED|fcstd={FCSTD_PATH}|step={STEP_PATH}"
        f"|tierod_iso_err_pct={tierod_iso_err_pct:.2f}%"
    )
    return export_objs


if __name__ == "__main__":
    build_p11()

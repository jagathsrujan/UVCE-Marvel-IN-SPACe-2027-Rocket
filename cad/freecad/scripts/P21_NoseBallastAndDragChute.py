"""
UVCE Marvel — IN-SPACe Model Rocketry 2027 (Rev 2.2)
Stage E | Part 21: P21_NoseBallastAndDragChute

Coordinate System (Global Rule 1):
  Origin (0, 0, 0) = Nose Cone external tip (Z = 0.00 mm)
  +Z = Aft axis:
    Z = 30.00 -> Z_end mm : Conformal Lead+Epoxy Tip Ballast (380.0 g @ 7.26 g/cm^3, 0.20 mm normal gap inside P04)
    Z = Z_end -> Z_end+18 : Embedded M5 Stainless Steel Anchor Stud + Retention Washer + Eye-Nut
    Z = 105.00 -> 185.00  : 800 mm Ripstop Nose Drag Chute Reference Envelope (OD 76.00 mm, 45.2 g fixed)
    Z = Z_end+18 -> 258.0 : 0 deg Kevlar Tether Reference Path (clears P04 shoulder, P22 0 deg guide tube, P23 servo)

Phase II Onshape ShapeForge Mate Connectors (Global Rule 12):
  MC_BALLAST_FWD : origin=(0.00, 0.00, 30.00),  normal=(0.0, 0.0, 1.0) [+Z]
  MC_CHUTE_FWD   : origin=(0.00, 0.00, 105.00), normal=(0.0, 0.0, 1.0) [+Z]
  MC_CHUTE_AFT   : origin=(0.00, 0.00, 185.00), normal=(0.0, 0.0, 1.0) [+Z]
  MC_TETHER_ANCH : origin=(74.00, 0.00, 258.00), normal=(1.0, 0.0, 0.0) [+X / 0 deg]
"""

import math
import os
import FreeCAD
import Part

PARAMS = {
    "part_id": "P21_NoseBallastAndDragChute",
    # Reference P04 inner tangent ogive parameters (exact match to P04_NoseCone_Fiberglass.py)
    "r_base": 82.50,
    "z_base": 250.00,
    "p04_wall": 2.00,
    # 1. Conformal Nose Tip Ballast (Lead shot + epoxy, 7.26 g/cm^3, exact 380.0 g)
    "ballast_density_g_cm3": 7.26,
    "ballast_target_mass_g": 380.0,
    "ballast_z_start": 30.00,
    "ballast_normal_gap_mm": 0.20,
    "ballast_color_rgb": (0.28, 0.30, 0.34),
    # 2. Embedded M5 Stainless Anchor Stud (protruding aft from Z_end)
    "stud_density_g_cm3": 7.85,
    "stud_dia": 5.00,
    "stud_protrusion_len": 18.00,
    "stud_washer_od": 12.00,
    "stud_washer_thk": 2.00,
    "stud_nut_od": 9.00,
    "stud_nut_len": 5.00,
    "stud_color_rgb": (0.42, 0.45, 0.50),
    # 3. 800 mm Nose Drag Chute Pack Reference Envelope (fixed 45.2 g)
    "chute_od": 76.00,
    "chute_z_min": 105.00,
    "chute_z_max": 185.00,
    "chute_chamfer_mm": 2.00,
    "chute_fixed_mass_g": 45.2,
    "chute_color_rgb": (0.92, 0.42, 0.12),
    "chute_transparency": 45,
    # 4. 0 deg Kevlar Tether Reference Path (routes cleanly through X=36 mm between servo & 0 deg guide tube)
    "tether_dia": 2.40,
    "tether_run_x": 36.00,
    "tether_bend_z": 248.00,
    "tether_anchor_x": 74.00,
    "tether_anchor_z": 258.00,
    "tether_color_rgb": (0.95, 0.82, 0.15),
    "tether_transparency": 25,
}

WORKSPACE_ROOT = "/Users/jagathsrujan/Documents/internal model rocketry comepetetion 2027 uvce"
FCSTD_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/parts/P21_NoseBallastAndDragChute.FCStd")
STEP_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/step/P21_NoseBallastAndDragChute.step")
P04_FCSTD_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/parts/P04_NoseCone_Fiberglass.FCStd")


def _ogive_params(p: dict):
    r_base = p["r_base"]
    zc = p["z_base"]
    rho = (r_base**2 + zc**2) / (2.0 * r_base)
    rc = r_base - rho
    rho_in = rho - p["p04_wall"]
    rho_ballast = rho_in - p["ballast_normal_gap_mm"]
    return zc, rc, rho_in, rho_ballast


def _r_on_arc(z: float, zc: float, rc: float, rho_arc: float) -> float:
    return math.sqrt(rho_arc**2 - (zc - z) ** 2) + rc


def _ballast_volume_mm3(z0: float, z1: float, zc: float, rc: float, rho_b: float, n: int = 400) -> float:
    """Composite Simpson integration of pi * r(z)^2 dz from z0 to z1."""
    if n % 2 == 1:
        n += 1
    h = (z1 - z0) / n
    s = _r_on_arc(z0, zc, rc, rho_b) ** 2 + _r_on_arc(z1, zc, rc, rho_b) ** 2
    for i in range(1, n):
        z = z0 + i * h
        r = _r_on_arc(z, zc, rc, rho_b)
        s += (4.0 if i % 2 == 1 else 2.0) * (r * r)
    return math.pi * (h / 3.0) * s


def solve_ballast_z_end(p: dict) -> float:
    """Solve Z_end analytically via bisection so Volume_cm3 * density = target_mass_g."""
    zc, rc, _, rho_b = _ogive_params(p)
    z0 = p["ballast_z_start"]
    target_vol_mm3 = (p["ballast_target_mass_g"] / p["ballast_density_g_cm3"]) * 1000.0
    lo, hi = z0 + 5.0, 100.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if _ballast_volume_mm3(z0, mid, zc, rc, rho_b) < target_vol_mm3:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def _build_ballast_solid(p: dict, z_end: float) -> Part.Shape:
    V = lambda r, z: FreeCAD.Vector(r, 0.0, z)
    zc, rc, _, rho_b = _ogive_params(p)
    z0 = p["ballast_z_start"]
    r0 = _r_on_arc(z0, zc, rc, rho_b)
    z_mid = 0.5 * (z0 + z_end)
    r_mid = _r_on_arc(z_mid, zc, rc, rho_b)
    r1 = _r_on_arc(z_end, zc, rc, rho_b)

    e_fwd = Part.LineSegment(V(0.0, z0), V(r0, z0)).toShape()
    e_arc = Part.Arc(V(r0, z0), V(r_mid, z_mid), V(r1, z_end)).toShape()
    e_aft = Part.LineSegment(V(r1, z_end), V(0.0, z_end)).toShape()
    e_axis = Part.LineSegment(V(0.0, z_end), V(0.0, z0)).toShape()
    face = Part.Face(Part.Wire([e_fwd, e_arc, e_aft, e_axis]))
    return face.revolve(FreeCAD.Vector(0.0, 0.0, 0.0), FreeCAD.Vector(0.0, 0.0, 1.0), 360.0)


def _build_anchor_stud(p: dict, z_end: float) -> Part.Shape:
    washer = Part.makeCylinder(
        p["stud_washer_od"] / 2.0,
        p["stud_washer_thk"],
        FreeCAD.Vector(0.0, 0.0, z_end),
        FreeCAD.Vector(0.0, 0.0, 1.0),
    )
    shaft = Part.makeCylinder(
        p["stud_dia"] / 2.0,
        p["stud_protrusion_len"],
        FreeCAD.Vector(0.0, 0.0, z_end),
        FreeCAD.Vector(0.0, 0.0, 1.0),
    )
    nut_z = z_end + p["stud_protrusion_len"] - p["stud_nut_len"]
    nut = Part.makeCylinder(
        p["stud_nut_od"] / 2.0,
        p["stud_nut_len"],
        FreeCAD.Vector(0.0, 0.0, nut_z),
        FreeCAD.Vector(0.0, 0.0, 1.0),
    )
    return washer.fuse([shaft, nut]).removeSplitter()


def _build_chute_pack(p: dict) -> Part.Shape:
    V = lambda r, z: FreeCAD.Vector(r, 0.0, z)
    r = p["chute_od"] / 2.0
    z0 = p["chute_z_min"]
    z1 = p["chute_z_max"]
    c = p["chute_chamfer_mm"]

    pts = [
        V(0.0, z0),
        V(r - c, z0),
        V(r, z0 + c),
        V(r, z1 - c),
        V(r - c, z1),
        V(0.0, z1),
        V(0.0, z0),
    ]
    wire = Part.makePolygon(pts)
    face = Part.Face(wire)
    return face.revolve(FreeCAD.Vector(0.0, 0.0, 0.0), FreeCAD.Vector(0.0, 0.0, 1.0), 360.0)


def _make_segment_cyl(p1: FreeCAD.Vector, p2: FreeCAD.Vector, radius: float) -> Part.Shape:
    vec = p2.sub(p1)
    length = vec.Length
    return Part.makeCylinder(radius, length, p1, vec)


def _build_tether_path(p: dict, z_stud_aft: float) -> Part.Shape:
    r = p["tether_dia"] / 2.0
    # Bridle from ballast anchor stud aft face to forward chute face
    b1 = FreeCAD.Vector(0.0, 0.0, z_stud_aft)
    b2 = FreeCAD.Vector(0.0, 0.0, p["chute_z_min"])
    s_bridle = _make_segment_cyl(b1, b2, r)

    # Aft tether from chute aft face -> straight along X = 36 mm (clears P23 servo & P22 0 deg guide tube)
    # -> angled gently to 0 deg anchor on Upper PVC (Z = 258 mm, X = 74 mm inside P04 ID 76.2 mm)
    tx = p["tether_run_x"]
    t1 = FreeCAD.Vector(tx, 0.0, p["chute_z_max"])
    t2 = FreeCAD.Vector(tx, 0.0, p["tether_bend_z"])
    t3 = FreeCAD.Vector(p["tether_anchor_x"], 0.0, p["tether_anchor_z"])

    s_run = _make_segment_cyl(t1, t2, r)
    s_knee = Part.makeSphere(r, t2)
    s_anchor = _make_segment_cyl(t2, t3, r)
    s_tip = Part.makeSphere(r, t3)

    aft_tether = s_run.fuse([s_knee, s_anchor, s_tip])
    return Part.Compound([s_bridle, aft_tether])


def build_p21(doc=None):
    p = PARAMS
    if doc is None:
        doc = FreeCAD.ActiveDocument
        if doc is None or doc.Name != p["part_id"]:
            doc = FreeCAD.newDocument(p["part_id"])

    for existing in list(doc.Objects):
        doc.removeObject(existing.Name)

    zc, rc, rho_in, rho_b = _ogive_params(p)
    z_end = solve_ballast_z_end(p)
    z_stud_aft = z_end + p["stud_protrusion_len"]

    ballast_shape = _build_ballast_solid(p, z_end)
    stud_shape = _build_anchor_stud(p, z_end)
    chute_shape = _build_chute_pack(p)
    tether_shape = _build_tether_path(p, z_stud_aft)

    obj_ballast = doc.addObject("Part::Feature", "NoseBallast_380g")
    obj_ballast.Label = "NoseBallast_380g"
    obj_ballast.Shape = ballast_shape

    obj_stud = doc.addObject("Part::Feature", "BallastAnchorStud_M5_SS")
    obj_stud.Label = "BallastAnchorStud_M5_SS"
    obj_stud.Shape = stud_shape

    obj_chute = doc.addObject("Part::Feature", "NoseDragChute_800mm_Pack")
    obj_chute.Label = "NoseDragChute_800mm_Pack"
    obj_chute.Shape = chute_shape

    obj_tether = doc.addObject("Part::Feature", "KevlarTether_0deg_Ref")
    obj_tether.Label = "KevlarTether_0deg_Ref"
    obj_tether.Shape = tether_shape

    doc.recompute()

    if FreeCAD.GuiUp:
        obj_ballast.ViewObject.ShapeColor = p["ballast_color_rgb"]
        obj_stud.ViewObject.ShapeColor = p["stud_color_rgb"]
        obj_chute.ViewObject.ShapeColor = p["chute_color_rgb"]
        obj_chute.ViewObject.Transparency = p["chute_transparency"]
        obj_tether.ViewObject.ShapeColor = p["tether_color_rgb"]
        obj_tether.ViewObject.Transparency = p["tether_transparency"]

    # Mandatory CADCHECK assertions (Global Rule 4)
    specs = [
        ("NoseBallast_380g", ballast_shape, p["ballast_density_g_cm3"]),
        ("BallastAnchorStud_M5_SS", stud_shape, p["stud_density_g_cm3"]),
        ("NoseDragChute_800mm_Pack", chute_shape, None),
        ("KevlarTether_0deg_Ref", tether_shape, None),
    ]
    for name, shp, rho in specs:
        assert shp.isValid(), f"{name}: OCCT Shape INVALID!"
        assert len(shp.Solids) >= 1, f"{name}: Not a closed solid!"
        bb = shp.BoundBox
        vol_cm3 = shp.Volume / 1000.0
        mass_g = vol_cm3 * rho if rho is not None else (p["chute_fixed_mass_g"] if "Chute" in name else 2.5)
        print(
            f"CADCHECK|{name}|valid={shp.isValid()}|solids={len(shp.Solids)}"
            f"|X=[{bb.XMin:.2f},{bb.XMax:.2f}]|Y=[{bb.YMin:.2f},{bb.YMax:.2f}]|Z=[{bb.ZMin:.2f},{bb.ZMax:.2f}]"
            f"|vol_cm3={vol_cm3:.2f}|mass_g={mass_g:.1f}"
        )

    # Exact mass & geometry verification
    b_mass = (ballast_shape.Volume / 1000.0) * p["ballast_density_g_cm3"]
    b_cg_z = ballast_shape.CenterOfMass.z
    assert abs(b_mass - p["ballast_target_mass_g"]) <= 2.0, f"Ballast mass {b_mass:.2f} g outside 380 ± 2 g"
    r_in_105 = _r_on_arc(p["chute_z_min"], zc, rc, rho_in)
    chute_rad_gap = r_in_105 - (p["chute_od"] / 2.0)
    assert chute_rad_gap > 15.0, f"Chute radial gap at Z=105 too small: {chute_rad_gap:.2f} mm"
    print(
        f"BALLAST_SOLVE|Z_start={p['ballast_z_start']:.2f}|Z_end={z_end:.2f}"
        f"|CG_Z={b_cg_z:.2f}|mass_g={b_mass:.2f}|stud_aft_Z={z_stud_aft:.2f}"
        f"|chute_r_in_105={r_in_105:.2f}|chute_rad_gap={chute_rad_gap:.2f}"
    )

    # Clash check against P04_NoseCone_Fiberglass (must be 0.00 mm^3)
    if os.path.exists(P04_FCSTD_PATH):
        p04_doc = FreeCAD.openDocument(P04_FCSTD_PATH)
        p04_shape = p04_doc.Objects[0].Shape
        for name, shp, _ in specs:
            clash_vol = shp.common(p04_shape).Volume
            print(f"CLASH_VS_P04|{name}|vol_mm3={clash_vol:.4f}")
            assert clash_vol <= 0.01, f"CLASH DETECTED between {name} and P04: {clash_vol:.4f} mm^3!"
        FreeCAD.closeDocument(p04_doc.Name)
        FreeCAD.setActiveDocument(doc.Name)

    os.makedirs(os.path.dirname(FCSTD_PATH), exist_ok=True)
    os.makedirs(os.path.dirname(STEP_PATH), exist_ok=True)
    doc.saveAs(FCSTD_PATH)
    import Import
    Import.export([obj_ballast, obj_stud, obj_chute, obj_tether], STEP_PATH)
    print(f"SAVED|fcstd={FCSTD_PATH}|step={STEP_PATH}")
    return [obj_ballast, obj_stud, obj_chute, obj_tether]


if __name__ == "__main__":
    build_p21()

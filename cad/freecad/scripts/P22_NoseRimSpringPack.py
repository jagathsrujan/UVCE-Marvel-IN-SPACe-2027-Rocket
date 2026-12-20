"""
UVCE Marvel — IN-SPACe Model Rocketry 2027 (Rev 2.2)
Stage E | Part 22: P22_NoseRimSpringPack

Built via freecad:execute_code_headless (Global Rules 3 & 10: helical compression springs).

Coordinate System (Global Rule 1):
  Origin (0, 0, 0) = Nose Cone external tip (Z = 0.00 mm)
  +Z = Aft axis:
    Z = 209.00 -> 215.00 mm : 6061-T6 Al Spider Carrier Bulkhead (OD 157.80 mm @ Z=215, conformal 0.13 mm gap)
    Z = 215.00 -> 248.00 mm : 3x 6061-T6 Al Spring Guide Tubes @ r=62.00 mm (0, 120, 240 deg; OD 20.0 / ID 18.6)
    Z = 213.00 -> 248.00 mm : 3x ASTM A228 Music-Wire Helical Springs (d=1.50, OD=18.0, Na=14; 0 deg L_comp=35.0,
                              120/240 deg preloaded 3.0 mm deeper via Delrin shims for 18 deg pitch kick toward 0 deg)
    Z = 240.00 -> 250.00 mm : 3x Captive L-Shaped Delrin Rim Push-Feet (stem inside tube + 5.5 mm wide radial toe
                              reaching R=80.20 mm through P04 notches, bearing flat on P02 PVC rim @ Z=250.00 mm)

Phase II Onshape ShapeForge Mate Connectors (Global Rule 12):
  MC_CARRIER_FWD : origin=(0.00, 0.00, 209.00), normal=(0.0, 0.0, 1.0) [+Z]
  MC_SERVO_MOUNT : origin=(0.00, 0.00, 215.00), normal=(0.0, 0.0, 1.0) [+Z]
  MC_RIM_SEAT    : origin=(0.00, 0.00, 250.00), normal=(0.0, 0.0, 1.0) [+Z]
"""

import math
import os
import FreeCAD
import Part

PARAMS = {
    "part_id": "P22_NoseRimSpringPack",
    # Reference P04 inner ogive parameters
    "r_base": 82.50,
    "z_base": 250.00,
    "p04_wall": 2.00,
    # 1. Al Spider Carrier Bulkhead (Z = 209.00 -> 215.00 mm)
    "carrier_z_min": 209.00,
    "carrier_z_max": 215.00,
    "carrier_od_215": 157.80,       # matches r_in(215)=79.032 with 0.132 mm epoxy gap
    "carrier_epoxy_gap": 0.132,
    "carrier_ring_id": 100.00,      # R_in = 50.0 mm (clears tether X=36 mm & backs guide tubes R=52..72)
    "carrier_bridge_w_x": 32.00,    # X = -16 -> +16 mm bridge across Y axis for DS3218MG servo
    "carrier_spring_pocket_depth": 2.00,  # recessed to Z=213.00 so 0 deg spring L_comp=35.00 mm exact
    "carrier_spring_pocket_dia": 18.60,
    # DS3218MG servo mount holes on Y-bridge (49.0 x 10.0 mm pitch, shifted so spline is at (0,0))
    "servo_hole_dia": 3.30,
    "servo_hole_xs": (-5.00, 5.00),
    "servo_hole_ys": (-34.50, 14.50),
    # 2. 3x Al Spring Guide Tubes (0, 120, 240 deg @ r = 62.00 mm)
    "spring_azimuths_deg": (0.0, 120.0, 240.0),
    "spring_bcd_r": 62.00,
    "guide_od": 20.00,
    "guide_id": 18.60,
    "guide_z_min": 215.00,
    "guide_z_max": 248.00,
    # 3. 3x ASTM A228 Music-Wire Helical Springs (d=1.50, OD=18.0, Na=14, L_comp=35.0, L_free=85.0)
    "spring_wire_d": 1.50,
    "spring_od": 18.00,
    "spring_na": 14,
    "spring_l_comp_0deg": 35.00,
    "spring_l_free": 85.00,
    "pitch_kick_shim_thk": 3.00,    # 3.0 mm Delrin preload shims at 120 & 240 deg -> 18 deg pitch kick
    "pitch_kick_azimuths_deg": (120.0, 240.0),
    # 4. 3x Captive L-Shaped Delrin Rim Push-Feet (Z = 240.0 -> 250.00 mm)
    "foot_z_seat": 250.00,
    "foot_base_z_min": 248.05,      # clears P04 inner step at Z=248.00 by 0.05 mm
    "foot_stem_od": 17.50,          # slides smoothly inside 18.60 mm guide tube
    "foot_spigot_od": 14.00,        # pilots inside spring ID (15.00 mm)
    "foot_spigot_z_min": 240.00,
    "foot_toe_width": 5.50,         # fits cleanly inside P04 6.00 mm notch (+0.25 mm/side)
    "foot_toe_r_max": 79.95,        # bears 1.45 mm onto P02 PVC rim (78.5-82.5), clears P04 80.00 mm notch
    # Material densities & colors (Section 3.4)
    "al_density_g_cm3": 2.70,
    "mw_density_g_cm3": 7.85,
    "delrin_density_g_cm3": 1.42,
    "al_color_rgb": (0.72, 0.76, 0.82),
    "mw_color_rgb": (0.42, 0.45, 0.50),
    "delrin_color_rgb": (0.15, 0.68, 0.55),
}

WORKSPACE_ROOT = "/Users/jagathsrujan/Documents/internal model rocketry comepetetion 2027 uvce"
FCSTD_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/parts/P22_NoseRimSpringPack.FCStd")
STEP_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/step/P22_NoseRimSpringPack.step")
P02_FCSTD_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/parts/P02_UpperBodyTube_PVC.FCStd")
P04_FCSTD_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/parts/P04_NoseCone_Fiberglass.FCStd")
P21_FCSTD_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/parts/P21_NoseBallastAndDragChute.FCStd")


def _r_in_ogive(z: float, p: dict) -> float:
    r_base = p["r_base"]
    zc = p["z_base"]
    rho = (r_base**2 + zc**2) / (2.0 * r_base)
    rc = r_base - rho
    rho_in = rho - p["p04_wall"]
    return math.sqrt(rho_in**2 - (zc - z) ** 2) + rc


def _build_carrier_ring(p: dict) -> Part.Shape:
    V = lambda r, z: FreeCAD.Vector(r, 0.0, z)
    z0 = p["carrier_z_min"]
    z1 = p["carrier_z_max"]
    z_mid = 0.5 * (z0 + z1)
    gap = p["carrier_epoxy_gap"]

    # Conformal outer profile matching P04 inner ogive minus 0.132 mm epoxy gap (OD 157.80 @ Z=215)
    r0 = _r_in_ogive(z0, p) - gap
    rm = _r_in_ogive(z_mid, p) - gap
    r1 = _r_in_ogive(z1, p) - gap

    e_fwd = Part.LineSegment(V(0.0, z0), V(r0, z0)).toShape()
    e_arc = Part.Arc(V(r0, z0), V(rm, z_mid), V(r1, z1)).toShape()
    e_aft = Part.LineSegment(V(r1, z1), V(0.0, z1)).toShape()
    e_axis = Part.LineSegment(V(0.0, z1), V(0.0, z0)).toShape()
    disc = Part.Face(Part.Wire([e_fwd, e_arc, e_aft, e_axis])).revolve(
        FreeCAD.Vector(0, 0, 0), FreeCAD.Vector(0, 0, 1), 360.0
    )

    # Large D-shaped pass-through cutouts (R < 50 mm, leaving central Y-bridge X = -16..+16 mm)
    r_inner = p["carrier_ring_id"] / 2.0
    h = z1 - z0 + 2.0
    inner_cyl = Part.makeCylinder(r_inner, h, FreeCAD.Vector(0, 0, z0 - 1.0))
    bridge_keep = Part.makeBox(
        p["carrier_bridge_w_x"],
        2.0 * r_inner + 10.0,
        h,
        FreeCAD.Vector(-p["carrier_bridge_w_x"] / 2.0, -(r_inner + 5.0), z0 - 1.0),
    )
    d_cutouts = inner_cyl.cut(bridge_keep)
    carrier = disc.cut(d_cutouts)

    cutters = []
    # 3x recessed spring pockets (Z = 213.0 -> 215.0 mm) on aft face
    p_z0 = z1 - p["carrier_spring_pocket_depth"]
    for az in p["spring_azimuths_deg"]:
        rad = math.radians(az)
        cx = p["spring_bcd_r"] * math.cos(rad)
        cy = p["spring_bcd_r"] * math.sin(rad)
        cutters.append(
            Part.makeCylinder(
                p["carrier_spring_pocket_dia"] / 2.0,
                p["carrier_spring_pocket_depth"] + 1.0,
                FreeCAD.Vector(cx, cy, p_z0),
            )
        )

    # 4x M3 servo mounting holes on Y-bridge
    for hx in p["servo_hole_xs"]:
        for hy in p["servo_hole_ys"]:
            cutters.append(
                Part.makeCylinder(
                    p["servo_hole_dia"] / 2.0,
                    h,
                    FreeCAD.Vector(hx, hy, z0 - 1.0),
                )
            )

    # 3x spider lightening holes (60, 180, 300 deg @ r = 63.0 mm) between spring bosses
    for az in (60.0, 180.0, 300.0):
        rad = math.radians(az)
        cutters.append(
            Part.makeCylinder(
                10.5,
                h,
                FreeCAD.Vector(63.0 * math.cos(rad), 63.0 * math.sin(rad), z0 - 1.0),
            )
        )

    return carrier.cut(cutters).removeSplitter()


def _build_guide_tubes(p: dict) -> Part.Shape:
    tubes = []
    z0 = p["guide_z_min"]
    length = p["guide_z_max"] - z0
    ro = p["guide_od"] / 2.0
    ri = p["guide_id"] / 2.0
    for az in p["spring_azimuths_deg"]:
        rad = math.radians(az)
        cx = p["spring_bcd_r"] * math.cos(rad)
        cy = p["spring_bcd_r"] * math.sin(rad)
        outer = Part.makeCylinder(ro, length, FreeCAD.Vector(cx, cy, z0))
        inner = Part.makeCylinder(ri, length + 2.0, FreeCAD.Vector(cx, cy, z0 - 1.0))
        tubes.append(outer.cut(inner))
    return Part.Compound(tubes)


def _make_helical_spring(cx: float, cy: float, z_top: float, z_bot: float, od: float, wire_d: float, na: int) -> Part.Shape:
    """True OCCT helical sweep (run strictly in execute_code_headless)."""
    r_wire = wire_d / 2.0
    r_mean = (od - wire_d) / 2.0
    h_wire = (z_bot - z_top) - wire_d
    pitch = h_wire / float(na)

    helix = Part.makeHelix(pitch, h_wire, r_mean)
    helix.translate(FreeCAD.Vector(cx, cy, z_top + r_wire))

    # Build circular wire cross-section normal to helix start tangent
    e0 = helix.Edges[0]
    p_start = e0.valueAt(e0.FirstParameter)
    t_start = e0.tangentAt(e0.FirstParameter)
    wire_circle = Part.Wire([Part.makeCircle(r_wire, p_start, t_start)])
    spring_solid = helix.makePipeShell([wire_circle], True, True)
    return spring_solid


def _build_springs_and_shims(p: dict):
    springs = []
    shims = []
    z_pocket = p["carrier_z_max"] - p["carrier_spring_pocket_depth"]  # 213.00 mm
    z_bot = p["guide_z_max"]  # 248.00 mm -> 0 deg L_comp = 35.00 mm exact

    for az in p["spring_azimuths_deg"]:
        rad = math.radians(az)
        cx = p["spring_bcd_r"] * math.cos(rad)
        cy = p["spring_bcd_r"] * math.sin(rad)

        if az in p["pitch_kick_azimuths_deg"]:
            shim_h = p["pitch_kick_shim_thk"]
            shims.append(
                Part.makeCylinder(
                    (p["spring_od"] + 0.2) / 2.0,
                    shim_h,
                    FreeCAD.Vector(cx, cy, z_pocket),
                )
            )
            z_s_top = z_pocket + shim_h  # 216.00 mm -> L_comp = 32.00 mm (3 mm extra preload)
        else:
            z_s_top = z_pocket  # 213.00 mm -> L_comp = 35.00 mm exact

        springs.append(
            _make_helical_spring(
                cx, cy, z_s_top, z_bot, p["spring_od"], p["spring_wire_d"], p["spring_na"]
            )
        )

    return Part.Compound(springs), Part.Compound(shims)


def _build_rim_push_feet(p: dict) -> Part.Shape:
    feet = []
    r_bcd = p["spring_bcd_r"]
    z_seat = p["foot_z_seat"]          # 250.00 mm (flush on Upper PVC rim)
    z_base = p["foot_base_z_min"]      # 248.05 mm (clears P04 inner step @ 248.00)
    z_spig = p["foot_spigot_z_min"]    # 240.00 mm (pilots inside spring ID)
    w_toe = p["foot_toe_width"]        # 5.50 mm (clears P04 6.00 mm notch)
    r_toe_max = p["foot_toe_r_max"]    # 80.20 mm (bears on 78.5-82.5 PVC rim, clears P04 80.50 inner wall)

    for az in p["spring_azimuths_deg"]:
        # Construct at 0 deg (+X), then rotate by az
        stem_cap = Part.makeCylinder(
            p["foot_stem_od"] / 2.0,
            z_seat - z_base,
            FreeCAD.Vector(r_bcd, 0.0, z_base),
        )
        spigot = Part.makeCylinder(
            p["foot_spigot_od"] / 2.0,
            z_base - z_spig + 0.5,
            FreeCAD.Vector(r_bcd, 0.0, z_spig),
        )
        # Radial L-toe reaching from r_bcd to r_toe_max through P04 notch
        toe = Part.makeBox(
            r_toe_max - r_bcd,
            w_toe,
            z_seat - z_base,
            FreeCAD.Vector(r_bcd, -w_toe / 2.0, z_base),
        )
        foot = stem_cap.fuse([spigot, toe]).removeSplitter()
        if abs(az) > 1e-9:
            foot.rotate(FreeCAD.Vector(0, 0, 0), FreeCAD.Vector(0, 0, 1), az)
        feet.append(foot)

    return Part.Compound(feet)


def build_p22(doc=None):
    p = PARAMS
    if doc is None:
        doc = FreeCAD.newDocument(p["part_id"])

    for existing in list(doc.Objects):
        doc.removeObject(existing.Name)

    carrier_shape = _build_carrier_ring(p)
    guides_shape = _build_guide_tubes(p)
    springs_shape, shims_shape = _build_springs_and_shims(p)
    feet_shape = _build_rim_push_feet(p)

    o_carrier = doc.addObject("Part::Feature", "NoseBaseCarrierRing_Al")
    o_carrier.Label = "NoseBaseCarrierRing_Al"
    o_carrier.Shape = carrier_shape

    o_guides = doc.addObject("Part::Feature", "SpringGuideTubes_3x_Al")
    o_guides.Label = "SpringGuideTubes_3x_Al"
    o_guides.Shape = guides_shape

    o_springs = doc.addObject("Part::Feature", "NoseEjectionSprings_3x_MW")
    o_springs.Label = "NoseEjectionSprings_3x_MW"
    o_springs.Shape = springs_shape

    o_shims = doc.addObject("Part::Feature", "PitchKickShims_2x_Delrin")
    o_shims.Label = "PitchKickShims_2x_Delrin"
    o_shims.Shape = shims_shape

    o_feet = doc.addObject("Part::Feature", "RimPushFeet_3x_Delrin")
    o_feet.Label = "RimPushFeet_3x_Delrin"
    o_feet.Shape = feet_shape

    doc.recompute()

    specs = [
        ("NoseBaseCarrierRing_Al", carrier_shape, p["al_density_g_cm3"]),
        ("SpringGuideTubes_3x_Al", guides_shape, p["al_density_g_cm3"]),
        ("NoseEjectionSprings_3x_MW", springs_shape, p["mw_density_g_cm3"]),
        ("PitchKickShims_2x_Delrin", shims_shape, p["delrin_density_g_cm3"]),
        ("RimPushFeet_3x_Delrin", feet_shape, p["delrin_density_g_cm3"]),
    ]
    total_mass = 0.0
    for name, shp, rho in specs:
        assert shp.isValid(), f"{name}: OCCT Shape INVALID!"
        assert len(shp.Solids) >= 1, f"{name}: Not a closed solid!"
        bb = shp.BoundBox
        vol_cm3 = shp.Volume / 1000.0
        mass_g = vol_cm3 * rho
        total_mass += mass_g
        print(
            f"CADCHECK|{name}|valid={shp.isValid()}|solids={len(shp.Solids)}"
            f"|X=[{bb.XMin:.2f},{bb.XMax:.2f}]|Y=[{bb.YMin:.2f},{bb.YMax:.2f}]|Z=[{bb.ZMin:.2f},{bb.ZMax:.2f}]"
            f"|vol_cm3={vol_cm3:.2f}|mass_g={mass_g:.1f}"
        )

    # Geometric clearance assertions
    r_in_215 = _r_in_ogive(215.0, p)
    guide_r_max = p["spring_bcd_r"] + p["guide_od"] / 2.0
    guide_ogive_gap = r_in_215 - guide_r_max
    assert guide_ogive_gap >= 7.00, f"Guide tube clearance to P04 @ Z=215 too small: {guide_ogive_gap:.2f} mm"
    assert feet_shape.BoundBox.ZMax <= 250.01, f"Push-feet protrude aft of Z=250: {feet_shape.BoundBox.ZMax}"
    print(
        f"P22_CLEARANCE|r_in_215={r_in_215:.3f}|guide_r_max={guide_r_max:.2f}"
        f"|guide_ogive_gap={guide_ogive_gap:.2f}|foot_ZMax={feet_shape.BoundBox.ZMax:.2f}"
        f"|foot_RMax={p['foot_toe_r_max']:.2f}|total_mass_g={total_mass:.1f}"
    )

    # Clash checks against P02, P04, and P21
    for label, path in [("P02", P02_FCSTD_PATH), ("P04", P04_FCSTD_PATH), ("P21", P21_FCSTD_PATH)]:
        if os.path.exists(path):
            ref_doc = FreeCAD.openDocument(path)
            ref_shapes = [o.Shape for o in ref_doc.Objects if hasattr(o, "Shape") and not o.Shape.isNull()]
            for name, shp, _ in specs:
                max_clash = 0.0
                for rs in ref_shapes:
                    cv = shp.common(rs).Volume
                    if cv > max_clash:
                        max_clash = cv
                print(f"CLASH_VS_{label}|{name}|vol_mm3={max_clash:.4f}")
                assert max_clash <= 0.05, f"CLASH between {name} and {label}: {max_clash:.4f} mm^3!"
            FreeCAD.closeDocument(ref_doc.Name)

    os.makedirs(os.path.dirname(FCSTD_PATH), exist_ok=True)
    os.makedirs(os.path.dirname(STEP_PATH), exist_ok=True)
    doc.saveAs(FCSTD_PATH)
    import Import
    Import.export([o_carrier, o_guides, o_springs, o_shims, o_feet], STEP_PATH)
    print(f"SAVED|fcstd={FCSTD_PATH}|step={STEP_PATH}")
    return [o_carrier, o_guides, o_springs, o_shims, o_feet]


if __name__ == "__main__":
    build_p22()

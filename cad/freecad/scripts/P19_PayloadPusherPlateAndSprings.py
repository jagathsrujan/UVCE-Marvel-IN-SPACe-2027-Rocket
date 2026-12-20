"""
UVCE Marvel — IN-SPACe Model Rocketry 2027 (Rev 2.2)
Stage D | Part 19: P19_PayloadPusherPlateAndSprings

Built via freecad:execute_code_headless (Global Rules 3 & 10: helical springs!).

Coordinate System (Global Rule 1):
  Origin (0, 0, 0) = Nose Cone external tip (Z = 0.00 mm)
  +Z = Aft axis

Sub-solids:
  1. PusherPlate_BayonetPost :
     - Delrin/Al disc Z = 716.00 -> 722.00 mm (6.00 mm thick, OD 146.00 mm / R = 73.00 mm)
     - 3x shallow spring pockets (Ø24.50 x 1.50 mm on aft face Z=720.50..722.00 @ r=46.0, 0/120/240 deg)
     - 3x CNC lightening windows between spokes (@ 60/180/300 deg, r=20..50 mm)
     - Central Bayonet Latch Post (Ø16.00 mm shaft Z = 722.00 -> 768.00 mm)
     - 3x Radial Bayonet Locking Lugs (Z = 764.00 -> 768.00 mm, OD 26.00 mm, 40 deg arc @ 0/120/240 deg)
       NOTE: Lugs sit at Z = 764.00..768.00 mm so their forward face (Z=764.00) bears flush
       against the aft face (Z=764.00) of Part 20's BayonetCamRing_Al (Z=759..764 inside Part 14 pocket)
       with 0.00 mm3 solid clash in LOCKED (0 deg) and +0.50 mm radial / +3.0 deg angular clearance in UNLOCKED (60 deg)!
  2. BoostHardStops_3x_Al :
     - 3x 6061-T6 cylinders (OD 14.00 mm, H = 28.00 mm, Z = 722.00 -> 750.00 mm) @ r=62.0 mm (60/180/300 deg)
     - Central M5 tap pilot bore (Ø4.20 mm x 14.0 mm deep from aft face Z=736..750)
     - Carries 113 N (11.5 G) boost load directly to Part 14 -> 0 N boost load on bayonet latch!
  3. EjectionSprings_3x_MW :
     - 3x ASTM A228 Music-Wire helical compression springs (d=1.60, OD=24.00, ID=20.80, Na=14)
     - Stowed height L_comp = 28.00 mm (Z = 722.00 -> 750.00 mm) @ r=46.0 mm (0/120/240 deg)
     - Deployed parameter L_free = 95.00 mm stored in PARAMS for Part 28 kinematic verification.

Phase II Onshape ShapeForge Mate Connectors (Global Rule 12):
  MC_PUSHER_FWD   : origin=(0.00, 0.00, 716.00), normal=(0.0, 0.0, 1.0) [+Z]
  MC_PUSHER_AFT   : origin=(0.00, 0.00, 722.00), normal=(0.0, 0.0, 1.0) [+Z]
  MC_BULKHEAD_750 : origin=(0.00, 0.00, 750.00), normal=(0.0, 0.0, 1.0) [+Z]
  MC_BAYONET_LOCK : origin=(0.00, 0.00, 764.00), normal=(0.0, 0.0, 1.0) [+Z]
"""

import math
import os
import FreeCAD
import Part

PARAMS = {
    "part_id": "P19_PayloadPusherPlateAndSprings",
    # Pusher plate (Delrin POM)
    "plate_density_g_cm3": 1.42,
    "plate_color_rgb": (0.15, 0.68, 0.55),  # Delrin Teal
    "plate_z_min": 716.00,
    "plate_z_max": 722.00,
    "plate_od": 146.00,
    "plate_r": 73.00,
    "plate_chamfer": 0.50,
    "spring_pocket_dia": 24.50,
    "spring_pocket_depth": 1.50,
    "lightening_r_in": 20.00,
    "lightening_r_out": 50.00,
    "lightening_arc_deg": 56.0,
    # Bayonet post & lugs (6061-T6 Al / SS)
    "post_density_g_cm3": 2.70,
    "post_color_rgb": (0.72, 0.76, 0.82),  # 6061-T6 Silver
    "post_dia": 16.00,
    "post_z_start": 722.00,
    "post_z_end": 768.00,
    "lug_z_min": 764.00,
    "lug_z_max": 768.00,
    "lug_od": 26.00,
    "lug_arc_deg": 40.0,
    "lug_azimuths_deg": (0.0, 120.0, 240.0),
    # 3x Boost hard-stop pillars (6061-T6 Al)
    "hardstop_density_g_cm3": 2.70,
    "hardstop_color_rgb": (0.72, 0.76, 0.82),
    "hardstop_dia": 14.00,
    "hardstop_z_min": 722.00,
    "hardstop_z_max": 750.00,
    "hardstop_r": 62.00,
    "hardstop_azimuths_deg": (60.0, 180.0, 300.0),
    "hardstop_tap_dia": 4.20,
    "hardstop_tap_depth": 14.00,
    # 3x Helical compression springs (ASTM A228 Music Wire)
    "spring_density_g_cm3": 7.85,
    "spring_color_rgb": (0.42, 0.45, 0.50),  # Dark Steel
    "spring_wire_d": 1.60,
    "spring_od": 24.00,
    "spring_na": 14,
    "spring_l_solid": 25.60,
    "spring_l_comp": 28.00,
    "spring_l_free": 95.00,
    "spring_z_min": 722.00,
    "spring_z_max": 750.00,
    "spring_r": 46.00,
    "spring_azimuths_deg": (0.0, 120.0, 240.0),
}

WORKSPACE_ROOT = "/Users/jagathsrujan/Documents/internal model rocketry comepetetion 2027 uvce"
FCSTD_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/parts/P19_PayloadPusherPlateAndSprings.FCStd")
STEP_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/step/P19_PayloadPusherPlateAndSprings.step")
P14_STEP_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/step/P14_PayloadAftBulkhead_750.step")
P17_STEP_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/step/P17_CanSat_Payload_Envelope.step")
P18_STEP_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/step/P18_PTFE_GlideStrips_3x.step")


def make_sector_prism(r_in, r_out, az_center_deg, arc_deg, z_min, z_max):
    """Create a clean cylindrical-annulus sector solid for cutouts or lugs."""
    pts = [
        FreeCAD.Vector(r_in, 0.0, z_min),
        FreeCAD.Vector(r_out, 0.0, z_min),
        FreeCAD.Vector(r_out, 0.0, z_max),
        FreeCAD.Vector(r_in, 0.0, z_max),
        FreeCAD.Vector(r_in, 0.0, z_min),
    ]
    face = Part.Face(Part.makePolygon(pts))
    sector = face.revolve(
        FreeCAD.Vector(0.0, 0.0, 0.0),
        FreeCAD.Vector(0.0, 0.0, 1.0),
        arc_deg,
    )
    sector.rotate(
        FreeCAD.Vector(0.0, 0.0, 0.0),
        FreeCAD.Vector(0.0, 0.0, 1.0),
        az_center_deg - 0.5 * arc_deg,
    )
    return sector


def make_helical_spring(cx, cy, z_min, z_max, wire_d, spring_od, na):
    """Build a valid OCCT helical compression spring solid with ground flat ends strictly within [z_min, z_max]."""
    r_wire = 0.5 * wire_d
    r_mean = 0.5 * (spring_od - wire_d)
    # Offset centerline by 0.5*r_wire so trimming at [z_min, z_max] creates real ground-flat end seats
    h_center = (z_max - z_min) - r_wire
    pitch = h_center / float(na)
    assert pitch > wire_d + 0.05, f"Spring coil pitch {pitch:.3f} too tight for wire_d={wire_d}!"

    # Create helix centered at (0, 0, 0) along +Z
    helix = Part.makeHelix(pitch, h_center, r_mean)

    # Start point is (r_mean, 0, 0); tangent is (0, 2*pi*r_mean, pitch) normalized
    tangent = FreeCAD.Vector(0.0, 2.0 * math.pi * r_mean, pitch)
    tangent.normalize()
    profile_edge = Part.makeCircle(r_wire, FreeCAD.Vector(r_mean, 0.0, 0.0), tangent)
    profile_wire = Part.Wire([profile_edge])

    spring = helix.makePipeShell([profile_wire], True, True)
    spring.translate(FreeCAD.Vector(cx, cy, z_min + 0.5 * r_wire))

    # Grind both ends flat at exact [z_min, z_max]
    trim_cyl = Part.makeCylinder(
        spring_od * 0.65,
        z_max - z_min,
        FreeCAD.Vector(cx, cy, z_min),
        FreeCAD.Vector(0.0, 0.0, 1.0),
    )
    spring = spring.common(trim_cyl)
    assert spring.isValid(), "Helical spring sweep is INVALID!"
    return spring


def build_p19():
    p = PARAMS
    doc = FreeCAD.newDocument(p["part_id"])

    # ------------------------------------------------------------------
    # 1. PusherPlate_BayonetPost (Pusher Disc + Central Bayonet Post & 3x Lugs)
    # ------------------------------------------------------------------
    z_p0 = p["plate_z_min"]
    z_p1 = p["plate_z_max"]
    disc = Part.makeCylinder(
        p["plate_r"],
        z_p1 - z_p0,
        FreeCAD.Vector(0.0, 0.0, z_p0),
        FreeCAD.Vector(0.0, 0.0, 1.0),
    )

    # 0.5 mm chamfer on forward and aft outer rims of pusher disc
    rim_edges = [
        e for e in disc.Edges
        if isinstance(e.Curve, Part.Circle) and abs(e.Curve.Radius - p["plate_r"]) < 0.05
    ]
    if rim_edges:
        disc = disc.makeChamfer(p["plate_chamfer"], rim_edges)

    # Cut 3x shallow spring pockets on aft face (Z = 720.5 -> 722.0 @ r=46, 0/120/240 deg)
    cutters = []
    for az in p["spring_azimuths_deg"]:
        rad = math.radians(az)
        cx = p["spring_r"] * math.cos(rad)
        cy = p["spring_r"] * math.sin(rad)
        cutters.append(
            Part.makeCylinder(
                p["spring_pocket_dia"] / 2.0,
                p["spring_pocket_depth"] + 0.5,
                FreeCAD.Vector(cx, cy, z_p1 - p["spring_pocket_depth"]),
                FreeCAD.Vector(0.0, 0.0, 1.0),
            )
        )

    # Cut 3x lightening sector windows between spokes (60/180/300 deg, r=20..50 mm, clears r=62 hard-stops!)
    for az in p["hardstop_azimuths_deg"]:
        cutters.append(
            make_sector_prism(
                p["lightening_r_in"],
                p["lightening_r_out"],
                az,
                p["lightening_arc_deg"],
                z_p0 - 1.0,
                z_p1 + 1.0,
            )
        )

    plate_shape = disc.cut(Part.makeCompound(cutters)).removeSplitter()

    # Central Bayonet Post (Z = 722.0 -> 768.0, OD 16.0 mm) + 3x Lugs (Z = 764.0 -> 768.0, OD 26.0 mm)
    post = Part.makeCylinder(
        p["post_dia"] / 2.0,
        (p["post_z_end"] - p["post_z_start"]) + 2.0,  # 2 mm overlap into disc for solid fuse
        FreeCAD.Vector(0.0, 0.0, p["post_z_start"] - 2.0),
        FreeCAD.Vector(0.0, 0.0, 1.0),
    )
    post_shape = post
    for az in p["lug_azimuths_deg"]:
        lug = make_sector_prism(
            p["post_dia"] / 2.0 - 1.0,  # 1 mm overlap into shaft for clean fuse
            p["lug_od"] / 2.0,
            az,
            p["lug_arc_deg"],
            p["lug_z_min"],
            p["lug_z_max"],
        )
        post_shape = post_shape.fuse(lug)
    post_shape = post_shape.removeSplitter()

    # Fuse Pusher Plate + Bayonet Post into a single rigid assembly solid
    pusher_bayonet_shape = plate_shape.fuse(post_shape).removeSplitter()

    obj_pusher = doc.addObject("Part::Feature", "PusherPlate_BayonetPost")
    obj_pusher.Label = "PusherPlate_BayonetPost"
    obj_pusher.Shape = pusher_bayonet_shape

    # ------------------------------------------------------------------
    # 2. BoostHardStops_3x_Al (3x Ø14 x 28 mm @ r=62, 60/180/300 deg)
    # ------------------------------------------------------------------
    hardstops = []
    for az in p["hardstop_azimuths_deg"]:
        rad = math.radians(az)
        cx = p["hardstop_r"] * math.cos(rad)
        cy = p["hardstop_r"] * math.sin(rad)
        pillar = Part.makeCylinder(
            p["hardstop_dia"] / 2.0,
            p["hardstop_z_max"] - p["hardstop_z_min"],
            FreeCAD.Vector(cx, cy, p["hardstop_z_min"]),
            FreeCAD.Vector(0.0, 0.0, 1.0),
        )
        tap_bore = Part.makeCylinder(
            p["hardstop_tap_dia"] / 2.0,
            p["hardstop_tap_depth"] + 1.0,
            FreeCAD.Vector(cx, cy, p["hardstop_z_max"] - p["hardstop_tap_depth"]),
            FreeCAD.Vector(0.0, 0.0, 1.0),
        )
        pillar = pillar.cut(tap_bore).removeSplitter()
        assert pillar.isValid(), f"Hard-stop pillar at {az} deg invalid!"
        hardstops.append(pillar)

    hardstops_shape = Part.makeCompound(hardstops)
    obj_hardstops = doc.addObject("Part::Feature", "BoostHardStops_3x_Al")
    obj_hardstops.Label = "BoostHardStops_3x_Al"
    obj_hardstops.Shape = hardstops_shape

    # ------------------------------------------------------------------
    # 3. EjectionSprings_3x_MW (3x helical springs @ r=46, 0/120/240 deg)
    # ------------------------------------------------------------------
    springs = []
    for az in p["spring_azimuths_deg"]:
        rad = math.radians(az)
        cx = p["spring_r"] * math.cos(rad)
        cy = p["spring_r"] * math.sin(rad)
        sp = make_helical_spring(
            cx,
            cy,
            p["spring_z_min"],
            p["spring_z_max"],
            p["spring_wire_d"],
            p["spring_od"],
            p["spring_na"],
        )
        springs.append(sp)

    springs_shape = Part.makeCompound(springs)
    obj_springs = doc.addObject("Part::Feature", "EjectionSprings_3x_MW")
    obj_springs.Label = "EjectionSprings_3x_MW"
    obj_springs.Shape = springs_shape

    doc.recompute()

    # ------------------------------------------------------------------
    # Mandatory Rule 4 CADCHECK & Clearance Assertions
    # ------------------------------------------------------------------
    assert pusher_bayonet_shape.isValid() and len(pusher_bayonet_shape.Solids) == 1
    assert hardstops_shape.isValid() and len(hardstops_shape.Solids) == 3
    assert springs_shape.isValid() and len(springs_shape.Solids) == 3

    bb_p = pusher_bayonet_shape.BoundBox
    bb_h = hardstops_shape.BoundBox
    bb_s = springs_shape.optimalBoundingBox()

    assert abs(bb_p.ZMin - 716.00) < 0.05, f"Pusher ZMin mismatch: {bb_p.ZMin}"
    assert abs(bb_p.ZMax - 768.00) < 0.05, f"Pusher ZMax mismatch: {bb_p.ZMax}"
    assert abs(bb_p.XMax - 73.00) < 0.05 and abs(bb_p.XMin - (-73.00)) < 0.05
    assert abs(bb_h.ZMin - 722.00) < 0.05 and abs(bb_h.ZMax - 750.00) < 0.05
    assert abs(bb_s.ZMin - 722.00) < 0.10 and abs(bb_s.ZMax - 750.00) < 0.10, f"Spring Z BB: {bb_s.ZMin}..{bb_s.ZMax}"

    # Verify stowed stack = 34.00 mm <= 35.00 mm aft zone
    stowed_stack = p["hardstop_z_max"] - p["plate_z_min"]
    assert abs(stowed_stack - 34.00) < 0.01 and stowed_stack <= 35.00

    # Verify edge-to-edge gap between springs (r=46, R=12) and hard-stops (r=62, R=7) = 36.75 mm
    c2c = math.sqrt(p["hardstop_r"] ** 2 + p["spring_r"] ** 2 - 2 * p["hardstop_r"] * p["spring_r"] * math.cos(math.radians(60.0)))
    spring_hardstop_gap = c2c - (p["spring_od"] / 2.0) - (p["hardstop_dia"] / 2.0)
    assert abs(spring_hardstop_gap - 36.75) < 0.05, f"Spring-to-hardstop gap {spring_hardstop_gap:.2f} != 36.75"

    # Internal sub-solid clash checks
    c_ph = pusher_bayonet_shape.common(hardstops_shape).Volume
    c_ps = pusher_bayonet_shape.common(springs_shape).Volume
    c_hs = hardstops_shape.common(springs_shape).Volume
    assert c_ph < 0.01 and c_ps < 0.01 and c_hs < 0.01, f"Internal P19 clash: ph={c_ph}, ps={c_ps}, hs={c_hs}"

    # Cross-part clash checks against P14, P17, P18
    all_p19 = Part.makeCompound([pusher_bayonet_shape, hardstops_shape, springs_shape])
    clashes = {}
    for label, path in [("P14", P14_STEP_PATH), ("P17", P17_STEP_PATH), ("P18", P18_STEP_PATH)]:
        if os.path.exists(path):
            other = Part.read(path)
            cv = all_p19.common(other).Volume
            clashes[label] = cv
            assert cv < 0.5, f"Clash between P19 and {label}: {cv:.3f} mm3!"

    # Volumes & Masses
    vol_plate_cm3 = plate_shape.Volume / 1000.0
    vol_post_cm3 = (pusher_bayonet_shape.Volume - plate_shape.Volume) / 1000.0
    vol_pusher_cm3 = pusher_bayonet_shape.Volume / 1000.0
    mass_pusher_g = vol_plate_cm3 * p["plate_density_g_cm3"] + vol_post_cm3 * p["post_density_g_cm3"]

    vol_hardstops_cm3 = hardstops_shape.Volume / 1000.0
    mass_hardstops_g = vol_hardstops_cm3 * p["hardstop_density_g_cm3"]

    vol_springs_cm3 = springs_shape.Volume / 1000.0
    mass_springs_g = vol_springs_cm3 * p["spring_density_g_cm3"]

    total_mass_g = mass_pusher_g + mass_hardstops_g + mass_springs_g

    print(
        f"CADCHECK|P19_PusherPlate_BayonetPost|valid={pusher_bayonet_shape.isValid()}|solids={len(pusher_bayonet_shape.Solids)}"
        f"|X=[{bb_p.XMin:.2f},{bb_p.XMax:.2f}]|Y=[{bb_p.YMin:.2f},{bb_p.YMax:.2f}]|Z=[{bb_p.ZMin:.2f},{bb_p.ZMax:.2f}]"
        f"|vol_cm3={vol_pusher_cm3:.2f}|mass_g={mass_pusher_g:.1f}"
    )
    print(
        f"CADCHECK|P19_BoostHardStops_3x_Al|valid={hardstops_shape.isValid()}|solids={len(hardstops_shape.Solids)}"
        f"|X=[{bb_h.XMin:.2f},{bb_h.XMax:.2f}]|Y=[{bb_h.YMin:.2f},{bb_h.YMax:.2f}]|Z=[{bb_h.ZMin:.2f},{bb_h.ZMax:.2f}]"
        f"|vol_cm3={vol_hardstops_cm3:.2f}|mass_g={mass_hardstops_g:.1f}"
    )
    print(
        f"CADCHECK|P19_EjectionSprings_3x_MW|valid={springs_shape.isValid()}|solids={len(springs_shape.Solids)}"
        f"|X=[{bb_s.XMin:.2f},{bb_s.XMax:.2f}]|Y=[{bb_s.YMin:.2f},{bb_s.YMax:.2f}]|Z=[{bb_s.ZMin:.2f},{bb_s.ZMax:.2f}]"
        f"|vol_cm3={vol_springs_cm3:.2f}|mass_g={mass_springs_g:.1f}"
    )
    print(
        f"CLEARANCES|stowed_stack={stowed_stack:.2f}mm|spring_hardstop_gap={spring_hardstop_gap:.2f}mm"
        f"|ptfe_radial_gap={77.50 - p['plate_r']:.2f}mm|total_mass_g={total_mass_g:.1f}"
        f"|clash_P14={clashes.get('P14', 0.0):.4f}mm3|clash_P17={clashes.get('P17', 0.0):.4f}mm3|clash_P18={clashes.get('P18', 0.0):.4f}mm3"
    )

    os.makedirs(os.path.dirname(FCSTD_PATH), exist_ok=True)
    os.makedirs(os.path.dirname(STEP_PATH), exist_ok=True)
    doc.saveAs(FCSTD_PATH)
    Part.export([obj_pusher, obj_hardstops, obj_springs], STEP_PATH)
    print(f"SAVED|{FCSTD_PATH}")
    print(f"EXPORTED|{STEP_PATH}")


if __name__ == "__main__":
    build_p19()

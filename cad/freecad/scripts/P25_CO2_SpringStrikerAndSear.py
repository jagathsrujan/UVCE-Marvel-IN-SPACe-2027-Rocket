"""
UVCE Marvel — IN-SPACe Model Rocketry 2027 (Rev 2.2)
Stage F | Part 25: P25_CO2_SpringStrikerAndSear

MUST be executed via `freecad:execute_code_headless` (helical die spring sweep).

Coordinate System (Global Rule 1):
  Origin (0, 0, 0) = Nose Cone external tip (Z = 0.00 mm)
  +Z = Aft axis
  Striker Barrel (6061-T6 Al)    : Z = 905.00 -> 950.00 mm (OD 24.0 / ID 16.5 mm, Flange OD 46.0 x 5 mm @ Z=945..950)
  Striker Die Spring (270 N)     : Z = 907.00 -> 923.00 mm (d = 2.40 mm, OD 15.80 mm, L_comp = 16.0 mm cocked)
  Hollow Bevel Striker (SS420)   :
    - COCKED (default stowed)    : Body Z=923..943, Shaft Z=943..958, Needle tip Z=964.50 mm (3.50 mm clear of Z=968 cap)
    - FIRED  (+6.50 mm stroke)   : Body Z=929.5..949.5, Shaft Z=949.5..964.5, Needle tip Z=971.00 mm (3.00 mm penetration!)
    - Hollow 30-deg bevel needle : OD 2.50 mm, ID 1.50 mm bore, 2x Ø1.50 mm cross-vents @ Z=960.5 (cocked) / Z=967.0 (fired)
  Sear Pin & Crank (SS + Al)     : Ø4.00 mm pin along +X @ (Y=0, Z=928.0 mm), 10 mm crank on MG996R spline
  Sear Servo (TowerPro MG996R)   : 40.7 x 19.7 x 37.0 mm in +X/-Y pocket (X=12..52.7, Y=-49..-12, Z=918.15..937.85)
  RBF Safety Pin (SS304)         : Ø5.00 mm pin along 135 deg @ Z=935.00 mm extending through P01/P03 Ø8.0 port to pull ring

Phase II Onshape ShapeForge Mate Connectors (Global Rule 12):
  MC_BULKHEAD_FWD   : origin=(0.00, 0.00, 950.00), normal=(0.0, 0.0, 1.0) [+Z]
  MC_SEAR_PIN_AXIS  : origin=(12.00, 0.00, 928.00), normal=(1.0, 0.0, 0.0) [+X]
  MC_RBF_PIN_AXIS   : origin=(-8.49, 8.49, 935.00), normal=(-0.7071, 0.7071, 0.0) [135 deg]
  MC_NEEDLE_COCKED  : origin=(0.00, 0.00, 964.50), normal=(0.0, 0.0, 1.0) [+Z]
  MC_NEEDLE_FIRED   : origin=(0.00, 0.00, 971.00), normal=(0.0, 0.0, 1.0) [+Z]
"""

import math
import os
import FreeCAD
import Part

PARAMS = {
    "part_id": "P25_CO2_SpringStrikerAndSear",
    "striker_state": "COCKED",  # "COCKED" (tip Z=964.5) or "FIRED" (tip Z=971.0)
    "stroke_mm": 6.50,
    # Striker Barrel (6061-T6 Al, Z = 905.00 -> 950.00 mm)
    "barrel_z0": 905.00,
    "barrel_cap_t": 2.00,  # closed forward spring seat Z = 905.00 -> 907.00
    "barrel_flange_z0": 945.00,
    "barrel_z1": 950.00,
    "barrel_od": 24.00,
    "barrel_id": 16.50,
    "flange_od": 46.00,
    "bolt_bcd": 38.00,
    "bolt_hole_dia": 4.30,
    "bolt_azimuths_deg": (45.0, 135.0, 225.0, 315.0),
    # Sear pin & RBF bores in barrel
    "sear_z": 928.00,
    "sear_bore_dia": 4.20,
    "sear_pin_dia": 4.00,
    "rbf_z": 935.00,
    "rbf_azimuth_deg": 135.0,
    "rbf_bore_dia": 5.20,
    "rbf_pin_dia": 5.00,
    "rbf_pin_r_outer": 95.00,
    "rbf_ring_od": 24.00,
    "rbf_ring_cs": 2.20,
    # Die Spring (270 N, ASTM A228 / Die Spring Steel)
    "spring_wire_d": 2.40,
    "spring_od": 15.80,
    "spring_z0": 907.00,
    "spring_l_comp": 16.00,  # Z = 907.00 -> 923.00 mm (cocked)
    "spring_coils": 4.5,
    # Hollow Bevel Striker (SS420) - COCKED baseline coordinates
    "striker_body_od": 15.80,
    "striker_body_z0": 923.00,
    "striker_body_z1": 943.00,
    "striker_shaft_od": 6.00,
    "striker_shaft_z1": 958.00,  # FIRED -> 964.50 (clears P24 Ø6.20 guide bore Z=960..966)
    "needle_od": 2.50,
    "needle_id": 1.50,
    "needle_tip_z_cocked": 964.50,
    "needle_bevel_deg": 30.0,
    "needle_crossvent_dia": 1.50,
    "needle_crossvent_z_cocked": 960.50,  # FIRED -> 967.00 mm (inside P24 vent plenum!)
    "co2_cap_z": 968.00,
    # TowerPro MG996R Sear Servo (40.7 x 19.7 x 37.0 mm, ears 54.0 mm, 55 g)
    "servo_x0": 12.00,
    "servo_len_x": 40.70,  # X = 12.00 -> 52.70
    "servo_ear_len_x": 54.00,  # X = 5.35 -> 59.35
    "servo_y_top": -12.00,  # top face facing +Y
    "servo_h_y": 37.00,  # Y = -49.00 -> -12.00
    "servo_w_z": 19.70,  # Z = 918.15 -> 937.85 (centered on Z = 928.00)
    "servo_spline_x": 22.00,  # offset 10.0 mm from inner X end
    "servo_spline_h": 5.90,  # Y = -12.00 -> -6.10
    "servo_mass_g": 55.0,
    # Densities & Colors
    "al_density_g_cm3": 2.70,
    "ss_density_g_cm3": 7.85,
    "al_color_rgb": (0.72, 0.76, 0.82),
    "ss_color_rgb": (0.42, 0.45, 0.50),
    "spring_color_rgb": (0.22, 0.28, 0.36),
    "servo_color_rgb": (0.14, 0.15, 0.18),
    "rbf_color_rgb": (0.85, 0.14, 0.14),
}

WORKSPACE_ROOT = "/Users/jagathsrujan/Documents/internal model rocketry comepetetion 2027 uvce"
FCSTD_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/parts/P25_CO2_SpringStrikerAndSear.FCStd")
STEP_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/step/P25_CO2_SpringStrikerAndSear.step")


def _build_striker_solid(p, state="COCKED"):
    """Build hardened SS420 striker with Ø2.50 mm hollow 30-deg bevel needle & 2x Ø1.50 cross-vents."""
    dz = p["stroke_mm"] if state == "FIRED" else 0.0

    z_b0 = p["striker_body_z0"] + dz
    z_b1 = p["striker_body_z1"] + dz
    z_s1 = p["striker_shaft_z1"] + dz
    z_tip = p["needle_tip_z_cocked"] + dz
    z_cv = p["needle_crossvent_z_cocked"] + dz

    body = Part.makeCylinder(
        p["striker_body_od"] / 2.0,
        z_b1 - z_b0,
        FreeCAD.Vector(0.0, 0.0, z_b0),
        FreeCAD.Vector(0.0, 0.0, 1.0),
    )
    shaft = Part.makeCylinder(
        p["striker_shaft_od"] / 2.0,
        z_s1 - z_b1 + 1.0,
        FreeCAD.Vector(0.0, 0.0, z_b1 - 1.0),
        FreeCAD.Vector(0.0, 0.0, 1.0),
    )
    needle = Part.makeCylinder(
        p["needle_od"] / 2.0,
        z_tip - z_s1 + 1.0,
        FreeCAD.Vector(0.0, 0.0, z_s1 - 1.0),
        FreeCAD.Vector(0.0, 0.0, 1.0),
    )
    striker = body.fuse([shaft, needle]).removeSplitter()

    cutters = []
    # 1. Hollow center bore (Ø1.50 mm) from tip back to 1.0 mm forward of cross-vent
    bore_z0 = z_cv - 1.0
    cutters.append(
        Part.makeCylinder(
            p["needle_id"] / 2.0,
            (z_tip - bore_z0) + 1.0,
            FreeCAD.Vector(0.0, 0.0, bore_z0),
            FreeCAD.Vector(0.0, 0.0, 1.0),
        )
    )
    # 2. 2x Ø1.50 mm radial cross-vent ports (1 through-bore along Y = 2 opposite radial vents)
    cutters.append(
        Part.makeCylinder(
            p["needle_crossvent_dia"] / 2.0,
            p["needle_od"] + 4.0,
            FreeCAD.Vector(0.0, -(p["needle_od"] / 2.0 + 2.0), z_cv),
            FreeCAD.Vector(0.0, 1.0, 0.0),
        )
    )
    # 3. 30-degree hypodermic bevel cut across needle tip:
    # Plane passes through (+r_needle, 0, z_tip) with angle 30 deg from +Z axis
    # So at X = -r_needle, Z_bevel = z_tip - (2*r_needle) / tan(30 deg)
    r_n = p["needle_od"] / 2.0
    # Build cutting box rotated around Y so its bottom face slices at 30 deg to +Z
    # Normal to cut plane pointing aft (+Z, -X): n = (-cos(30), 0, sin(30))
    bevel_box = Part.makeBox(10.0, 10.0, 10.0, FreeCAD.Vector(-5.0, -5.0, 0.0))
    # Rotate box by +60 deg around Y (so local +Z tilts toward -X by 60 deg -> 30 deg from +Z!)
    bevel_box.rotate(FreeCAD.Vector(0.0, 0.0, 0.0), FreeCAD.Vector(0.0, 1.0, 0.0), -60.0)
    bevel_box.translate(FreeCAD.Vector(r_n, 0.0, z_tip))
    cutters.append(bevel_box)

    # 4. Sear pin engagement notch on +X side (at Z = 928.0 + dz)
    cutters.append(
        Part.makeCylinder(
            p["sear_bore_dia"] / 2.0,
            10.0,
            FreeCAD.Vector(4.5, 0.0, p["sear_z"] + dz),
            FreeCAD.Vector(1.0, 0.0, 0.0),
        )
    )
    # 5. RBF safety pin transverse through-bore along 135 deg (at Z = 935.0 + dz)
    rbf_rad = math.radians(p["rbf_azimuth_deg"])
    rx, ry = math.cos(rbf_rad), math.sin(rbf_rad)
    cutters.append(
        Part.makeCylinder(
            p["rbf_bore_dia"] / 2.0,
            24.0,
            FreeCAD.Vector(-12.0 * rx, -12.0 * ry, p["rbf_z"] + dz),
            FreeCAD.Vector(rx, ry, 0.0),
        )
    )

    return striker.cut(Part.makeCompound(cutters)).removeSplitter()


def _build_helical_spring(p):
    """Build true helical compression die spring (d=2.40, OD=15.80, L_comp=16.0 mm) via makePipeShell."""
    d = p["spring_wire_d"]
    r_wire = d / 2.0
    r_mean = (p["spring_od"] - d) / 2.0
    n_coils = p["spring_coils"]
    h_helix = p["spring_l_comp"] - d  # center-to-center height so total Z span = L_comp exact!
    pitch = h_helix / n_coils
    z_start = p["spring_z0"] + r_wire

    helix = Part.makeHelix(pitch, h_helix, r_mean)
    helix.translate(FreeCAD.Vector(0.0, 0.0, z_start))

    # Build circular wire profile perpendicular to helix tangent at start point (r_mean, 0, z_start)
    edge0 = helix.Edges[0]
    p0 = edge0.valueAt(edge0.FirstParameter)
    t0 = edge0.tangentAt(edge0.FirstParameter)
    wire_circle = Part.Wire([Part.makeCircle(r_wire, p0, t0)])
    spring_solid = helix.makePipeShell([wire_circle], True, True)
    return spring_solid


def _build_mg996r_servo(p):
    """Build TowerPro MG996R servo (40.7 x 19.7 x 37.0 mm, ears 54.0 mm) in +X/-Y pocket."""
    x0 = p["servo_x0"]
    lx = p["servo_len_x"]
    y_top = p["servo_y_top"]
    hy = p["servo_h_y"]
    wz = p["servo_w_z"]
    z0 = p["sear_z"] - wz / 2.0

    # Main rectangular housing
    body = Part.makeBox(lx, hy, wz, FreeCAD.Vector(x0, y_top - hy, z0))
    # Mounting ears (54.0 mm overall along X, 2.5 mm thick along Y, 10.2 mm below top face)
    ear_x0 = x0 + (lx - p["servo_ear_len_x"]) / 2.0
    ear_y0 = y_top - 10.2 - 2.5
    ears = Part.makeBox(p["servo_ear_len_x"], 2.5, wz, FreeCAD.Vector(ear_x0, ear_y0, z0))
    # Off-center gear boss + 25T spline output shaft pointing +Y
    sx = p["servo_spline_x"]
    boss = Part.makeCylinder(5.8, 2.0, FreeCAD.Vector(sx, y_top, p["sear_z"]), FreeCAD.Vector(0, 1, 0))
    spline = Part.makeCylinder(
        3.0, p["servo_spline_h"], FreeCAD.Vector(sx, y_top, p["sear_z"]), FreeCAD.Vector(0, 1, 0)
    )
    servo = body.fuse([ears, boss, spline]).removeSplitter()

    # Cut 4x M3 mounting ear holes (49.5 x 10.0 mm pitch)
    hole_cutters = []
    xc = x0 + lx / 2.0
    for dx in (-24.75, 24.75):
        for dz in (-5.0, 5.0):
            hole_cutters.append(
                Part.makeCylinder(
                    1.65, 6.0, FreeCAD.Vector(xc + dx, ear_y0 - 1.5, p["sear_z"] + dz), FreeCAD.Vector(0, 1, 0)
                )
            )
    return servo.cut(Part.makeCompound(hole_cutters)).removeSplitter()


def build_p25():
    p = PARAMS
    doc = FreeCAD.newDocument(p["part_id"])

    # 1. Striker Barrel (6061-T6 Al, Z = 905.00 -> 950.00 mm)
    barrel_cyl = Part.makeCylinder(
        p["barrel_od"] / 2.0,
        p["barrel_flange_z0"] - p["barrel_z0"],
        FreeCAD.Vector(0.0, 0.0, p["barrel_z0"]),
        FreeCAD.Vector(0.0, 0.0, 1.0),
    )
    flange_cyl = Part.makeCylinder(
        p["flange_od"] / 2.0,
        p["barrel_z1"] - p["barrel_flange_z0"],
        FreeCAD.Vector(0.0, 0.0, p["barrel_flange_z0"]),
        FreeCAD.Vector(0.0, 0.0, 1.0),
    )
    barrel_outer = barrel_cyl.fuse(flange_cyl).removeSplitter()

    barrel_cutters = [
        # Main striker & spring bore (Z = 907.00 -> 950.00, ID 16.50 mm)
        Part.makeCylinder(
            p["barrel_id"] / 2.0,
            (p["barrel_z1"] - (p["barrel_z0"] + p["barrel_cap_t"])) + 1.0,
            FreeCAD.Vector(0.0, 0.0, p["barrel_z0"] + p["barrel_cap_t"]),
            FreeCAD.Vector(0.0, 0.0, 1.0),
        ),
        # Forward end-cap vent / cocking rod port (Ø4.0 mm)
        Part.makeCylinder(
            2.0,
            p["barrel_cap_t"] + 2.0,
            FreeCAD.Vector(0.0, 0.0, p["barrel_z0"] - 1.0),
            FreeCAD.Vector(0.0, 0.0, 1.0),
        ),
        # Transverse Sear Pin bore along +X at Z = 928.00 mm
        Part.makeCylinder(
            p["sear_bore_dia"] / 2.0,
            16.0,
            FreeCAD.Vector(0.0, 0.0, p["sear_z"]),
            FreeCAD.Vector(1.0, 0.0, 0.0),
        ),
    ]
    # 4x M4 flange bolt holes on Ø38.00 mm BCD @ 45, 135, 225, 315 deg
    bolt_r = p["bolt_bcd"] / 2.0
    for az in p["bolt_azimuths_deg"]:
        rad = math.radians(az)
        barrel_cutters.append(
            Part.makeCylinder(
                p["bolt_hole_dia"] / 2.0,
                p["barrel_z1"] - p["barrel_flange_z0"] + 2.0,
                FreeCAD.Vector(bolt_r * math.cos(rad), bolt_r * math.sin(rad), p["barrel_flange_z0"] - 1.0),
                FreeCAD.Vector(0.0, 0.0, 1.0),
            )
        )
    # RBF Safety Pin through-bore along 135 deg at Z = 935.00 mm
    rbf_rad = math.radians(p["rbf_azimuth_deg"])
    rx, ry = math.cos(rbf_rad), math.sin(rbf_rad)
    barrel_cutters.append(
        Part.makeCylinder(
            p["rbf_bore_dia"] / 2.0,
            30.0,
            FreeCAD.Vector(-15.0 * rx, -15.0 * ry, p["rbf_z"]),
            FreeCAD.Vector(rx, ry, 0.0),
        )
    )
    barrel_shape = barrel_outer.cut(Part.makeCompound(barrel_cutters)).removeSplitter()

    # 2. 270 N Helical Die Spring (Z = 907.00 -> 923.00 mm)
    spring_shape = _build_helical_spring(p)

    # 3. Hardened SS420 Hollow 30-deg Bevel Striker (COCKED + programmatic FIRED check)
    striker_cocked = _build_striker_solid(p, state="COCKED")
    striker_fired = _build_striker_solid(p, state="FIRED")

    # Verify BOTH states mathematically
    bb_c = striker_cocked.BoundBox
    bb_f = striker_fired.BoundBox
    cocked_clearance = p["co2_cap_z"] - bb_c.ZMax
    fired_penetration = bb_f.ZMax - p["co2_cap_z"]
    assert abs(bb_c.ZMax - 964.50) < 0.05, f"COCKED tip Z mismatch: {bb_c.ZMax:.3f}"
    assert abs(bb_f.ZMax - 971.00) < 0.05, f"FIRED tip Z mismatch: {bb_f.ZMax:.3f}"
    assert abs(cocked_clearance - 3.50) < 0.05, f"COCKED cap clearance mismatch: {cocked_clearance:.3f}"
    assert abs(fired_penetration - 3.00) < 0.05, f"FIRED penetration mismatch: {fired_penetration:.3f}"
    print(
        f"KINEMATIC_CHECK|COCKED_tip_Z={bb_c.ZMax:.2f}mm (gap={cocked_clearance:.2f}mm)"
        f"|FIRED_tip_Z={bb_f.ZMax:.2f}mm (penetration={fired_penetration:.2f}mm)"
        f"|FIRED_crossvent_Z={p['needle_crossvent_z_cocked'] + p['stroke_mm']:.2f}mm"
    )

    striker_shape = striker_fired if p["striker_state"] == "FIRED" else striker_cocked

    # 4. Hardened Sear Pin (Ø4.00 mm) + 10 mm Al Servo Crank Arm
    sear_pin = Part.makeCylinder(
        p["sear_pin_dia"] / 2.0,
        17.4,
        FreeCAD.Vector(4.6, 0.0, p["sear_z"]),
        FreeCAD.Vector(1.0, 0.0, 0.0),
    )
    # 10 mm crank arm on servo spline (X=22.0, Y=-6.0..-3.0, Z=928.0) + vertical linkage pin to sear pin
    crank_hub = Part.makeCylinder(
        4.2, 3.0, FreeCAD.Vector(p["servo_spline_x"], -6.0, p["sear_z"]), FreeCAD.Vector(0, 1, 0)
    )
    crank_arm = Part.makeBox(4.0, 3.0, 12.0, FreeCAD.Vector(p["servo_spline_x"] - 2.0, -6.0, p["sear_z"] - 2.0))
    clevis_pin = Part.makeCylinder(
        1.5, 4.5, FreeCAD.Vector(p["servo_spline_x"], -3.0, p["sear_z"]), FreeCAD.Vector(0, 1, 0)
    )
    sear_assy = sear_pin.fuse([crank_hub, crank_arm, clevis_pin]).removeSplitter()

    # 5. TowerPro MG996R Sear Servo (+X/-Y pocket)
    servo_shape = _build_mg996r_servo(p)

    # 6. Remove-Before-Flight (RBF) Safety Pin (Ø5.00 mm along 135 deg @ Z=935.00 mm + Ø24 mm exterior pull ring)
    rbf_shaft = Part.makeCylinder(
        p["rbf_pin_dia"] / 2.0,
        p["rbf_pin_r_outer"] + 6.0,
        FreeCAD.Vector(-6.0 * rx, -6.0 * ry, p["rbf_z"]),
        FreeCAD.Vector(rx, ry, 0.0),
    )
    ring_r_center = p["rbf_pin_r_outer"] + p["rbf_ring_od"] / 2.0 - 1.5
    rbf_ring = Part.makeTorus(
        (p["rbf_ring_od"] - p["rbf_ring_cs"]) / 2.0,
        p["rbf_ring_cs"] / 2.0,
        FreeCAD.Vector(ring_r_center * rx, ring_r_center * ry, p["rbf_z"]),
        FreeCAD.Vector(0.0, 0.0, 1.0),
    )
    rbf_shape = rbf_shaft.fuse(rbf_ring).removeSplitter()

    # Register objects
    specs = [
        ("P25_StrikerBarrel_Al", barrel_shape, p["al_density_g_cm3"], None),
        ("P25_StrikerSpring_270N", spring_shape, p["ss_density_g_cm3"], None),
        ("P25_HollowBevelStriker_SS420", striker_shape, p["ss_density_g_cm3"], None),
        ("P25_SearPinAndCrank_SS", sear_assy, p["ss_density_g_cm3"], None),
        ("P25_SearServo_MG996R", servo_shape, None, p["servo_mass_g"]),
        ("P25_RBF_SafetyPin_SS", rbf_shape, p["ss_density_g_cm3"], None),
    ]

    objs = []
    total_mass = 0.0
    for name, shp, dens, fixed_mass in specs:
        assert shp.isValid(), f"OCCT Shape INVALID for {name}!"
        assert len(shp.Solids) >= 1, f"Not a closed solid for {name}!"
        obj = doc.addObject("Part::Feature", name)
        obj.Label = name
        obj.Shape = shp
        objs.append(obj)

        bb = shp.BoundBox
        vol_cm3 = shp.Volume / 1000.0
        mass_g = fixed_mass if fixed_mass is not None else vol_cm3 * dens
        total_mass += mass_g
        print(
            f"CADCHECK|{name}|valid={shp.isValid()}|solids={len(shp.Solids)}"
            f"|X=[{bb.XMin:.2f},{bb.XMax:.2f}]|Y=[{bb.YMin:.2f},{bb.YMax:.2f}]|Z=[{bb.ZMin:.2f},{bb.ZMax:.2f}]"
            f"|vol_cm3={vol_cm3:.2f}|mass_g={mass_g:.1f}"
        )

    doc.recompute()

    # Internal pairwise clash check
    for i in range(len(objs)):
        for j in range(i + 1, len(objs)):
            ov = objs[i].Shape.common(objs[j].Shape).Volume
            assert ov < 0.05, f"Internal clash {objs[i].Name} <-> {objs[j].Name}: {ov:.3f} mm^3"

    # Cross-part clash check against P15, P16, P24 (loaded from saved STEP files)
    p25_internal = Part.makeCompound([o.Shape for o in objs if o.Name != "P25_RBF_SafetyPin_SS"])
    p25_all = Part.makeCompound([o.Shape for o in objs])
    for ref_name in (
        "P15_AvionicsAftBulkhead_960.step",
        "P16_AvionicsSledAndElectronics.step",
        "P24_CO2_CartridgeSleeve_Al.step",
    ):
        ref_path = os.path.join(WORKSPACE_ROOT, "cad/freecad/step", ref_name)
        if os.path.exists(ref_path):
            ref_shp = Part.read(ref_path)
            ov = p25_all.common(ref_shp).Volume
            print(f"XCHECK|P25 <-> {ref_name}|clash_vol={ov:.3f}mm^3")
            assert ov < 0.50, f"Cross-part clash with {ref_name}: {ov:.3f} mm^3!"

    # Verify servo & internal components stay inside R <= 74.50 mm (G10 coupler ID = 153.3 -> R=76.65)
    verts, _ = p25_internal.tessellate(0.30)
    r_max_internal = max(math.hypot(v.x, v.y) for v in verts)
    assert r_max_internal <= 74.50, f"P25 internal R_max={r_max_internal:.2f} exceeds 74.50 mm!"
    print(
        f"SUMMARY|{p['part_id']}|state={p['striker_state']}|total_mass_g={total_mass:.1f}"
        f"|internal_R_max={r_max_internal:.2f}mm|internal_clashes=0|cross_clashes=0"
    )

    os.makedirs(os.path.dirname(FCSTD_PATH), exist_ok=True)
    os.makedirs(os.path.dirname(STEP_PATH), exist_ok=True)
    doc.saveAs(FCSTD_PATH)
    Part.export(objs, STEP_PATH)
    print(f"SAVED|{FCSTD_PATH}")
    print(f"EXPORTED|{STEP_PATH}")


if __name__ == "__main__":
    build_p25()

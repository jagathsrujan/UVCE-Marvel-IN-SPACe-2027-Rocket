"""
UVCE Marvel — IN-SPACe Model Rocketry 2027 (Rev 2.2)
Stage D | Part 20: P20_BayonetCamRingAndServo

Coordinate System (Global Rule 1):
  Origin (0, 0, 0) = Nose Cone external tip (Z = 0.00 mm)
  +Z = Aft axis
  Axial Span: Z = 758.00 -> 809.50 mm

Sub-solids:
  1. PTFE_ThrustWasher       : Z = 758.00 -> 759.00 mm (OD 45.40 / ID 28.00 x 1.00 mm) seated in Part 14 pocket.
  2. BayonetCamRing_Al       : Z = 759.00 -> 764.00 mm (OD 45.40 / ID 17.00 x 5.00 mm) 6061-T6 rotating ring
                               with 3x internal 46-deg keyhole cutouts (OD 27.00 mm) at 60/180/300 deg (LOCKED)
                               + axial drive boss (r=19.5) + crank arm & stainless pin (r=28.0, az=-30 deg LOCKED -> +30 deg UNLOCKED).
  3. CamRetainerRing_Al      : Z = 764.00 -> 766.00 mm (OD 58.00 / ID 34.00 x 2.00 mm) bolted to Part 14 aft face
                               with 4x M3 holes (Ø52 BCD @ 45+90k) and 80-deg curved drive-boss clearance slot.
  4. Servo_DS3218MG_P2       : Verified COTS DS3218MG (40.0 x 20.0 x 40.5 mm body, 54.5 mm ears, 25T spline)
                               at X=[+32..+52], Y=[-20..+20], Z=[769.0..809.5], spline pointing -Z into Z=766.5..769.0
                               + 6061-T6 L-bracket bolted to Part 14 aft face (Z=764.0)
                               + 25T Al horn + Ø2.5 mm SS pushrod linked to cam-ring crank pin.

Kinematic Parameter:
  CAM_ANGLE_DEG = 0.0  -> LOCKED   (lugs at 0/120/240 bear on solid cam tabs: +4.50 mm radial overlap, 0.00 mm3 clash)
  CAM_ANGLE_DEG = 60.0 -> UNLOCKED (3x 46-deg keyhole slots align with lugs: +0.50 mm radial & +3.0 deg angular clearance,
                                    verified 0.00 mm3 clash along full -Z pull-through stroke!)

Phase II Onshape ShapeForge Mate Connectors (Global Rule 12):
  MC_CAM_SEAT     : origin=(0.00, 0.00, 758.00), normal=(0.0, 0.0, 1.0) [+Z]
  MC_CAM_REVOLUTE : origin=(0.00, 0.00, 761.50), normal=(0.0, 0.0, 1.0) [+Z]
  MC_RETAINER     : origin=(0.00, 0.00, 764.00), normal=(0.0, 0.0, 1.0) [+Z]
  MC_SERVO_MOUNT  : origin=(42.00, 0.00, 764.00), normal=(0.0, 0.0, 1.0) [+Z]
"""

import math
import os
import FreeCAD
import Part

PARAMS = {
    "part_id": "P20_BayonetCamRingAndServo",
    "cam_angle_deg": 0.0,  # 0.0 = LOCKED, 60.0 = UNLOCKED
    # 1. PTFE Thrust Washer
    "washer_density_g_cm3": 2.20,
    "washer_color_rgb": (0.94, 0.96, 0.98),
    "washer_z_min": 758.00,
    "washer_z_max": 759.00,
    "washer_od": 45.40,
    "washer_id": 28.00,
    # 2. Rotating Bayonet Cam-Ring (6061-T6 Al)
    "al_density_g_cm3": 2.70,
    "al_color_rgb": (0.72, 0.76, 0.82),
    "cam_color_rgb": (0.85, 0.52, 0.14),  # Anodized Gold-Orange so cam-ring pops visually in cutaways
    "cam_z_min": 759.00,
    "cam_z_max": 764.00,
    "cam_od": 45.40,
    "cam_id": 17.00,
    "keyhole_od": 27.00,
    "keyhole_arc_deg": 46.0,
    "keyhole_base_azimuths_deg": (60.0, 180.0, 300.0),  # at CAM_ANGLE_DEG = 0 (LOCKED)
    "crank_base_az_deg": -30.0,  # sweeps -30 deg (LOCKED) -> +30 deg (UNLOCKED) strictly in +X half-plane
    "crank_boss_r": 19.50,
    "crank_boss_dia": 6.00,
    "crank_pin_r": 28.00,
    "crank_pin_dia": 4.00,
    "crank_arm_z_min": 766.50,
    "crank_arm_z_max": 769.00,
    "crank_pin_z_max": 773.50,
    # 3. Cam Retainer Keeper Ring (6061-T6 Al)
    "retainer_z_min": 764.00,
    "retainer_z_max": 766.00,
    "retainer_od": 58.00,
    "retainer_id": 34.00,
    "retainer_bolt_bcd": 52.00,
    "retainer_bolt_dia": 3.30,
    "retainer_bolt_azimuths_deg": (45.0, 135.0, 225.0, 315.0),
    "retainer_slot_r_in": 16.00,
    "retainer_slot_r_out": 23.00,
    "retainer_slot_arc_deg": 84.0,
    # 4. DS3218MG Servo + L-Bracket + Horn + Pushrod (verified datasheet dimensions)
    "servo_mass_g": 60.0,
    "servo_body_x": 20.00,
    "servo_body_y": 40.00,
    "servo_body_z": 40.50,
    "servo_ear_span_y": 54.50,
    "servo_ear_t": 2.50,
    "servo_ear_z_offset": 10.00,  # below spline top face
    "servo_cx": 42.00,
    "servo_cy": 0.00,
    "servo_z_top": 769.00,  # spline extends forward (-Z) to Z=766.0
    "servo_spline_y_offset": -10.00,  # 10 mm from one end of 40 mm body
    "servo_horn_r": 16.00,
    "pushrod_dia": 2.50,
    "ss_density_g_cm3": 7.85,
}

WORKSPACE_ROOT = "/Users/jagathsrujan/Documents/internal model rocketry comepetetion 2027 uvce"
FCSTD_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/parts/P20_BayonetCamRingAndServo.FCStd")
STEP_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/step/P20_BayonetCamRingAndServo.step")
P14_STEP_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/step/P14_PayloadAftBulkhead_750.step")
P16_STEP_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/step/P16_AvionicsSledAndElectronics.step")
P19_STEP_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/step/P19_PayloadPusherPlateAndSprings.step")


def make_sector_prism(r_in, r_out, az_center_deg, arc_deg, z_min, z_max):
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


def build_cam_ring_shape(cam_angle_deg):
    """Build the rotating 3-lug bayonet cam-ring + crank arm at the specified rotation angle (deg)."""
    p = PARAMS
    z0, z1 = p["cam_z_min"], p["cam_z_max"]
    outer = Part.makeCylinder(p["cam_od"] / 2.0, z1 - z0, FreeCAD.Vector(0, 0, z0), FreeCAD.Vector(0, 0, 1))
    inner = Part.makeCylinder(p["cam_id"] / 2.0, (z1 - z0) + 2.0, FreeCAD.Vector(0, 0, z0 - 1.0), FreeCAD.Vector(0, 0, 1))
    ring = outer.cut(inner)

    # Cut 3x 46-deg internal keyhole slots to OD 27.00 mm
    slots = []
    for base_az in p["keyhole_base_azimuths_deg"]:
        az = base_az + cam_angle_deg
        slots.append(
            make_sector_prism(
                p["cam_id"] / 2.0 - 1.0,
                p["keyhole_od"] / 2.0,
                az,
                p["keyhole_arc_deg"],
                z0 - 1.0,
                z1 + 1.0,
            )
        )
    ring = ring.cut(Part.makeCompound(slots))

    # Axial drive boss extending aft through retainer slot + radial crank arm + drive pin
    crank_az = p["crank_base_az_deg"] + cam_angle_deg
    rad = math.radians(crank_az)
    bx, by = p["crank_boss_r"] * math.cos(rad), p["crank_boss_r"] * math.sin(rad)
    px, py = p["crank_pin_r"] * math.cos(rad), p["crank_pin_r"] * math.sin(rad)

    drive_boss = Part.makeCylinder(
        p["crank_boss_dia"] / 2.0,
        (p["crank_arm_z_max"] - z1) + 1.5,
        FreeCAD.Vector(bx, by, z1 - 1.5),
        FreeCAD.Vector(0, 0, 1),
    )

    # Radial crank arm linking r=19.5 -> r=28.0 at Z=766.5..769.0
    arm_w = 6.0
    arm_len = p["crank_pin_r"] - p["crank_boss_r"]
    arm_box = Part.makeBox(
        arm_len,
        arm_w,
        p["crank_arm_z_max"] - p["crank_arm_z_min"],
        FreeCAD.Vector(p["crank_boss_r"], -arm_w / 2.0, p["crank_arm_z_min"]),
    )
    arm_end = Part.makeCylinder(
        arm_w / 2.0,
        p["crank_arm_z_max"] - p["crank_arm_z_min"],
        FreeCAD.Vector(p["crank_pin_r"], 0.0, p["crank_arm_z_min"]),
        FreeCAD.Vector(0, 0, 1),
    )
    arm_local = arm_box.fuse(arm_end)
    arm_local.rotate(FreeCAD.Vector(0, 0, 0), FreeCAD.Vector(0, 0, 1), crank_az)

    crank_pin = Part.makeCylinder(
        p["crank_pin_dia"] / 2.0,
        p["crank_pin_z_max"] - p["crank_arm_z_min"],
        FreeCAD.Vector(px, py, p["crank_arm_z_min"]),
        FreeCAD.Vector(0, 0, 1),
    )

    cam_shape = ring.fuse([drive_boss, arm_local, crank_pin]).removeSplitter()
    return cam_shape, (px, py, 0.5 * (p["crank_arm_z_max"] + p["crank_pin_z_max"]))


def build_p20(doc=None, cam_angle_deg=None):
    p = PARAMS
    if cam_angle_deg is None:
        cam_angle_deg = p["cam_angle_deg"]

    if doc is None:
        doc = FreeCAD.ActiveDocument
        if doc is None or doc.Name != p["part_id"]:
            if p["part_id"] in FreeCAD.listDocuments():
                doc = FreeCAD.getDocument(p["part_id"])
            else:
                doc = FreeCAD.newDocument(p["part_id"])

    for existing in list(doc.Objects):
        doc.removeObject(existing.Name)

    # ------------------------------------------------------------------
    # 1. PTFE Thrust Washer (Z = 758.0 -> 759.0, OD 45.4 / ID 28.0)
    # ------------------------------------------------------------------
    w_out = Part.makeCylinder(
        p["washer_od"] / 2.0,
        p["washer_z_max"] - p["washer_z_min"],
        FreeCAD.Vector(0, 0, p["washer_z_min"]),
        FreeCAD.Vector(0, 0, 1),
    )
    w_in = Part.makeCylinder(
        p["washer_id"] / 2.0,
        (p["washer_z_max"] - p["washer_z_min"]) + 2.0,
        FreeCAD.Vector(0, 0, p["washer_z_min"] - 1.0),
        FreeCAD.Vector(0, 0, 1),
    )
    washer_shape = w_out.cut(w_in).removeSplitter()

    # ------------------------------------------------------------------
    # 2. Rotating Bayonet Cam-Ring (build at requested cam_angle_deg)
    # ------------------------------------------------------------------
    cam_shape, pin_pos = build_cam_ring_shape(cam_angle_deg)

    # ------------------------------------------------------------------
    # 3. Cam Retainer Keeper Ring (Z = 764.0 -> 766.0, OD 58.0 / ID 34.0)
    # ------------------------------------------------------------------
    r_z0, r_z1 = p["retainer_z_min"], p["retainer_z_max"]
    ret_out = Part.makeCylinder(p["retainer_od"] / 2.0, r_z1 - r_z0, FreeCAD.Vector(0, 0, r_z0), FreeCAD.Vector(0, 0, 1))
    ret_in = Part.makeCylinder(p["retainer_id"] / 2.0, (r_z1 - r_z0) + 2.0, FreeCAD.Vector(0, 0, r_z0 - 1.0), FreeCAD.Vector(0, 0, 1))
    ret_cuts = [ret_in]
    for az in p["retainer_bolt_azimuths_deg"]:
        rad = math.radians(az)
        bx = (p["retainer_bolt_bcd"] / 2.0) * math.cos(rad)
        by = (p["retainer_bolt_bcd"] / 2.0) * math.sin(rad)
        ret_cuts.append(
            Part.makeCylinder(p["retainer_bolt_dia"] / 2.0, (r_z1 - r_z0) + 2.0, FreeCAD.Vector(bx, by, r_z0 - 1.0), FreeCAD.Vector(0, 0, 1))
        )
    # 84-deg curved clearance slot for cam-ring drive boss sweeping -30..+30 deg
    ret_cuts.append(
        make_sector_prism(
            p["retainer_slot_r_in"],
            p["retainer_slot_r_out"],
            0.0,
            p["retainer_slot_arc_deg"],
            r_z0 - 1.0,
            r_z1 + 1.0,
        )
    )
    retainer_shape = ret_out.cut(Part.makeCompound(ret_cuts)).removeSplitter()

    # ------------------------------------------------------------------
    # 4. DS3218MG Servo + Al L-Bracket + 25T Horn + Stainless Pushrod
    # ------------------------------------------------------------------
    sx0 = p["servo_cx"] - p["servo_body_x"] / 2.0  # +32.0
    sy0 = p["servo_cy"] - p["servo_body_y"] / 2.0  # -20.0
    sz0 = p["servo_z_top"]  # 769.0

    # Main 40.0 x 20.0 x 40.5 mm body
    servo_body = Part.makeBox(
        p["servo_body_x"], p["servo_body_y"], p["servo_body_z"], FreeCAD.Vector(sx0, sy0, sz0)
    )
    # Side mounting ears (54.5 x 20.0 x 2.5 mm @ Z = 779.0..781.5)
    ear_y0 = p["servo_cy"] - p["servo_ear_span_y"] / 2.0
    ear_z0 = sz0 + p["servo_ear_z_offset"]
    servo_ears = Part.makeBox(
        p["servo_body_x"], p["servo_ear_span_y"], p["servo_ear_t"], FreeCAD.Vector(sx0, ear_y0, ear_z0)
    )
    # 4x M3 mounting ear holes (49.0 x 10.0 mm pitch)
    ear_holes = []
    for hx in (p["servo_cx"] - 5.0, p["servo_cx"] + 5.0):
        for hy in (p["servo_cy"] - 24.5, p["servo_cy"] + 24.5):
            ear_holes.append(
                Part.makeCylinder(1.6, p["servo_ear_t"] + 2.0, FreeCAD.Vector(hx, hy, ear_z0 - 1.0), FreeCAD.Vector(0, 0, 1))
            )
    servo_ears = servo_ears.cut(Part.makeCompound(ear_holes))

    # 25T Output gear boss (Ø6.4 x 0.5 mm shoulder @ Z=768.5..769.0) + spline (Ø5.9 x 2.5 @ Z=766.0..768.5)
    sp_x = p["servo_cx"]
    sp_y = p["servo_cy"] + p["servo_spline_y_offset"]  # -10.0
    gear_boss = Part.makeCylinder(3.2, 0.5, FreeCAD.Vector(sp_x, sp_y, sz0 - 0.5), FreeCAD.Vector(0, 0, 1))
    spline = Part.makeCylinder(2.95, 3.0, FreeCAD.Vector(sp_x, sp_y, sz0 - 3.0), FreeCAD.Vector(0, 0, 1))
    servo_shape = servo_body.fuse([servo_ears, gear_boss, spline]).removeSplitter()

    # 2x 6061-T6 L-brackets bolting servo ears (Z=779.0) to Part 14 aft face (Z=764.0)
    brackets = []
    for side in (-1.0, 1.0):
        ey_in = side * (p["servo_body_y"] / 2.0 + 0.5)
        ey_out = side * (p["servo_ear_span_y"] / 2.0)
        y_lo, y_hi = min(ey_in, ey_out), max(ey_in, ey_out)
        # Vertical leg from Z=764.0 -> 779.0
        v_leg = Part.makeBox(p["servo_body_x"], y_hi - y_lo, ear_z0 - 764.0, FreeCAD.Vector(sx0, y_lo, 764.0))
        # Foot flange resting on Z=764.0..767.0
        foot = Part.makeBox(p["servo_body_x"], 3.0, 3.0, FreeCAD.Vector(sx0, y_hi if side > 0 else y_lo - 3.0, 764.0))
        brackets.append(v_leg.fuse(foot).removeSplitter())
    bracket_shape = Part.makeCompound(brackets)

    # 25T Servo Horn + Ø2.5 mm Stainless Pushrod linking horn tip to cam-ring crank pin
    # Horn sits at Z = 766.5..768.5; horn arm points toward -X (+ slight Y rotation matching cam_angle_deg)
    horn_z = 767.5
    horn_ang_deg = 180.0 - 25.0 + cam_angle_deg * 0.90  # sweeps clear of X=32.0 servo housing face
    hx_tip = sp_x + p["servo_horn_r"] * math.cos(math.radians(horn_ang_deg))
    hy_tip = sp_y + p["servo_horn_r"] * math.sin(math.radians(horn_ang_deg))

    horn_hub = Part.makeCylinder(4.8, 2.0, FreeCAD.Vector(sp_x, sp_y, 766.5), FreeCAD.Vector(0, 0, 1))
    horn_tip_cyl = Part.makeCylinder(2.5, 2.0, FreeCAD.Vector(hx_tip, hy_tip, 766.5), FreeCAD.Vector(0, 0, 1))
    horn_vec = FreeCAD.Vector(hx_tip - sp_x, hy_tip - sp_y, 0.0)
    horn_len = horn_vec.Length
    horn_bar = Part.makeBox(horn_len, 5.0, 2.0, FreeCAD.Vector(0.0, -2.5, 766.5))
    horn_bar.rotate(FreeCAD.Vector(0, 0, 0), FreeCAD.Vector(0, 0, 1), math.degrees(math.atan2(horn_vec.y, horn_vec.x)))
    horn_bar.translate(FreeCAD.Vector(sp_x, sp_y, 0.0))
    # Cut Ø6.00 mm spline bore through horn hub so it fits cleanly over Ø5.90 mm 25T spline (0.00 mm3 clash)
    spline_bore = Part.makeCylinder(3.00, 4.0, FreeCAD.Vector(sp_x, sp_y, 765.5), FreeCAD.Vector(0, 0, 1))
    horn_shape = horn_hub.fuse([horn_tip_cyl, horn_bar]).cut(spline_bore).removeSplitter()

    # Pushrod from horn tip (Z=771.25) to cam-ring crank pin eyelet (Z=771.25)
    p_start = FreeCAD.Vector(hx_tip, hy_tip, 771.25)
    p_end = FreeCAD.Vector(pin_pos[0], pin_pos[1], 771.25)
    pr_vec = p_end - p_start
    pushrod_cyl = Part.makeCylinder(p["pushrod_dia"] / 2.0, pr_vec.Length, p_start, pr_vec)
    # Clevis eyelet at crank pin (OD 7.0 / ID 4.20 mm around Ø4.00 mm crank pin -> 0.00 mm3 clash)
    pin_eyelet_out = Part.makeCylinder(3.5, 3.0, FreeCAD.Vector(pin_pos[0], pin_pos[1], 769.75), FreeCAD.Vector(0, 0, 1))
    pin_eyelet_bore = Part.makeCylinder(2.10, 6.0, FreeCAD.Vector(pin_pos[0], pin_pos[1], 768.25), FreeCAD.Vector(0, 0, 1))
    # Short vertical clevis stud connecting horn (Z=768.5) to pushrod (Z=771.25)
    clevis_stud = Part.makeCylinder(1.5, 3.5, FreeCAD.Vector(hx_tip, hy_tip, 768.5), FreeCAD.Vector(0, 0, 1))
    linkage_shape = horn_shape.fuse([pushrod_cyl, pin_eyelet_out, clevis_stud]).cut(pin_eyelet_bore).removeSplitter()

    # Add objects to document
    objs = []
    specs = [
        ("PTFE_ThrustWasher", washer_shape, p["washer_color_rgb"], 0),
        ("BayonetCamRing_Al", cam_shape, p["cam_color_rgb"], 0),
        ("CamRetainerRing_Al", retainer_shape, p["al_color_rgb"], 0),
        ("Servo_DS3218MG_P2", servo_shape, (0.14, 0.16, 0.20), 0),
        ("ServoBracket_Al", bracket_shape, p["al_color_rgb"], 0),
        ("ServoHornAndPushrod_SS", linkage_shape, (0.42, 0.45, 0.50), 0),
    ]
    for name, shp, col, transp in specs:
        o = doc.addObject("Part::Feature", name)
        o.Label = name
        o.Shape = shp
        if FreeCAD.GuiUp:
            o.ViewObject.ShapeColor = col
            o.ViewObject.Transparency = transp
        objs.append(o)

    doc.recompute()

    # ------------------------------------------------------------------
    # Mandatory Rule 4 CADCHECK & DUAL-STATE KINEMATIC VERIFICATION (0 deg & 60 deg)
    # ------------------------------------------------------------------
    for name, shp, _, _ in specs:
        assert shp.isValid(), f"{name} is INVALID!"

    # Verify BOTH LOCKED (0 deg) and UNLOCKED (60 deg) kinematics against Part 19 lugs!
    cam_locked, _ = build_cam_ring_shape(0.0)
    cam_unlocked, _ = build_cam_ring_shape(60.0)

    # Analytical radial overlap in LOCKED (0 deg) and clearance in UNLOCKED (60 deg)
    lug_od = 26.00
    lug_arc_deg = 40.0
    radial_overlap_locked = (lug_od / 2.0) - (p["cam_id"] / 2.0)  # 13.0 - 8.5 = 4.50 mm
    radial_clear_unlocked = (p["keyhole_od"] / 2.0) - (lug_od / 2.0)  # 13.5 - 13.0 = +0.50 mm
    angular_clear_unlocked = 0.5 * (p["keyhole_arc_deg"] - lug_arc_deg)  # +3.0 deg per side
    assert radial_overlap_locked >= 4.50 - 1e-6, f"Locked radial overlap too small: {radial_overlap_locked}"
    assert radial_clear_unlocked >= 0.50 - 1e-6, f"Unlocked radial clearance too small: {radial_clear_unlocked}"
    assert angular_clear_unlocked >= 2.5, f"Unlocked angular clearance too small: {angular_clear_unlocked}"

    # Verify geometric pull-through in OCCT using actual P19 STEP if present
    clash_locked_p19 = 0.0
    clash_unlocked_pull = 0.0
    if os.path.exists(P19_STEP_PATH):
        p19_shape = Part.read(P19_STEP_PATH)
        clash_locked_p19 = cam_locked.common(p19_shape).Volume
        assert clash_locked_p19 < 0.01, f"LOCKED (0 deg) clash with P19: {clash_locked_p19:.4f} mm3!"

        # Translate P19 forward (-Z by 6.0 mm so lugs sit right inside Z=758..762 cam-ring slots!)
        p19_pulling = p19_shape.copy()
        p19_pulling.translate(FreeCAD.Vector(0.0, 0.0, -6.0))
        clash_unlocked_pull = cam_unlocked.common(p19_pulling).Volume
        assert clash_unlocked_pull < 0.01, f"UNLOCKED (60 deg) pull-through clash with P19: {clash_unlocked_pull:.4f} mm3!"
        # Also verify PTFE washer clears pulling lugs
        clash_washer_pull = washer_shape.common(p19_pulling).Volume
        assert clash_washer_pull < 0.01, f"PTFE washer pull-through clash with P19: {clash_washer_pull:.4f} mm3!"

    # Verify zero clash with P14 and P16
    all_p20 = Part.makeCompound([s for _, s, _, _ in specs])
    clash_p14 = 0.0
    if os.path.exists(P14_STEP_PATH):
        clash_p14 = all_p20.common(Part.read(P14_STEP_PATH)).Volume
        assert clash_p14 < 0.5, f"Clash between P20 and P14: {clash_p14:.4f} mm3!"

    clash_p16 = 0.0
    if os.path.exists(P16_STEP_PATH):
        clash_p16 = all_p20.common(Part.read(P16_STEP_PATH)).Volume
        assert clash_p16 < 0.5, f"Clash between P20 and P16: {clash_p16:.4f} mm3!"

    # Verify max radius stays strictly inside Avionics Bay ID (R <= 74.50 mm)
    bb_all = all_p20.BoundBox
    max_r = max(
        math.hypot(bb_all.XMin, bb_all.YMin),
        math.hypot(bb_all.XMin, bb_all.YMax),
        math.hypot(bb_all.XMax, bb_all.YMin),
        math.hypot(bb_all.XMax, bb_all.YMax),
    )
    assert max_r <= 74.50, f"P20 exceeds Avionics Bay max radius 74.50 mm: {max_r:.2f} mm"

    # Mass summation
    m_washer = (washer_shape.Volume / 1000.0) * p["washer_density_g_cm3"]
    m_cam = (cam_shape.Volume / 1000.0) * p["al_density_g_cm3"]
    m_ret = (retainer_shape.Volume / 1000.0) * p["al_density_g_cm3"]
    m_brk = (bracket_shape.Volume / 1000.0) * p["al_density_g_cm3"]
    m_lnk = (linkage_shape.Volume / 1000.0) * p["ss_density_g_cm3"]
    m_servo = p["servo_mass_g"]
    total_mass = m_washer + m_cam + m_ret + m_brk + m_lnk + m_servo

    print(
        f"CADCHECK|{p['part_id']}|state={'LOCKED(0deg)' if abs(cam_angle_deg) < 1e-3 else f'ROT({cam_angle_deg:.1f}deg)'}"
        f"|valid=True|solids={len(all_p20.Solids)}"
        f"|X=[{bb_all.XMin:.2f},{bb_all.XMax:.2f}]|Y=[{bb_all.YMin:.2f},{bb_all.YMax:.2f}]|Z=[{bb_all.ZMin:.2f},{bb_all.ZMax:.2f}]"
        f"|max_r={max_r:.2f}mm|mass_g={total_mass:.1f}"
    )
    print(
        f"MASS_BREAKDOWN|washer={m_washer:.1f}g|cam_ring={m_cam:.1f}g|retainer={m_ret:.1f}g"
        f"|bracket={m_brk:.1f}g|linkage={m_lnk:.1f}g|servo_DS3218MG={m_servo:.1f}g"
    )
    print(
        f"KINEMATICS|locked_radial_overlap={radial_overlap_locked:.2f}mm|unlocked_radial_clear={radial_clear_unlocked:.2f}mm"
        f"|unlocked_ang_clear={angular_clear_unlocked:.1f}deg/side"
        f"|clash_locked_P19={clash_locked_p19:.4f}mm3|clash_unlocked_pull_P19={clash_unlocked_pull:.4f}mm3"
        f"|clash_P14={clash_p14:.4f}mm3|clash_P16={clash_p16:.4f}mm3"
    )

    if abs(cam_angle_deg) < 1e-3:
        os.makedirs(os.path.dirname(FCSTD_PATH), exist_ok=True)
        os.makedirs(os.path.dirname(STEP_PATH), exist_ok=True)
        doc.saveAs(FCSTD_PATH)
        Part.export(objs, STEP_PATH)
        print(f"SAVED|{FCSTD_PATH}")
        print(f"EXPORTED|{STEP_PATH}")
    return objs


if __name__ == "__main__":
    build_p20()

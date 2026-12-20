"""
UVCE Marvel — IN-SPACe Model Rocketry 2027 (Rev 2.2)
Stage E | Part 23: P23_NoseServoBellcrankLatch

Coordinate System (Global Rule 1):
  Origin (0, 0, 0) = Nose Cone external tip (Z = 0.00 mm)
  +Z = Aft axis:
    Z = 215.00 -> 255.50 mm : DS3218MG 20 kg*cm Servo + 2x Al Mounting Standoffs on P22 Y-bridge
                              (Housing 40.0 x 20.0 x 40.5 mm, ears 54.5 mm, 49x10 mm M3 holes, spline @ (0,0))
    Z = 255.50 -> 278.50 mm : Spline Hub Extension + Double-Ended 24 mm (+/-12 mm) 6061-T6 Al Bellcrank @ Z=275.00
    Z = 275.00 mm Plane     : 2x Stainless Pushrods (L=44.00 mm) + 2x Flanged PTFE-Bronze Bushings (r=58.2->76.18)
                              + 2x Ø4.00 x 26.0 mm SS304 Latch Pins (90/270 deg)
    Parameterized LATCH_STATE:
      "LOCKED"    : horn_angle = 0.0 deg  -> pin tips @ r = 82.00 mm (engages P04 shoulder & P02 PVC wall)
      "RETRACTED" : horn_angle = 78.3 deg -> pin tips @ r = 71.00 mm (+7.50 mm clear of 78.50 mm PVC ID)
    Axial Clearance to CAN-7-USAT (Z=315.00 mm): Z_max = 280.00 mm -> +35.00 mm clearance (>= 25 mm req!)

Phase II Onshape ShapeForge Mate Connectors (Global Rule 12):
  MC_SERVO_BASE  : origin=(0.00, 0.00, 215.00),  normal=(0.0, 0.0, 1.0) [+Z]
  MC_PIN_PLANE   : origin=(0.00, 0.00, 275.00),  normal=(0.0, 0.0, 1.0) [+Z]
  MC_PIN_90      : origin=(0.00, 76.20, 275.00), normal=(0.0, 1.0, 0.0) [+Y / 90 deg]
  MC_PIN_270     : origin=(0.00, -76.20, 275.00), normal=(0.0, -1.0, 0.0) [-Y / 270 deg]
"""

import math
import os
import FreeCAD
import Part

PARAMS = {
    "part_id": "P23_NoseServoBellcrankLatch",
    "latch_state": "LOCKED",  # "LOCKED" (r_tip=82.00 mm) or "RETRACTED" (r_tip=71.00 mm)
    # 1. DS3218MG Servo (verified datasheet: 40.0 x 20.0 x 40.5 mm, ears 54.5 mm, 49x10 mm M3 holes)
    "servo_z_base": 215.00,
    "servo_w_x": 20.00,
    "servo_l_y": 40.00,
    "servo_h_z": 40.50,             # Z = 215.00 -> 255.50 mm
    "servo_y_center": -10.00,       # places 25T spline (offset 10 mm from +Y end) dead-center at (0, 0)
    "servo_ear_span_y": 54.50,
    "servo_ear_z_min": 242.50,
    "servo_ear_thk": 3.00,
    "servo_hole_dia": 3.20,
    "servo_hole_xs": (-5.00, 5.00),
    "servo_hole_ys": (-34.50, 14.50),
    # 2. Spline Hub & Double-Ended Al Bellcrank @ Z = 275.00 mm
    "pin_plane_z": 275.00,
    "horn_arm_r": 12.00,            # 24.0 mm double-ended bellcrank
    "horn_thk": 5.00,               # Z = 272.50 -> 277.50 mm
    "horn_width": 9.00,
    "horn_hub_od": 12.00,
    "horn_clevis_pin_dia": 2.50,
    # 3. Dual Pushrods & SS304 Latch Pins (90 & 270 deg @ Z = 275.00 mm)
    "pin_dia": 4.00,
    "pin_len": 26.00,
    "pin_taper_len": 2.50,
    "pin_tip_r_locked": 82.00,      # engages P04 (76.2-78.2) & P02 (78.5-82.5)
    "pin_tip_r_retracted": 71.00,   # clears 78.50 mm PVC ID by 7.50 mm
    "pushrod_dia": 2.50,
    # 4. Flanged PTFE-Bronze Bushings (bonded flush inside P04 R_i = 76.20 mm shoulder)
    "bushing_od": 10.00,
    "bushing_id": 4.08,             # +0.04 mm radial slip fit on Ø4.00 mm pin
    "bushing_flange_od": 14.00,
    "bushing_flange_thk": 2.50,
    "bushing_r_in": 58.20,
    "bushing_r_out_trim": 76.16,    # conformal cylindrical trim clearing P04 R_i = 76.20 mm
    # Densities & Colors (Section 3.4)
    "al_density_g_cm3": 2.70,
    "ss_density_g_cm3": 7.85,
    "bronze_density_g_cm3": 8.40,
    "servo_fixed_mass_g": 60.0,
    "servo_color_rgb": (0.14, 0.16, 0.20),
    "al_color_rgb": (0.72, 0.76, 0.82),
    "ss_color_rgb": (0.42, 0.45, 0.50),
    "bronze_color_rgb": (0.76, 0.54, 0.22),
}

WORKSPACE_ROOT = "/Users/jagathsrujan/Documents/internal model rocketry comepetetion 2027 uvce"
FCSTD_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/parts/P23_NoseServoBellcrankLatch.FCStd")
STEP_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/step/P23_NoseServoBellcrankLatch.step")


def solve_horn_angle_deg(r_tip_target: float, p: dict) -> float:
    """Solve slider-crank horn angle (deg from Y axis) for exact target pin tip radius."""
    r_horn = p["horn_arm_r"]
    y_inner_locked = p["pin_tip_r_locked"] - p["pin_len"]
    l_rod = y_inner_locked - r_horn  # 56.0 - 12.0 = 44.00 mm
    y_inner_target = r_tip_target - p["pin_len"]
    if abs(y_inner_target - y_inner_locked) < 1e-6:
        return 0.0
    lo, hi = 0.0, 90.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        rad = math.radians(mid)
        xc = r_horn * math.sin(rad)
        yc = r_horn * math.cos(rad)
        y_in = yc + math.sqrt(l_rod**2 - xc**2)
        if y_in > y_inner_target:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def compute_kinematics(state: str, p: dict):
    r_horn = p["horn_arm_r"]
    y_inner_locked = p["pin_tip_r_locked"] - p["pin_len"]
    l_rod = y_inner_locked - r_horn
    r_tip = p["pin_tip_r_locked"] if state == "LOCKED" else p["pin_tip_r_retracted"]
    ang_deg = solve_horn_angle_deg(r_tip, p)
    rad = math.radians(ang_deg)
    xc = r_horn * math.sin(rad)
    yc = r_horn * math.cos(rad)
    y_inner = yc + math.sqrt(l_rod**2 - xc**2)
    return ang_deg, xc, yc, y_inner, y_inner + p["pin_len"], l_rod


def _build_servo_and_standoffs(p: dict):
    z0 = p["servo_z_base"]
    wx = p["servo_w_x"]
    ly = p["servo_l_y"]
    hz = p["servo_h_z"]
    yc = p["servo_y_center"]

    # DS3218MG housing body
    body = Part.makeBox(wx, ly, hz, FreeCAD.Vector(-wx / 2.0, yc - ly / 2.0, z0))
    # Mounting ears (54.5 mm overall along Y)
    ey = p["servo_ear_span_y"]
    ears = Part.makeBox(
        wx, ey, p["servo_ear_thk"],
        FreeCAD.Vector(-wx / 2.0, yc - ey / 2.0, p["servo_ear_z_min"]),
    )
    # Output gear boss + 25T spline shaft centered at (0, 0)
    boss = Part.makeCylinder(6.0, 4.5, FreeCAD.Vector(0.0, 0.0, z0 + hz))
    servo = body.fuse([ears, boss])

    # Cut 4x M3 mounting holes in ears
    hole_cuts = []
    for hx in p["servo_hole_xs"]:
        for hy in p["servo_hole_ys"]:
            hole_cuts.append(
                Part.makeCylinder(p["servo_hole_dia"] / 2.0, 40.0, FreeCAD.Vector(hx, hy, z0 - 2.0))
            )
    servo = servo.cut(hole_cuts).removeSplitter()

    # 2x 6061-T6 Al mounting standoffs bolting servo ears directly to P22 bridge @ Z=215.00
    st_h = p["servo_ear_z_min"] - z0
    st_len_y = (ey - ly) / 2.0  # 7.25 mm each side
    st1 = Part.makeBox(wx, st_len_y, st_h, FreeCAD.Vector(-wx / 2.0, yc - ey / 2.0, z0))
    st2 = Part.makeBox(wx, st_len_y, st_h, FreeCAD.Vector(-wx / 2.0, yc + ly / 2.0, z0))
    standoffs = st1.fuse(st2).cut(hole_cuts).removeSplitter()
    return servo, standoffs


def _build_bellcrank(p: dict, ang_deg: float) -> Part.Shape:
    zp = p["pin_plane_z"]
    z_boss_top = p["servo_z_base"] + p["servo_h_z"] + 4.5  # 260.00 mm
    t_horn = p["horn_thk"]
    r_arm = p["horn_arm_r"]
    w_arm = p["horn_width"]

    # Spline coupler shaft extending from servo gear boss (Z=260) to bellcrank (Z=272.5)
    hub_ext = Part.makeCylinder(
        p["horn_hub_od"] / 2.0,
        (zp + t_horn / 2.0) - z_boss_top,
        FreeCAD.Vector(0.0, 0.0, z_boss_top),
    )
    # Retention screw cap at Z = 277.5 -> 280.0 mm
    cap = Part.makeCylinder(3.0, 2.5, FreeCAD.Vector(0.0, 0.0, zp + t_horn / 2.0))

    # Double-ended bellcrank horn (+/-12 mm arm, rounded ends)
    z_h0 = zp - t_horn / 2.0
    bar = Part.makeBox(w_arm, 2.0 * r_arm, t_horn, FreeCAD.Vector(-w_arm / 2.0, -r_arm, z_h0))
    end1 = Part.makeCylinder(w_arm / 2.0, t_horn, FreeCAD.Vector(0.0, r_arm, z_h0))
    end2 = Part.makeCylinder(w_arm / 2.0, t_horn, FreeCAD.Vector(0.0, -r_arm, z_h0))
    horn = bar.fuse([end1, end2, hub_ext, cap]).removeSplitter()

    if abs(ang_deg) > 1e-6:
        # Rotate clockwise around +Z so (+Y) arm moves to (+xc, +yc)
        horn.rotate(FreeCAD.Vector(0, 0, 0), FreeCAD.Vector(0, 0, 1), -ang_deg)
    return horn


def _build_pushrods(p: dict, xc: float, yc: float, y_inner: float) -> Part.Shape:
    zp = p["pin_plane_z"]
    r = p["pushrod_dia"] / 2.0
    # Offset pushrods slightly aft of horn centerline? No, place right in Z=275.00 plane from clevis to pin inner end
    rods = []
    for sign in (+1.0, -1.0):
        p1 = FreeCAD.Vector(sign * xc, sign * yc, zp)
        p2 = FreeCAD.Vector(0.0, sign * y_inner, zp)
        vec = p2.sub(p1)
        cyl = Part.makeCylinder(r, vec.Length, p1, vec)
        # Clevis spherical joints at both ends for clean visual look
        s1 = Part.makeSphere(r * 1.15, p1)
        s2 = Part.makeSphere(r * 1.15, p2)
        rods.append(cyl.fuse([s1, s2]))
    return Part.Compound(rods)


def _build_latch_pins(p: dict, y_inner: float) -> Part.Shape:
    zp = p["pin_plane_z"]
    r = p["pin_dia"] / 2.0
    l_cyl = p["pin_len"] - p["pin_taper_len"]
    l_tap = p["pin_taper_len"]

    pins = []
    for sign in (+1.0, -1.0):
        # Straight Ø4.00 mm shaft + 30 deg tapered tip
        p_start = FreeCAD.Vector(0.0, sign * y_inner, zp)
        dir_v = FreeCAD.Vector(0.0, sign, 0.0)
        shaft = Part.makeCylinder(r, l_cyl, p_start, dir_v)
        p_tap = FreeCAD.Vector(0.0, sign * (y_inner + l_cyl), zp)
        tip = Part.makeCone(r, 0.60, l_tap, p_tap, dir_v)
        pins.append(shaft.fuse(tip).removeSplitter())
    return Part.Compound(pins)


def _build_bronze_bushings(p: dict) -> Part.Shape:
    zp = p["pin_plane_z"]
    ro = p["bushing_od"] / 2.0
    ri = p["bushing_id"] / 2.0
    rf = p["bushing_flange_od"] / 2.0
    r_in = p["bushing_r_in"]
    r_trim = p["bushing_r_out_trim"]

    # Conformal outer bounding cylinder (R = 76.16 mm) so bushing outer ends match P04 inner shoulder curve!
    trim_cyl = Part.makeCylinder(r_trim, 60.0, FreeCAD.Vector(0.0, 0.0, zp - 30.0))

    bushings = []
    for sign in (+1.0, -1.0):
        dir_v = FreeCAD.Vector(0.0, sign, 0.0)
        barrel = Part.makeCylinder(ro, 20.0, FreeCAD.Vector(0.0, sign * r_in, zp), dir_v)
        flange = Part.makeCylinder(
            rf, p["bushing_flange_thk"],
            FreeCAD.Vector(0.0, sign * (r_trim - p["bushing_flange_thk"] - 0.5), zp),
            dir_v,
        )
        bore = Part.makeCylinder(ri, 24.0, FreeCAD.Vector(0.0, sign * (r_in - 2.0), zp), dir_v)
        b = barrel.fuse(flange).common(trim_cyl).cut(bore).removeSplitter()
        bushings.append(b)
    return Part.Compound(bushings)


def build_p23(doc=None, state=None):
    p = PARAMS
    latch_state = state or p["latch_state"]
    if doc is None:
        doc = FreeCAD.ActiveDocument
        if doc is None or doc.Name != p["part_id"]:
            doc = FreeCAD.newDocument(p["part_id"])

    for existing in list(doc.Objects):
        doc.removeObject(existing.Name)

    # Verify BOTH kinematic states analytically first!
    for st in ("LOCKED", "RETRACTED"):
        ang, xc, yc, y_in, r_tip, l_rod = compute_kinematics(st, p)
        pvc_clear = 78.50 - r_tip
        print(
            f"KINEMATICS|{st}|horn_deg={ang:.2f}|clevis=({xc:.2f},{yc:.2f})"
            f"|L_rod={l_rod:.2f}|pin_inner={y_in:.2f}|pin_tip={r_tip:.2f}|vs_PVC_ID={pvc_clear:+.2f}"
        )
        if st == "LOCKED":
            assert abs(r_tip - 82.00) < 0.05, f"LOCKED tip mismatch: {r_tip}"
        else:
            assert abs(r_tip - 71.00) < 0.05, f"RETRACTED tip mismatch: {r_tip}"
            assert pvc_clear >= 7.45, f"RETRACTED clearance to PVC ID < 7.5 mm: {pvc_clear}"

    ang_deg, xc, yc, y_inner, r_tip, _ = compute_kinematics(latch_state, p)

    servo_shape, standoffs_shape = _build_servo_and_standoffs(p)
    bellcrank_shape = _build_bellcrank(p, ang_deg)
    pushrods_shape = _build_pushrods(p, xc, yc, y_inner)
    pins_shape = _build_latch_pins(p, y_inner)
    bushings_shape = _build_bronze_bushings(p)

    o_servo = doc.addObject("Part::Feature", "Servo_DS3218MG_P1")
    o_servo.Shape = servo_shape
    o_standoffs = doc.addObject("Part::Feature", "ServoStandoffs_2x_Al")
    o_standoffs.Shape = standoffs_shape
    o_bell = doc.addObject("Part::Feature", "BellcrankHorn_24mm_Al")
    o_bell.Shape = bellcrank_shape
    o_rods = doc.addObject("Part::Feature", "LatchPushrods_2x_SS")
    o_rods.Shape = pushrods_shape
    o_pins = doc.addObject("Part::Feature", "LatchPins_2x_SS304")
    o_pins.Shape = pins_shape
    o_bush = doc.addObject("Part::Feature", "LatchPinGuides_2x_Bronze")
    o_bush.Shape = bushings_shape

    doc.recompute()

    if FreeCAD.GuiUp:
        o_servo.ViewObject.ShapeColor = p["servo_color_rgb"]
        o_standoffs.ViewObject.ShapeColor = p["al_color_rgb"]
        o_bell.ViewObject.ShapeColor = p["al_color_rgb"]
        o_rods.ViewObject.ShapeColor = p["ss_color_rgb"]
        o_pins.ViewObject.ShapeColor = p["ss_color_rgb"]
        o_bush.ViewObject.ShapeColor = p["bronze_color_rgb"]

    specs = [
        ("Servo_DS3218MG_P1", servo_shape, None),
        ("ServoStandoffs_2x_Al", standoffs_shape, p["al_density_g_cm3"]),
        ("BellcrankHorn_24mm_Al", bellcrank_shape, p["al_density_g_cm3"]),
        ("LatchPushrods_2x_SS", pushrods_shape, p["ss_density_g_cm3"]),
        ("LatchPins_2x_SS304", pins_shape, p["ss_density_g_cm3"]),
        ("LatchPinGuides_2x_Bronze", bushings_shape, p["bronze_density_g_cm3"]),
    ]
    z_max_all = 0.0
    total_mass = 0.0
    for name, shp, rho in specs:
        assert shp.isValid(), f"{name}: OCCT Shape INVALID!"
        assert len(shp.Solids) >= 1, f"{name}: Not a closed solid!"
        bb = shp.BoundBox
        z_max_all = max(z_max_all, bb.ZMax)
        vol_cm3 = shp.Volume / 1000.0
        mass_g = vol_cm3 * rho if rho is not None else p["servo_fixed_mass_g"]
        total_mass += mass_g
        print(
            f"CADCHECK|{name}|valid={shp.isValid()}|solids={len(shp.Solids)}"
            f"|X=[{bb.XMin:.2f},{bb.XMax:.2f}]|Y=[{bb.YMin:.2f},{bb.YMax:.2f}]|Z=[{bb.ZMin:.2f},{bb.ZMax:.2f}]"
            f"|vol_cm3={vol_cm3:.2f}|mass_g={mass_g:.1f}"
        )

    cansat_gap = 315.00 - z_max_all
    assert cansat_gap >= 25.0, f"Axial gap ahead of CAN-7-USAT < 25 mm: {cansat_gap:.2f}"
    print(f"P23_CLEARANCE|state={latch_state}|Z_max={z_max_all:.2f}|gap_to_CanSat_315={cansat_gap:.2f}|total_mass_g={total_mass:.1f}")

    # Clash check against P02, P04, P17, P21, P22
    ref_parts = [
        ("P02", "cad/freecad/parts/P02_UpperBodyTube_PVC.FCStd"),
        ("P04", "cad/freecad/parts/P04_NoseCone_Fiberglass.FCStd"),
        ("P17", "cad/freecad/parts/P17_CanSat_Payload_Envelope.FCStd"),
        ("P21", "cad/freecad/parts/P21_NoseBallastAndDragChute.FCStd"),
        ("P22", "cad/freecad/parts/P22_NoseRimSpringPack.FCStd"),
    ]
    for label, rel in ref_parts:
        path = os.path.join(WORKSPACE_ROOT, rel)
        if os.path.exists(path):
            was_open = os.path.splitext(os.path.basename(path))[0] in FreeCAD.listDocuments()
            ref_doc = FreeCAD.getDocument(os.path.splitext(os.path.basename(path))[0]) if was_open else FreeCAD.openDocument(path)
            ref_shapes = [o.Shape for o in ref_doc.Objects if hasattr(o, "Shape") and not o.Shape.isNull()]
            max_part_clash = 0.0
            for name, shp, _ in specs:
                for rs in ref_shapes:
                    cv = shp.common(rs).Volume
                    if cv > max_part_clash:
                        max_part_clash = cv
            print(f"CLASH_VS_{label}|max_vol_mm3={max_part_clash:.4f}")
            assert max_part_clash <= 0.05, f"CLASH between P23 and {label}: {max_part_clash:.4f} mm^3!"
            if not was_open:
                FreeCAD.closeDocument(ref_doc.Name)
            FreeCAD.setActiveDocument(doc.Name)

    os.makedirs(os.path.dirname(FCSTD_PATH), exist_ok=True)
    os.makedirs(os.path.dirname(STEP_PATH), exist_ok=True)
    doc.saveAs(FCSTD_PATH)
    import Import
    objs = [o_servo, o_standoffs, o_bell, o_rods, o_pins, o_bush]
    Import.export(objs, STEP_PATH)
    print(f"SAVED|fcstd={FCSTD_PATH}|step={STEP_PATH}")
    return objs


if __name__ == "__main__":
    build_p23()

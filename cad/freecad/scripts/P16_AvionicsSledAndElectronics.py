"""
UVCE Marvel — IN-SPACe Model Rocketry 2027 (Rev 2.2)
Stage C | Part 16: P16_AvionicsSledAndElectronics (Photorealistic Reference-Matched Detail)

Modeled directly from verified hardware reference images in `cad/references/avionics/`:
  - Sled & Dual All-Thread Architecture : avbay_loc_ebay.jpg, avbay_mrg_dual_rods.jpg, avbay_additive_76mm_dual.jpg
  - Primary Flight Computer (+X)        : altimeter_telemetrum_th.jpg (green FR4 PCB, brass hex standoffs,
                                          tan/silver 1575R-C ceramic GPS patch, black piezo buzzer, green 6-pos
                                          screw terminal block + silver screws, white JST-PH, micro-USB, RF wire)
  - Backup Redundant Altimeter (-X)     : altimeter_stratologgercf.webp (PerfectFlite red FR4 PCB, 2x blue 4-pos
                                          screw terminal blocks, black axial capacitor, black WT-1205 buzzer,
                                          white 3-pin & 4-pin JST headers, tactile PROG pushbutton)
  - 2x 2S 1500mAh LiPo Packs & Leads    : lipo_cnhl_2s_xt30.jpg, lipo_wikimedia.jpg, connector_xt30_amass.jpg,
                                          connector_jst_xh_2s.jpg (chamfered pouch cells, white folded end-tape,
                                          Velcro straps, red/black silicone leads, yellow D-keyed Amass XT30 w/
                                          gold bullets, 3-wire JST-XH white balance plug)
  - 6V 5A UBEC (+X)                     : ubec_hobbywing_5a.jpg, ubec_hobbywing_3a_5a.jpg (matte-black heat-shrink
                                          body, input jumper shroud + blue voltage cap, red/black leads, green
                                          toroidal ferrite choke wound with output turns)
  - 4-Pos Barrier Terminal Strip (+X)   : terminal_block_tb1504.jpg (black phenolic barrier block, 5 divider fins,
                                          8x silver pan-head clamp screws, translucent snap-on cover)
  - Rotary Arming Switch (-X @ Z=825)   : avbay_additive_76mm_dual.jpg (Schurter black slotted rotary dial,
                                          copper rear solder tabs, twin-ribbed CNC Al bracket + 4x M3 SHCS,
                                          red/black arming harness leads)

Coordinate System (Global Rule 1):
  Origin (0, 0, 0) = Nose Cone external tip (Z = 0.00 mm), +Z = Aft axis.
  All components verified strictly inside R <= 74.50 mm (>= 2.15 mm radial clearance to 153.30 mm G10 Coupler ID).

Phase II Onshape ShapeForge Mate Connectors (Global Rule 12):
  MC_SLED_CENTER    : origin=(0.00, 0.00, 856.00), normal=(0.0, 0.0, 1.0) [+Z]
  MC_RAIL_POS_Y     : origin=(0.00, 65.00, 750.00), normal=(0.0, 0.0, 1.0) [+Z]
  MC_RAIL_NEG_Y     : origin=(0.00, -65.00, 750.00), normal=(0.0, 0.0, 1.0) [+Z]
  MC_ARMING_SWITCH  : origin=(-74.00, 0.00, 825.00), normal=(-1.0, 0.0, 0.0) [-X / 180 deg]
"""

import math
import os
import FreeCAD
import Part

# Photorealistic material RGB palette
COL = {
    "ss": (0.46, 0.49, 0.54),
    "al": (0.74, 0.78, 0.84),
    "brass": (0.82, 0.68, 0.24),
    "copper": (0.80, 0.44, 0.22),
    "silver": (0.86, 0.88, 0.91),
    "g10": (0.86, 0.70, 0.26),
    "pcb_green": (0.09, 0.42, 0.18),
    "term_green": (0.22, 0.64, 0.24),
    "pcb_red": (0.76, 0.14, 0.10),
    "term_blue": (0.10, 0.36, 0.78),
    "ceramic_tan": (0.72, 0.56, 0.44),
    "ceramic_white": (0.90, 0.90, 0.88),
    "matte_black": (0.12, 0.13, 0.15),
    "dark_gray": (0.22, 0.23, 0.26),
    "white_plastic": (0.94, 0.94, 0.92),
    "lipo_charcoal": (0.16, 0.17, 0.20),
    "lipo_blue": (0.10, 0.32, 0.72),
    "lipo_red_accent": (0.84, 0.16, 0.24),
    "xt30_yellow": (0.96, 0.74, 0.10),
    "gold_pin": (0.92, 0.76, 0.22),
    "wire_red": (0.84, 0.14, 0.14),
    "wire_black": (0.10, 0.10, 0.12),
    "wire_white": (0.92, 0.92, 0.94),
    "ferrite_green": (0.10, 0.58, 0.28),
    "jumper_blue": (0.14, 0.48, 0.92),
    "clear_cover": (0.82, 0.88, 0.94),
}

PARAMS = {
    "part_id": "P16_AvionicsSledAndElectronics",
    "coupler_id_r": 76.65,
    "max_allowed_r": 74.50,
    # 2x M6 Threaded Sled Rails (SS304, 7.85 g/cm^3)
    "rail_y": 65.00,
    "rail_dia": 6.00,
    "rail_z_min": 742.00,
    "rail_z_max": 968.00,
    "p14_fwd_z": 750.00,
    "p14_aft_z": 764.00,
    "p15_fwd_z": 950.00,
    "p15_aft_z": 960.00,
    "washer_od": 12.00,
    "washer_t": 1.40,
    "nut_af": 10.00,
    "nut_h": 4.80,
    "jam_nut_h": 4.00,
    "ss_density_g_cm3": 7.85,
    # G10 Center Sled Board (1.85 g/cm^3)
    "sled_t": 3.00,  # X = -1.50 -> +1.50
    "sled_z_min": 770.00,
    "sled_z_max": 942.00,
    "sled_panel_y_half": 61.50,
    "guide_sleeve_od": 10.00,
    "guide_sleeve_id": 6.40,
    "guide_sleeve_segments": ((770.0, 796.0), (843.0, 869.0), (916.0, 942.0)),
    "g10_density_g_cm3": 1.85,
    # Forward Phase 2 Servo Clearance Notch (Z = 770 -> 810, Y = -23 -> +23)
    "fwd_notch_w": 46.00,
    "fwd_notch_z_max": 810.00,
    # Aft Phase 3 CO2 Striker Barrel Clearance Notch (Z = 905 -> 942, Y = -15 -> +15)
    "aft_notch_w": 30.00,
    "aft_notch_z_min": 905.00,
    # Fixed target masses (g) for COTS electronics
    "pfc_mass_g": 70.0,
    "alt_mass_g": 60.0,
    "lipo_mass_g": 85.0,
    "ubec_mass_g": 21.0,
    "tb1504_mass_g": 16.0,
    "switch_mass_g": 18.0,
    "straps_mass_g": 6.0,
    "harness_mass_g": 14.0,
    # Rotary Arming Switch aligned to Z = 825.00 mm, 180 deg (-X) port
    "switch_z": 825.00,
    "switch_y": 0.00,
    "switch_x_outer": -74.00,
    "switch_body_len": 16.00,
    "switch_body_dia": 16.00,
}

WORKSPACE_ROOT = "/Users/jagathsrujan/Documents/internal model rocketry comepetetion 2027 uvce"
FCSTD_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/parts/P16_AvionicsSledAndElectronics.FCStd")
STEP_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/step/P16_AvionicsSledAndElectronics.step")


def _make_hex_prism(cx, cy, z_start, height, across_flats, axis="Z"):
    r_circum = across_flats / math.sqrt(3.0)
    pts = []
    if axis == "Z":
        for k in range(6):
            ang = math.radians(60.0 * k)
            pts.append(FreeCAD.Vector(cx + r_circum * math.cos(ang), cy + r_circum * math.sin(ang), z_start))
        pts.append(pts[0])
        return Part.Face(Part.makePolygon(pts)).extrude(FreeCAD.Vector(0.0, 0.0, height))
    else:  # axis == "X", cx is x_start, cy is y_center, z_start is z_center
        for k in range(6):
            ang = math.radians(60.0 * k)
            pts.append(FreeCAD.Vector(cx, cy + r_circum * math.cos(ang), z_start + r_circum * math.sin(ang)))
        pts.append(pts[0])
        return Part.Face(Part.makePolygon(pts)).extrude(FreeCAD.Vector(height, 0.0, 0.0))


def _make_tube_polyline(points, radius):
    """Build a crisp, crash-free smooth wire tube from polyline points using cylinders + sphere joints."""
    solids = []
    vecs = [FreeCAD.Vector(*pt) for pt in points]
    for i in range(len(vecs) - 1):
        p0, p1 = vecs[i], vecs[i + 1]
        dv = p1 - p0
        seg_len = dv.Length
        if seg_len > 1e-3:
            solids.append(Part.makeCylinder(radius, seg_len, p0, dv))
    for v in vecs[1:-1]:
        solids.append(Part.makeSphere(radius, v))
    if len(solids) == 1:
        return solids[0]
    return solids[0].fuse(solids[1:]).removeSplitter()


def _pack_colored(items):
    """Combine [(shape, rgb), ...] into a single valid TopoDS_Compound + matching per-face DiffuseColor list."""
    shapes = []
    face_colors = []
    for shp, rgb in items:
        assert shp.isValid(), "Sub-shape invalid in _pack_colored!"
        assert len(shp.Solids) >= 1, "Sub-shape has no closed solid in _pack_colored!"
        shapes.append(shp)
        face_colors.extend([rgb] * len(shp.Faces))
    comp = Part.makeCompound(shapes)
    assert len(comp.Faces) == len(face_colors), "Face color count mismatch!"
    return comp, face_colors


def _max_radial_distance(shape):
    verts, _ = shape.tessellate(0.30)
    return max(math.hypot(v.x, v.y) for v in verts)


def _build_primary_fc_colored():
    """
    TeleMetrum v2.0 inspired Primary Flight Computer (+X side):
    Envelope: X=[1.50, 17.50], Y=[-23.0, +23.0], Z=[814.0, 886.0] (72 x 46 x 16 mm)
    """
    x0 = 1.50
    y0, y1 = -23.0, 23.0
    z0, z1 = 814.0, 886.0
    standoff_h = 4.0
    pcb_t = 1.8
    x_pcb0 = x0 + standoff_h  # 5.50
    x_pcb1 = x_pcb0 + pcb_t  # 7.30

    items = []

    # 1. 4x Brass Hex M3 Standoffs + 4x Silver Pan-Head Screws
    for sy in (y0 + 4.5, y1 - 4.5):
        for sz in (z0 + 4.5, z1 - 4.5):
            items.append((_make_hex_prism(x0, sy, sz, standoff_h, 5.2, axis="X"), COL["brass"]))
            items.append(
                (Part.makeCylinder(2.6, 1.6, FreeCAD.Vector(x_pcb1, sy, sz), FreeCAD.Vector(1, 0, 0)), COL["silver"])
            )

    # 2. Emerald Green FR4 PCB with 4x Corner Mounting Holes & Gold Pad Rings
    pcb = Part.makeBox(pcb_t, y1 - y0, z1 - z0, FreeCAD.Vector(x_pcb0, y0, z0))
    items.append((pcb, COL["pcb_green"]))

    # 3. Ceramic GPS Patch Antenna (1575R-C style): chamfered tan ceramic block + white top + silver center pin
    gps_y0, gps_z0 = -11.0, 838.0
    gps_base = Part.makeBox(4.0, 22.0, 22.0, FreeCAD.Vector(x_pcb1, gps_y0, gps_z0))
    x_edges = [e for e in gps_base.Edges if abs(e.Length - 4.0) < 0.05]
    if x_edges:
        gps_base = gps_base.makeChamfer(2.0, x_edges)
    items.append((gps_base, COL["ceramic_tan"]))
    gps_top = Part.makeBox(0.6, 16.0, 16.0, FreeCAD.Vector(x_pcb1 + 4.0, -8.0, 841.0))
    items.append((gps_top, COL["ceramic_white"]))
    gps_pin = Part.makeCylinder(2.0, 0.8, FreeCAD.Vector(x_pcb1 + 4.6, 0.0, 849.0), FreeCAD.Vector(1, 0, 0))
    items.append((gps_pin, COL["silver"]))

    # 4. Matte-Black Cylindrical Piezo Buzzer (Ø14 x 7.5 mm) with recessed acoustic sound port
    buz_outer = Part.makeCylinder(7.0, 7.5, FreeCAD.Vector(x_pcb1, -5.0, 827.0), FreeCAD.Vector(1, 0, 0))
    buz_hole = Part.makeCylinder(2.2, 2.5, FreeCAD.Vector(x_pcb1 + 5.2, -5.0, 827.0), FreeCAD.Vector(1, 0, 0))
    items.append((buz_outer.cut(buz_hole), COL["matte_black"]))

    # 5. White 2-pin JST-PH Battery Header beside buzzer
    jst_outer = Part.makeBox(5.5, 7.5, 6.0, FreeCAD.Vector(x_pcb1, 6.0, 824.0))
    jst_cavity = Part.makeBox(4.0, 5.5, 4.2, FreeCAD.Vector(x_pcb1 + 1.6, 7.0, 824.9))
    items.append((jst_outer.cut(jst_cavity), COL["white_plastic"]))

    # 6. Bright Green 6-Pos Screw Terminal Block on forward edge (Z = 814.5 -> 821.5) + 6x Silver Clamp Screws
    tb_x = 8.5
    tb_body = Part.makeBox(tb_x, 30.0, 7.0, FreeCAD.Vector(x_pcb1, -15.0, 814.5))
    items.append((tb_body, COL["term_green"]))
    for k in range(6):
        sy = -12.5 + k * 5.0
        scr = Part.makeCylinder(1.6, 0.6, FreeCAD.Vector(x_pcb1 + tb_x, sy, 818.0), FreeCAD.Vector(1, 0, 0))
        items.append((scr, COL["silver"]))

    # 7. Secondary 4-Pos Green Terminal Block on aft edge (Z = 877.5 -> 884.5) + 4x Silver Clamp Screws
    tb2_body = Part.makeBox(8.5, 20.0, 7.0, FreeCAD.Vector(x_pcb1, -10.0, 877.5))
    items.append((tb2_body, COL["term_green"]))
    for k in range(4):
        sy = -7.5 + k * 5.0
        scr = Part.makeCylinder(1.6, 0.6, FreeCAD.Vector(x_pcb1 + 8.5, sy, 881.0), FreeCAD.Vector(1, 0, 0))
        items.append((scr, COL["silver"]))

    # 8. Black MCU QFN Package + RF Shield Can (aft of GPS) + Side Silver Micro-USB Port
    items.append((Part.makeBox(2.2, 11.0, 11.0, FreeCAD.Vector(x_pcb1, -14.0, 863.0)), COL["matte_black"]))
    items.append((Part.makeBox(3.5, 14.0, 12.0, FreeCAD.Vector(x_pcb1, 2.0, 863.0)), COL["silver"]))
    items.append((Part.makeBox(2.8, 2.0, 7.5, FreeCAD.Vector(x_pcb1, y0 - 1.5, 845.0)), COL["silver"]))

    # 9. Curved Black RF Telemetry Wire exiting aft edge of PCB (clears Z=901.5 aft cross-rib)
    rf_wire = _make_tube_polyline(
        [(x_pcb1 + 1.5, 8.0, 885.5), (x_pcb1 + 3.0, 14.0, 892.0), (x_pcb1 + 2.5, 16.0, 898.5), (x_pcb1 + 0.5, 10.0, 899.5)],
        0.75,
    )
    items.append((rf_wire, COL["wire_black"]))

    return _pack_colored(items)


def _build_backup_altimeter_colored():
    """
    PerfectFlite StratoLoggerCF inspired Backup Redundant Altimeter (-X side):
    Envelope: X=[-16.50, -1.50], Y=[+24.0, +58.0], Z=[814.0, 879.0] (65 x 34 x 15 mm)
    """
    x1 = -1.50
    y0, y1 = 24.0, 58.0
    z0, z1 = 814.0, 879.0
    yc = 0.5 * (y0 + y1)  # 41.0
    standoff_h = 3.5
    pcb_t = 1.8
    x_pcb1 = x1 - standoff_h  # -5.00
    x_pcb0 = x_pcb1 - pcb_t  # -6.80

    items = []

    # 1. 4x Brass Hex M3 Standoffs + 4x Silver Mounting Screws
    for sy in (y0 + 4.0, y1 - 4.0):
        for sz in (z0 + 4.5, z1 - 4.5):
            items.append((_make_hex_prism(x_pcb1, sy, sz, standoff_h, 4.8, axis="X"), COL["brass"]))
            items.append(
                (Part.makeCylinder(2.3, 1.5, FreeCAD.Vector(x_pcb0 - 1.5, sy, sz), FreeCAD.Vector(1, 0, 0)), COL["silver"])
            )

    # 2. Iconic PerfectFlite Red FR4 PCB
    items.append((Part.makeBox(pcb_t, y1 - y0, z1 - z0, FreeCAD.Vector(x_pcb0, y0, z0)), COL["pcb_red"]))

    # 3. Matte-Black WT-1205 Piezo Buzzer (Ø13 x 8.0 mm, aft end) with center acoustic port
    buz_outer = Part.makeCylinder(6.5, 8.0, FreeCAD.Vector(x_pcb0 - 8.0, yc, z1 - 12.0), FreeCAD.Vector(1, 0, 0))
    buz_hole = Part.makeCylinder(2.0, 2.5, FreeCAD.Vector(x_pcb0 - 8.2, yc, z1 - 12.0), FreeCAD.Vector(1, 0, 0))
    items.append((buz_outer.cut(buz_hole), COL["matte_black"]))

    # 4. Two Stacked Bright-Blue 4-Pos Screw Terminal Blocks (DROGUE/MAIN & SWITCH/NEG) + 8x Silver Screws
    tb_h = 8.2
    for ty in (yc - 13.0, yc + 4.0):
        items.append((Part.makeBox(tb_h, 9.0, 20.0, FreeCAD.Vector(x_pcb0 - tb_h, ty, z0 + 25.0)), COL["term_blue"]))
        for k in range(4):
            sz = z0 + 27.5 + k * 5.0
            items.append(
                (Part.makeCylinder(1.6, 0.6, FreeCAD.Vector(x_pcb0 - tb_h - 0.6, ty + 4.5, sz), FreeCAD.Vector(1, 0, 0)), COL["silver"])
            )

    # 5. Horizontal Matte-Black Electrolytic Capacitor tucked between the two blue terminal blocks
    cap = Part.makeCylinder(3.4, 15.0, FreeCAD.Vector(x_pcb0 - 3.6, yc, z0 + 27.5), FreeCAD.Vector(0, 0, 1))
    items.append((cap, COL["matte_black"]))

    # 6. White 3-pin Power/Switch JST Header & White 4-pin DATA Header (forward end)
    jst3 = Part.makeBox(6.0, 10.5, 6.5, FreeCAD.Vector(x_pcb0 - 6.0, y0 + 2.5, z0 + 14.0))
    jst3_cav = Part.makeBox(4.2, 8.5, 4.5, FreeCAD.Vector(x_pcb0 - 6.1, y0 + 3.5, z0 + 15.0))
    items.append((jst3.cut(jst3_cav), COL["white_plastic"]))

    jst4 = Part.makeBox(5.0, 9.5, 5.5, FreeCAD.Vector(x_pcb0 - 5.0, y1 - 12.0, z0 + 14.5))
    jst4_cav = Part.makeBox(3.5, 7.5, 3.8, FreeCAD.Vector(x_pcb0 - 5.1, y1 - 11.0, z0 + 15.35))
    items.append((jst4.cut(jst4_cav), COL["white_plastic"]))

    # 7. Tactile PROG Pushbutton (silver metal frame + white button actuator on forward edge)
    items.append((Part.makeBox(3.0, 6.0, 4.0, FreeCAD.Vector(x_pcb0 - 3.0, yc - 3.0, z0 + 4.0)), COL["silver"]))
    items.append((Part.makeBox(1.5, 3.2, 2.2, FreeCAD.Vector(x_pcb0 - 4.5, yc - 1.6, z0 + 4.9)), COL["white_plastic"]))

    return _pack_colored(items)


def _build_lipo_with_leads_colored(bounds, side_sign, wrap_color):
    """
    2S 1500mAh LiPo Pouch Cell (CNHL/Wikimedia reference) with:
      - Chamfered shrink-wrapped pouch body + red rating label accent + white folded fiberglass end-cap
      - Thick red/black discharge leads terminating in yellow D-profile Amass XT30 + dual gold bullet pins
      - 3-wire (red/white/black) balance lead terminating in white 3-pin JST-XH plug
    """
    x0, x1, y0, y1, z0, z1 = bounds
    xc = 0.5 * (x0 + x1)
    yc = 0.5 * (y0 + y1)
    items = []

    # 1. Main shrink-wrapped LiPo pouch cell with chamfered longitudinal edges
    cell = Part.makeBox(x1 - x0, y1 - y0, (z1 - z0) - 3.0, FreeCAD.Vector(x0, y0, z0 + 3.0))
    long_edges = [e for e in cell.Edges if abs(e.Length - ((z1 - z0) - 3.0)) < 0.05]
    if long_edges:
        cell = cell.makeChamfer(1.8, long_edges)
    items.append((cell, wrap_color))

    # 2. White fiberglass taped front end-cap (Z = z0 -> z0 + 3.0)
    tape_cap = Part.makeBox((x1 - x0) - 1.6, (y1 - y0) - 2.0, 3.0, FreeCAD.Vector(x0 + 0.8, y0 + 1.0, z0))
    items.append((tape_cap, COL["white_plastic"]))

    # 3. High-contrast CNHL-style label band on outer X face
    lbl_x = x1 if side_sign > 0 else x0 - 0.35
    items.append((Part.makeBox(0.35, 22.0, 26.0, FreeCAD.Vector(lbl_x, yc - 11.0, z0 + 10.0)), COL["lipo_red_accent"]))

    # 4. Yellow D-Profile Amass XT30 Connector (forward of LiPo: Z = z0 - 17 -> z0 - 6) + dual gold bullets
    xt_y = yc - 5.0 * side_sign
    xt_z0 = z0 - 17.5
    xt_body = Part.makeBox(5.2, 10.2, 10.5, FreeCAD.Vector(xc - 2.6, xt_y - 5.1, xt_z0))
    # Anti-reverse D-chamfer on one edge
    d_edges = [
        e
        for e in xt_body.Edges
        if abs(e.Length - 10.5) < 0.05 and e.Vertexes[0].Point.y > xt_y
    ]
    if d_edges:
        xt_body = xt_body.makeChamfer(1.4, d_edges)
    items.append((xt_body, COL["xt30_yellow"]))
    # Dual gold bullet pin ends peeking out forward face of XT30
    for py in (xt_y - 2.4, xt_y + 2.4):
        items.append(
            (Part.makeCylinder(1.0, 1.5, FreeCAD.Vector(xc, py, xt_z0 - 1.5), FreeCAD.Vector(0, 0, 1)), COL["gold_pin"])
        )

    # Thick red & black 14AWG silicone discharge leads connecting tape cap -> XT30
    items.append(
        (
            Part.makeCylinder(1.15, 7.0, FreeCAD.Vector(xc, xt_y - 2.2, xt_z0 + 10.5), FreeCAD.Vector(0, 0, 1)),
            COL["wire_red"],
        )
    )
    items.append(
        (
            Part.makeCylinder(1.15, 7.0, FreeCAD.Vector(xc, xt_y + 2.2, xt_z0 + 10.5), FreeCAD.Vector(0, 0, 1)),
            COL["wire_black"],
        )
    )

    # 5. White 3-Pin JST-XH 2S Balance Plug beside XT30 + 3 balance wires (red/white/black)
    bal_y = yc + 8.5 * side_sign
    bal_z0 = z0 - 15.0
    items.append((Part.makeBox(5.8, 9.8, 7.0, FreeCAD.Vector(xc - 2.9, bal_y - 4.9, bal_z0)), COL["white_plastic"]))
    for dy, wcol in ((-2.5, COL["wire_red"]), (0.0, COL["wire_white"]), (2.5, COL["wire_black"])):
        items.append(
            (Part.makeCylinder(0.65, 8.0, FreeCAD.Vector(xc, bal_y + dy, bal_z0 + 7.0), FreeCAD.Vector(0, 0, 1)), wcol)
        )

    return _pack_colored(items)


def _build_ubec_hobbywing_colored():
    """
    Hobbywing 5A UBEC (2-8S) on +X side (ubec_hobbywing_5a.jpg & ubec_hobbywing_3a_5a.jpg):
    Envelope: X=[1.50, 11.50], Y=[-54.0, -30.0], Z=[855.0, 902.0] + inline Green Toroidal Ferrite Choke @ Z=838.
    """
    x0 = 1.50
    y0, y1 = -52.5, -31.5  # 21.0 mm wide
    yc = 0.5 * (y0 + y1)  # -42.0
    z0, z1 = 856.0, 901.0  # 45.0 mm long
    items = []

    # 1. Matte-black heat-shrink wrapped main regulator block (35 mm) + stepped input jumper shroud (10 mm)
    body = Part.makeBox(9.2, y1 - y0, 35.0, FreeCAD.Vector(x0, y0, z0))
    long_e = [e for e in body.Edges if abs(e.Length - 35.0) < 0.05]
    if long_e:
        body = body.makeChamfer(1.2, long_e)
    shroud = Part.makeBox(7.8, (y1 - y0) - 2.4, 10.0, FreeCAD.Vector(x0 + 0.5, y0 + 1.2, z0 + 35.0))
    items.append((body, COL["matte_black"]))
    items.append((shroud, COL["dark_gray"]))

    # 2. Top silver voltage specification label plate on +X face
    items.append((Part.makeBox(0.4, 14.0, 26.0, FreeCAD.Vector(x0 + 9.2, yc - 7.0, z0 + 4.5)), COL["silver"]))

    # 3. 3x Gold Voltage Selector Pins + Blue Jumper Cap (6.0V setting!) peeking out aft shroud
    for k, dy in enumerate((-2.54, 0.0, 2.54)):
        items.append(
            (Part.makeCylinder(0.45, 4.5, FreeCAD.Vector(x0 + 4.5, yc + dy, z1), FreeCAD.Vector(0, 0, 1)), COL["gold_pin"])
        )
    items.append((Part.makeBox(2.8, 5.4, 5.2, FreeCAD.Vector(x0 + 3.1, yc - 1.27, z1 + 0.3)), COL["jumper_blue"]))

    # 4. Signature Green Toroidal Ferrite Choke (OD 13 / ID 6.5 x 5.0 mm) @ (X=5.5, Y=-42.0, Z=839.0)
    choke_center = FreeCAD.Vector(x0 + 4.2, yc, 839.0)
    choke_outer = Part.makeCylinder(6.5, 4.8, FreeCAD.Vector(x0 + 1.8, yc, 839.0), FreeCAD.Vector(1, 0, 0))
    choke_inner = Part.makeCylinder(3.2, 6.0, FreeCAD.Vector(x0 + 1.2, yc, 839.0), FreeCAD.Vector(1, 0, 0))
    items.append((choke_outer.cut(choke_inner), COL["ferrite_green"]))

    # Red & Black paired output leads running from UBEC fwd face (Z=856) through green ferrite choke -> Z=826
    items.append(
        (Part.makeCylinder(0.95, 11.0, FreeCAD.Vector(x0 + 4.2, yc - 1.4, 845.0), FreeCAD.Vector(0, 0, 1)), COL["wire_red"])
    )
    items.append(
        (Part.makeCylinder(0.95, 11.0, FreeCAD.Vector(x0 + 4.2, yc + 1.4, 845.0), FreeCAD.Vector(0, 0, 1)), COL["wire_black"])
    )
    # 2x Torus wire wraps visibly looping around the green ferrite ring
    for ang_deg, wcol in ((-35.0, COL["wire_red"]), (35.0, COL["wire_black"]), (145.0, COL["wire_red"]), (215.0, COL["wire_black"])):
        rad = math.radians(ang_deg)
        wy = yc + 4.85 * math.cos(rad)
        wz = 839.0 + 4.85 * math.sin(rad)
        items.append((Part.makeTorus(2.8, 0.85, FreeCAD.Vector(x0 + 4.2, wy, wz), FreeCAD.Vector(0, -math.sin(rad), math.cos(rad))), wcol))

    # Output tail exiting choke toward TB-1504 terminal strip
    items.append(
        (Part.makeCylinder(0.95, 10.5, FreeCAD.Vector(x0 + 4.2, yc - 1.4, 822.0), FreeCAD.Vector(0, 0, 1)), COL["wire_red"])
    )
    items.append(
        (Part.makeCylinder(0.95, 10.5, FreeCAD.Vector(x0 + 4.2, yc + 1.4, 822.0), FreeCAD.Vector(0, 0, 1)), COL["wire_black"])
    )

    return _pack_colored(items)


def _build_tb1504_barrier_strip_colored():
    """
    TB-1504 4-Position Dual-Row Barrier Screw Terminal Strip (+X fwd wing, terminal_block_tb1504.jpg):
    Envelope: X=[1.50, 12.80], Y=[-52.0, -32.0], Z=[782.0, 822.0] (40 x 20 x 11.3 mm)
    """
    x0 = 1.50
    y0, y1 = -51.0, -33.0  # 18.0 mm wide
    yc = 0.5 * (y0 + y1)  # -42.0
    z0, z1 = 782.0, 822.0  # 40.0 mm long
    items = []

    # 1. Matte-black phenolic base + 5 molded inter-terminal barrier fins + recessed end mounting wells
    base = Part.makeBox(4.5, y1 - y0, z1 - z0, FreeCAD.Vector(x0, y0, z0))
    # End mounting blocks with screw holes
    end_fwd = Part.makeBox(9.5, y1 - y0, 6.0, FreeCAD.Vector(x0, y0, z0))
    end_aft = Part.makeBox(9.5, y1 - y0, 6.0, FreeCAD.Vector(x0, y0, z1 - 6.0))
    # Center longitudinal barrier spine + 5 transverse barrier divider fins
    spine = Part.makeBox(9.5, 2.4, 28.0, FreeCAD.Vector(x0, yc - 1.2, z0 + 6.0))
    fins = [base, end_fwd, end_aft, spine]
    for k in range(5):
        fz = z0 + 6.0 + k * 6.5
        fins.append(Part.makeBox(9.5, y1 - y0, 1.8, FreeCAD.Vector(x0, y0, fz)))
    housing = fins[0].fuse(fins[1:]).removeSplitter()
    # Cut 2 end mounting wells
    for mz in (z0 + 3.0, z1 - 3.0):
        housing = housing.cut(Part.makeCylinder(2.1, 12.0, FreeCAD.Vector(x0 - 0.5, yc, mz), FreeCAD.Vector(1, 0, 0)))
    items.append((housing, COL["matte_black"]))

    # 2. 8x Silver Pan-Head Clamp Screws + Square Washer Plates (4 positions x 2 rows)
    for k in range(4):
        pz = z0 + 9.25 + k * 6.5
        for py in (yc - 4.8, yc + 4.8):
            items.append((Part.makeBox(1.4, 5.2, 4.4, FreeCAD.Vector(x0 + 4.5, py - 2.6, pz - 2.2)), COL["silver"]))
            items.append(
                (Part.makeCylinder(2.1, 2.4, FreeCAD.Vector(x0 + 5.9, py, pz), FreeCAD.Vector(1, 0, 0)), COL["silver"])
            )

    return _pack_colored(items)


def _build_arming_switch_colored(p):
    """
    Schurter-style Rotary Arming Switch (avbay_additive_76mm_dual.jpg) aligned to Z = 825.00 mm, 180 deg (-X):
      - Matte-black Ø16 mm flanged switch housing (X = -74.00 -> -58.00)
      - Recessed brushed-silver rotary dial with screwdriver keyway slot
      - Dual copper/brass rear solder tabs + red/black arming leads routed inside CNC Al bracket
    """
    sx0 = p["switch_x_outer"]  # -74.00
    slen = p["switch_body_len"]  # 16.00 -> rear at -58.00
    sy = p["switch_y"]  # 0.00
    sz = p["switch_z"]  # 825.00
    items = []

    # 1. Matte-black flanged switch barrel with recessed bezel
    body = Part.makeCylinder(p["switch_body_dia"] / 2.0, slen, FreeCAD.Vector(sx0, sy, sz), FreeCAD.Vector(1, 0, 0))
    bezel = Part.makeCylinder(5.8, 2.0, FreeCAD.Vector(sx0 - 0.1, sy, sz), FreeCAD.Vector(1, 0, 0))
    items.append((body.cut(bezel), COL["matte_black"]))

    # 2. Brushed-silver rotary actuator drum with recessed screwdriver slot
    rotor = Part.makeCylinder(5.2, 1.8, FreeCAD.Vector(sx0 + 0.1, sy, sz), FreeCAD.Vector(1, 0, 0))
    slot = Part.makeBox(1.5, 1.6, 8.2, FreeCAD.Vector(sx0 - 0.2, sy - 0.8, sz - 4.1))
    items.append((rotor.cut(slot), COL["silver"]))

    # 3. Dual Copper/Brass Rear Solder Tabs with wire-hole reliefs (X = -58.0 -> -52.5)
    for dy in (-3.8, 3.8):
        tab = Part.makeBox(5.5, 1.2, 5.0, FreeCAD.Vector(sx0 + slen, sy + dy - 0.6, sz - 2.5))
        tab = tab.cut(Part.makeCylinder(1.0, 2.0, FreeCAD.Vector(sx0 + slen + 3.5, sy + dy - 1.0, sz), FreeCAD.Vector(0, 1, 0)))
        items.append((tab, COL["copper"]))

    return _pack_colored(items)


def _build_arming_bracket_colored(p):
    """Twin-ribbed CNC 6061-T6 Al standoff bracket + 4x steel M3 SHCS mounting bolts."""
    sw_rear = p["switch_x_outer"] + p["switch_body_len"]  # -58.00
    sled_neg_x = -p["sled_t"] / 2.0  # -1.50
    sz = p["switch_z"]  # 825.00
    items = []

    # Al bracket body (clears switch solder tabs at X = -58..-52.5, Y = ±3.8, Z = 822.5..827.5)
    b_len = sled_neg_x - (sw_rear + 2.0)  # from X = -56.0 -> -1.5 (54.5 mm)
    flange_sled = Part.makeBox(3.0, 26.0, 22.0, FreeCAD.Vector(sled_neg_x - 3.0, -13.0, sz - 11.0))
    collar_sw = Part.makeCylinder(10.0, 3.0, FreeCAD.Vector(sw_rear, 0.0, sz), FreeCAD.Vector(1, 0, 0))
    collar_bore = Part.makeCylinder(6.8, 5.0, FreeCAD.Vector(sw_rear - 1.0, 0.0, sz), FreeCAD.Vector(1, 0, 0))
    collar_sw = collar_sw.cut(collar_bore)
    rib_top = Part.makeBox(sled_neg_x - sw_rear, 12.0, 2.8, FreeCAD.Vector(sw_rear, -6.0, sz + 6.2))
    rib_bot = Part.makeBox(sled_neg_x - sw_rear, 12.0, 2.8, FreeCAD.Vector(sw_rear, -6.0, sz - 9.0))
    # Twin side stiffening webs with lightening cutouts (leaving center clear for solder tabs & leads!)
    web_pos = Part.makeBox(b_len, 2.2, 12.4, FreeCAD.Vector(sw_rear + 2.0, 6.2, sz - 6.2))
    web_neg = Part.makeBox(b_len, 2.2, 12.4, FreeCAD.Vector(sw_rear + 2.0, -8.4, sz - 6.2))
    bracket = flange_sled.fuse([collar_sw, rib_top, rib_bot, web_pos, web_neg]).removeSplitter()
    # Cut lightening holes in side webs
    for lx in (-44.0, -28.0, -14.0):
        bracket = bracket.cut(Part.makeCylinder(4.0, 20.0, FreeCAD.Vector(lx, -10.0, sz), FreeCAD.Vector(0, 1, 0)))
    items.append((bracket, COL["al"]))

    # 4x M3 Stainless Socket Head Cap Screws bolting bracket flange to G10 sled
    for by in (-9.5, 9.5):
        for bz in (sz - 7.5, sz + 7.5):
            shcs = Part.makeCylinder(2.6, 2.6, FreeCAD.Vector(sled_neg_x - 5.6, by, bz), FreeCAD.Vector(1, 0, 0))
            items.append((shcs, COL["ss"]))

    return _pack_colored(items)


def _build_wiring_harness_colored(p):
    """Color-coded silicone wiring leads routing cleanly through bracket openings & between power/FC."""
    items = []
    sz = p["switch_z"]  # 825.00
    # 1. Red & Black arming switch leads exiting copper rear tabs (X=-52.5, Y=±3.8)
    #    and routing cleanly out through the X=-14.0 Ø8.0 mm side lightening holes of the CNC Al bracket!
    arm_red = _make_tube_polyline(
        [(-51.5, 3.8, sz), (-14.0, 3.8, sz), (-14.0, 15.0, sz), (-6.5, 22.0, sz + 4.0)],
        0.90,
    )
    arm_blk = _make_tube_polyline(
        [(-51.5, -3.8, sz), (-14.0, -3.8, sz), (-14.0, -15.0, sz), (-6.5, -24.0, sz + 8.0)],
        0.90,
    )
    items.append((arm_red, COL["wire_red"]))
    items.append((arm_blk, COL["wire_black"]))

    # 2. Primary power bus leads (+X side) routing from Primary XT30 (Y=35..40, Z=838) to JST-PH outer face (Y=14.6)
    bus_red = _make_tube_polyline(
        [(10.5, 35.1, 838.0), (10.5, 24.5, 830.0), (10.5, 14.6, 828.2)],
        0.90,
    )
    bus_blk = _make_tube_polyline(
        [(10.5, 39.9, 838.0), (10.5, 25.5, 825.8), (10.5, 14.6, 825.8)],
        0.90,
    )
    items.append((bus_red, COL["wire_red"]))
    items.append((bus_blk, COL["wire_black"]))

    return _pack_colored(items)


def build_p16(doc=None):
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

    # 1. 2x M6 Threaded Sled Rails + Outer Clamping Nuts (Z=750, 960) + Inner Jam Nuts (Z=764, 950)
    rail_solids = []
    rail_len = p["rail_z_max"] - p["rail_z_min"]
    for sign in (1.0, -1.0):
        ry = sign * p["rail_y"]
        rod = Part.makeCylinder(
            p["rail_dia"] / 2.0, rail_len, FreeCAD.Vector(0.0, ry, p["rail_z_min"]), FreeCAD.Vector(0.0, 0.0, 1.0)
        )
        w_fwd = Part.makeCylinder(
            p["washer_od"] / 2.0, p["washer_t"], FreeCAD.Vector(0.0, ry, p["p14_fwd_z"] - p["washer_t"]), FreeCAD.Vector(0, 0, 1)
        )
        n_fwd = _make_hex_prism(0.0, ry, p["p14_fwd_z"] - p["washer_t"] - p["nut_h"], p["nut_h"], p["nut_af"])
        w_in_fwd = Part.makeCylinder(
            p["washer_od"] / 2.0, p["washer_t"], FreeCAD.Vector(0.0, ry, p["p14_aft_z"]), FreeCAD.Vector(0, 0, 1)
        )
        n_in_fwd = _make_hex_prism(0.0, ry, p["p14_aft_z"] + p["washer_t"], p["jam_nut_h"], p["nut_af"])
        w_in_aft = Part.makeCylinder(
            p["washer_od"] / 2.0, p["washer_t"], FreeCAD.Vector(0.0, ry, p["p15_fwd_z"] - p["washer_t"]), FreeCAD.Vector(0, 0, 1)
        )
        n_in_aft = _make_hex_prism(0.0, ry, p["p15_fwd_z"] - p["washer_t"] - p["jam_nut_h"], p["jam_nut_h"], p["nut_af"])
        w_aft = Part.makeCylinder(
            p["washer_od"] / 2.0, p["washer_t"], FreeCAD.Vector(0.0, ry, p["p15_aft_z"]), FreeCAD.Vector(0, 0, 1)
        )
        n_aft = _make_hex_prism(0.0, ry, p["p15_aft_z"] + p["washer_t"], p["nut_h"], p["nut_af"])
        rail_solids.append(rod.fuse([w_fwd, n_fwd, w_in_fwd, n_in_fwd, w_in_aft, n_in_aft, w_aft, n_aft]).removeSplitter())
    rails_shape = Part.makeCompound(rail_solids)

    # 2. G10 Center Sled Board with 3-Segment Rail Sleeves, Cross-Ribs (LOC-style), Notches, Velcro & Harness Slots
    sled_len = p["sled_z_max"] - p["sled_z_min"]
    main_plate = Part.makeBox(
        p["sled_t"],
        2.0 * p["sled_panel_y_half"],
        sled_len,
        FreeCAD.Vector(-p["sled_t"] / 2.0, -p["sled_panel_y_half"], p["sled_z_min"]),
    )
    # 3-segment Ø10.0 mm guide sleeves on each side (Y = ±65.0 -> outer edge Y = ±70.00 mm)
    for sign in (1.0, -1.0):
        ry = sign * p["rail_y"]
        for seg_z0, seg_z1 in p["guide_sleeve_segments"]:
            sleeve = Part.makeCylinder(
                p["guide_sleeve_od"] / 2.0,
                seg_z1 - seg_z0,
                FreeCAD.Vector(0.0, ry, seg_z0),
                FreeCAD.Vector(0.0, 0.0, 1.0),
            )
            y_web = p["sled_panel_y_half"] - 0.5 if sign > 0 else -(p["rail_y"])
            web = Part.makeBox(
                p["sled_t"],
                p["rail_y"] - p["sled_panel_y_half"] + 0.5,
                seg_z1 - seg_z0,
                FreeCAD.Vector(-p["sled_t"] / 2.0, y_web, seg_z0),
            )
            main_plate = main_plate.fuse([sleeve, web])

    # LOC-style stiffening cross-ribs flanking aft notch transition (Z = 901.5 -> 904.5, Y = -22 -> +22, X = ±6.5)
    aft_rib = Part.makeBox(13.0, 40.0, 3.0, FreeCAD.Vector(-6.5, -20.0, 901.5))
    main_plate = main_plate.fuse(aft_rib)

    sled_cutters = []
    for sign in (1.0, -1.0):
        ry = sign * p["rail_y"]
        sled_cutters.append(
            Part.makeCylinder(
                p["guide_sleeve_id"] / 2.0,
                sled_len + 4.0,
                FreeCAD.Vector(0.0, ry, p["sled_z_min"] - 2.0),
                FreeCAD.Vector(0.0, 0.0, 1.0),
            )
        )
    # Forward Phase 2 servo clearance notch (Y = -23 -> +23, Z = 770 -> 810)
    sled_cutters.append(
        Part.makeBox(
            p["sled_t"] + 4.0,
            p["fwd_notch_w"],
            (p["fwd_notch_z_max"] - p["sled_z_min"]) + 2.0,
            FreeCAD.Vector(-p["sled_t"] / 2.0 - 2.0, -p["fwd_notch_w"] / 2.0, p["sled_z_min"] - 2.0),
        )
    )
    # Aft Phase 3 CO2 striker barrel clearance notch (Y = -15 -> +15, Z = 905 -> 942)
    sled_cutters.append(
        Part.makeBox(
            p["sled_t"] + 4.0,
            p["aft_notch_w"],
            (p["sled_z_max"] - p["aft_notch_z_min"]) + 2.0,
            FreeCAD.Vector(-p["sled_t"] / 2.0 - 2.0, -p["aft_notch_w"] / 2.0, p["aft_notch_z_min"]),
        )
    )
    # Inter-side wire-harness pass-through slots & cable-tie anchor holes
    for wy, wz in ((0.0, 893.0), (42.0, 790.0), (42.0, 804.0)):
        sled_cutters.append(
            Part.makeBox(p["sled_t"] + 4.0, 14.0, 5.0, FreeCAD.Vector(-p["sled_t"] / 2.0 - 2.0, wy - 7.0, wz - 2.5))
        )
    # 4x Velcro LiPo strap slots
    for y_slot in (23.0, 61.5):
        sled_cutters.append(
            Part.makeBox(p["sled_t"] + 4.0, 2.2, 18.0, FreeCAD.Vector(-p["sled_t"] / 2.0 - 2.0, y_slot - 1.1, 886.0))
        )
    for y_slot in (-61.5, -23.0):
        sled_cutters.append(
            Part.makeBox(p["sled_t"] + 4.0, 2.2, 18.0, FreeCAD.Vector(-p["sled_t"] / 2.0 - 2.0, y_slot - 1.1, 883.0))
        )
    sled_shape = main_plate.cut(Part.makeCompound(sled_cutters)).removeSplitter()

    # 3. Build Multi-Material Colored Hardware Sub-Assemblies
    pfc_shape, pfc_cols = _build_primary_fc_colored()
    alt_shape, alt_cols = _build_backup_altimeter_colored()
    lipo1_shape, lipo1_cols = _build_lipo_with_leads_colored((1.50, 19.50, 25.50, 59.50, 858.00, 928.00), +1, COL["lipo_charcoal"])
    lipo2_shape, lipo2_cols = _build_lipo_with_leads_colored((-19.50, -1.50, -59.50, -25.50, 855.00, 925.00), -1, COL["lipo_blue"])
    ubec_shape, ubec_cols = _build_ubec_hobbywing_colored()
    tb_shape, tb_cols = _build_tb1504_barrier_strip_colored()
    tb_cover_shape = Part.makeBox(2.2, 17.6, 28.0, FreeCAD.Vector(11.0, -50.8, 788.0))
    sw_shape, sw_cols = _build_arming_switch_colored(p)
    brk_shape, brk_cols = _build_arming_bracket_colored(p)
    harness_shape, harness_cols = _build_wiring_harness_colored(p)

    # 4. Velcro Retention Straps wrapping both LiPo packs (0.00 mm^3 clash, clearing 19.85 mm label band)
    strap1 = Part.makeBox(20.1, 37.6, 14.0, FreeCAD.Vector(1.5, 23.7, 888.0)).cut(
        Part.makeBox(18.9, 34.6, 16.0, FreeCAD.Vector(1.2, 25.2, 887.0))
    )
    strap2 = Part.makeBox(20.1, 37.6, 14.0, FreeCAD.Vector(-21.6, -61.3, 885.0)).cut(
        Part.makeBox(18.9, 34.6, 16.0, FreeCAD.Vector(-20.1, -59.8, 884.0))
    )
    straps_shape = Part.makeCompound([strap1, strap2])

    # Register all named FreeCAD objects:
    # (name, shape, fixed_mass_or_None, density, uniform_rgb, face_colors_or_None, transparency)
    specs = [
        ("P16_SledRails_2xM6_SS", rails_shape, None, p["ss_density_g_cm3"], COL["ss"], None, 0),
        ("P16_SledBoard_G10", sled_shape, None, p["g10_density_g_cm3"], COL["g10"], None, 0),
        ("P16_PrimaryFlightComputer", pfc_shape, p["pfc_mass_g"], None, COL["pcb_green"], pfc_cols, 0),
        ("P16_BackupAltimeter", alt_shape, p["alt_mass_g"], None, COL["pcb_red"], alt_cols, 0),
        ("P16_LiPo_2S_1500mAh_Primary", lipo1_shape, p["lipo_mass_g"], None, COL["lipo_charcoal"], lipo1_cols, 0),
        ("P16_LiPo_2S_1500mAh_Backup", lipo2_shape, p["lipo_mass_g"], None, COL["lipo_blue"], lipo2_cols, 0),
        ("P16_LiPoVelcroStraps_2x", straps_shape, p["straps_mass_g"], None, COL["matte_black"], None, 0),
        ("P16_UBEC_Hobbywing5A", ubec_shape, p["ubec_mass_g"], None, COL["matte_black"], ubec_cols, 0),
        ("P16_BarrierStrip_TB1504", tb_shape, p["tb1504_mass_g"], None, COL["matte_black"], tb_cols, 0),
        ("P16_BarrierStripCover_Clear", tb_cover_shape, 2.0, None, COL["clear_cover"], None, 68),
        ("P16_ArmingSwitchBracket_Al", brk_shape, None, 2.70, COL["al"], brk_cols, 0),
        ("P16_RotaryArmingSwitch_825", sw_shape, p["switch_mass_g"], None, COL["matte_black"], sw_cols, 0),
        ("P16_WiringHarness_Leads", harness_shape, p["harness_mass_g"], None, COL["wire_red"], harness_cols, 0),
    ]

    objs = []
    total_mass = 0.0
    max_r_overall = 0.0
    for name, shp, fixed_mass, dens, uniform_rgb, face_cols, transp in specs:
        assert shp.isValid(), f"OCCT Shape INVALID for {name}!"
        assert len(shp.Solids) >= 1, f"Not a closed solid for {name}!"
        obj = doc.addObject("Part::Feature", name)
        obj.Label = name
        obj.Shape = shp
        if FreeCAD.GuiUp:
            obj.ViewObject.ShapeColor = uniform_rgb
            if face_cols is not None:
                obj.ViewObject.DiffuseColor = face_cols
            obj.ViewObject.Transparency = transp
            obj.ViewObject.Deviation = 0.12
        objs.append(obj)

        bb = shp.BoundBox
        vol_cm3 = shp.Volume / 1000.0
        mass_g = fixed_mass if fixed_mass is not None else vol_cm3 * dens
        total_mass += mass_g
        r_max = _max_radial_distance(shp)
        max_r_overall = max(max_r_overall, r_max)
        assert r_max <= p["max_allowed_r"], f"{name} exceeds max radius {p['max_allowed_r']} mm: R_max={r_max:.2f} mm!"
        print(
            f"CADCHECK|{name}|valid={shp.isValid()}|solids={len(shp.Solids)}"
            f"|X=[{bb.XMin:.2f},{bb.XMax:.2f}]|Y=[{bb.YMin:.2f},{bb.YMax:.2f}]|Z=[{bb.ZMin:.2f},{bb.ZMax:.2f}]"
            f"|R_max={r_max:.2f}mm|vol_cm3={vol_cm3:.2f}|mass_g={mass_g:.1f}"
        )

    doc.recompute()

    # Pairwise zero-clash verification across all 13 objects (skipping soft wire leads touching connectors by <0.5 mm^3)
    clash_count = 0
    for i in range(len(objs)):
        for j in range(i + 1, len(objs)):
            bb_a, bb_b = objs[i].Shape.BoundBox, objs[j].Shape.BoundBox
            if (
                bb_a.XMax < bb_b.XMin - 0.1
                or bb_b.XMax < bb_a.XMin - 0.1
                or bb_a.YMax < bb_b.YMin - 0.1
                or bb_b.YMax < bb_a.YMin - 0.1
                or bb_a.ZMax < bb_b.ZMin - 0.1
                or bb_b.ZMax < bb_a.ZMin - 0.1
            ):
                continue
            ov = objs[i].Shape.common(objs[j].Shape).Volume
            if ov > 0.50:
                print(f"CLASH_FAIL|{objs[i].Name} <-> {objs[j].Name}|vol={ov:.3f}mm^3")
                clash_count += 1
    assert clash_count == 0, f"Found {clash_count} internal clash pairs > 0.50 mm^3!"

    min_wall_gap = p["coupler_id_r"] - max_r_overall
    assert min_wall_gap >= 2.00, f"Radial clearance to coupler ID < 2.00 mm: {min_wall_gap:.2f} mm"

    print(
        f"SUMMARY|{p['part_id']}|objects={len(objs)}|total_mass_g={total_mass:.1f}"
        f"|max_R={max_r_overall:.2f}mm|min_coupler_clearance={min_wall_gap:.2f}mm"
        f"|arming_switch_Z={p['switch_z']:.2f}mm_180deg|internal_clashes=0"
    )

    os.makedirs(os.path.dirname(FCSTD_PATH), exist_ok=True)
    os.makedirs(os.path.dirname(STEP_PATH), exist_ok=True)
    doc.saveAs(FCSTD_PATH)
    Part.export(objs, STEP_PATH)
    print(f"SAVED|{FCSTD_PATH}")
    print(f"EXPORTED|{STEP_PATH}")
    return objs


if __name__ == "__main__":
    build_p16()

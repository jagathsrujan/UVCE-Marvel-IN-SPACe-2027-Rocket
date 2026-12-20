"""
UVCE Marvel — IN-SPACe Model Rocketry 2027 (Rev 2.2)
Stage F | Part 24: P24_CO2_CartridgeSleeve_Al

Coordinate System (Global Rule 1):
  Origin (0, 0, 0) = Nose Cone external tip (Z = 0.00 mm)
  +Z = Aft axis
  CO2 Housing Sleeve (6061-T6 Al) : Z = 960.00 -> 1048.00 mm
    - Forward Mounting Flange     : Z = 960.00 -> 966.00 mm, OD 46.00 mm, 4x Ø4.30 mm on Ø38.00 mm BCD @ 45+90k deg
    - Main Barrel                 : Z = 966.00 -> 1048.00 mm, OD 28.00 mm / ID 19.20 mm
    - Striker Guide Bore          : Z = 960.00 -> 966.00 mm, ID 6.20 mm
    - Viton Neck O-Ring Gland     : Z = 966.00 -> 968.00 mm, ID 12.10 mm
    - 4x Radial Gas Outlet Ports  : Ø5.00 mm at Z = 969.00 mm (0, 90, 180, 270 deg)
    - Rear Cap Mating Bore        : Z = 1043.00 -> 1048.00 mm, ID 22.20 mm (M22x1.5 mating lip)
  Rear Clamping Cap (6061-T6 Al)  : Z = 1043.00 -> 1055.00 mm, OD 28.00 mm, 17 mm AF hex rear boss
  Viton Neck Face O-Ring          : ID 8.00 x CS 2.00 mm (OD 12.00 mm) @ Z = 966.00 -> 968.00 mm (center Z = 967.00)
  12g CO2 Cartridge Ref (Steel)   : OD 18.40 mm x 83.00 mm (Z = 968.00 -> 1051.00 mm), neck Ø7.25 x 5.0 mm

Phase II Onshape ShapeForge Mate Connectors (Global Rule 12):
  MC_BULKHEAD_MOUNT : origin=(0.00, 0.00, 960.00), normal=(0.0, 0.0, 1.0) [+Z]
  MC_CARTRIDGE_FACE : origin=(0.00, 0.00, 968.00), normal=(0.0, 0.0, 1.0) [+Z]
  MC_VENT_PLENUM    : origin=(0.00, 0.00, 969.00), normal=(0.0, 0.0, 1.0) [+Z]
  MC_AFT_TIP        : origin=(0.00, 0.00, 1055.00), normal=(0.0, 0.0, 1.0) [+Z]
"""

import math
import os
import FreeCAD
import Part

PARAMS = {
    "part_id": "P24_CO2_CartridgeSleeve_Al",
    # Axial envelope
    "z_min": 960.00,
    "z_max": 1055.00,
    # Forward mounting flange (mates to P15 aft face @ Z = 960.00)
    "flange_z0": 960.00,
    "flange_z1": 966.00,
    "flange_od": 46.00,
    "bolt_bcd": 38.00,
    "bolt_hole_dia": 4.30,
    "bolt_azimuths_deg": (45.0, 135.0, 225.0, 315.0),
    # Main barrel
    "barrel_z0": 966.00,
    "barrel_z1": 1048.00,
    "barrel_od": 28.00,
    "barrel_id": 19.20,
    # Internal stepped bores
    "striker_bore_id": 6.20,
    "oring_gland_z0": 966.00,
    "oring_gland_z1": 968.00,
    "oring_gland_id": 12.10,
    # 4x radial gas outlet ports into diffuser plenum
    "vent_z": 969.00,
    "vent_dia": 5.00,
    "vent_azimuths_deg": (0.0, 90.0, 180.0, 270.0),
    # Rear cap & mating lip (M22x1.5 modeled as cylindrical slip lip)
    "cap_z0": 1043.00,
    "cap_collar_z0": 1048.00,
    "cap_hex_z0": 1051.50,
    "cap_z1": 1055.00,
    "cap_thread_lip_od": 22.00,
    "barrel_thread_bore_id": 22.20,
    "cap_od": 28.00,
    "cap_hex_af": 17.00,
    "cap_inner_id": 18.80,
    "cap_seat_z": 1051.20,
    # Viton neck face O-ring (ID 8.00 x CS 2.00 mm -> OD 12.00 mm)
    "oring_id": 8.00,
    "oring_cs": 2.00,
    "oring_z_center": 967.00,
    # 12g unthreaded CO2 steel cartridge reference solid
    "cart_z0": 968.00,
    "cart_length": 83.00,  # Z = 968.00 -> 1051.00 mm
    "cart_neck_od": 7.25,
    "cart_neck_len": 5.00,  # Z = 968.00 -> 973.00 mm
    "cart_shoulder_len": 10.00,  # Z = 973.00 -> 983.00 mm
    "cart_body_od": 18.40,
    "cart_cap_thickness": 0.40,
    "cart_ref_mass_g": 42.0,
    # Material densities & colors (Section 3.4)
    "al_density_g_cm3": 2.70,
    "al_color_rgb": (0.72, 0.76, 0.82),
    "cap_color_rgb": (0.62, 0.67, 0.74),
    "viton_density_g_cm3": 1.85,
    "viton_color_rgb": (0.14, 0.14, 0.16),
    "cart_color_rgb": (0.78, 0.80, 0.84),
    # Interface clearance references
    "p15_eyebolt_r": 48.00,
    "p15_eyebolt_collar_r": 10.00,
    "p27_main_chute_z0": 1070.00,
}

WORKSPACE_ROOT = "/Users/jagathsrujan/Documents/internal model rocketry comepetetion 2027 uvce"
FCSTD_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/parts/P24_CO2_CartridgeSleeve_Al.FCStd")
STEP_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/step/P24_CO2_CartridgeSleeve_Al.step")


def _make_hex_prism(z_start, height, across_flats):
    r_circum = across_flats / math.sqrt(3.0)
    pts = []
    for k in range(6):
        ang = math.radians(60.0 * k)
        pts.append(FreeCAD.Vector(r_circum * math.cos(ang), r_circum * math.sin(ang), z_start))
    pts.append(pts[0])
    wire = Part.makePolygon(pts)
    face = Part.Face(wire)
    return face.extrude(FreeCAD.Vector(0.0, 0.0, height))


def _make_co2_cartridge(p):
    """Build smooth revolved 12g unthreaded CO2 cartridge solid (Z = 968.00 -> 1051.00 mm)."""
    z0 = p["cart_z0"]
    z_neck_end = z0 + p["cart_neck_len"]
    z_sh_end = z_neck_end + p["cart_shoulder_len"]
    z_end = z0 + p["cart_length"]
    r_neck = p["cart_neck_od"] / 2.0
    r_body = p["cart_body_od"] / 2.0
    z_hemi_center = z_end - r_body

    # Meridian profile in X-Z plane (X = r >= 0), revolved 360 deg around +Z
    p0 = FreeCAD.Vector(0.0, 0.0, z0)
    p1 = FreeCAD.Vector(r_neck, 0.0, z0)
    p2 = FreeCAD.Vector(r_neck, 0.0, z_neck_end)
    p3 = FreeCAD.Vector(r_body, 0.0, z_sh_end)
    p4 = FreeCAD.Vector(r_body, 0.0, z_hemi_center)
    p_mid = FreeCAD.Vector(
        r_body * math.cos(math.radians(45.0)),
        0.0,
        z_hemi_center + r_body * math.sin(math.radians(45.0)),
    )
    p5 = FreeCAD.Vector(0.0, 0.0, z_end)

    edges = [
        Part.makeLine(p0, p1),
        Part.makeLine(p1, p2),
        Part.makeLine(p2, p3),
        Part.makeLine(p3, p4),
        Part.Arc(p4, p_mid, p5).toShape(),
        Part.makeLine(p5, p0),
    ]
    wire = Part.Wire(edges)
    face = Part.Face(wire)
    return face.revolve(FreeCAD.Vector(0.0, 0.0, 0.0), FreeCAD.Vector(0.0, 0.0, 1.0), 360.0)


def build_p24(doc=None):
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

    # 1. CO2 Housing Sleeve (6061-T6 Al, Z = 960.00 -> 1048.00 mm)
    flange = Part.makeCylinder(
        p["flange_od"] / 2.0,
        p["flange_z1"] - p["flange_z0"],
        FreeCAD.Vector(0.0, 0.0, p["flange_z0"]),
        FreeCAD.Vector(0.0, 0.0, 1.0),
    )
    barrel = Part.makeCylinder(
        p["barrel_od"] / 2.0,
        p["barrel_z1"] - p["barrel_z0"],
        FreeCAD.Vector(0.0, 0.0, p["barrel_z0"]),
        FreeCAD.Vector(0.0, 0.0, 1.0),
    )
    sleeve_outer = flange.fuse(barrel).removeSplitter()

    sleeve_cutters = [
        # Central striker guide bore (Z = 960.00 -> 966.00)
        Part.makeCylinder(
            p["striker_bore_id"] / 2.0,
            p["flange_z1"] - p["flange_z0"] + 2.0,
            FreeCAD.Vector(0.0, 0.0, p["flange_z0"] - 1.0),
            FreeCAD.Vector(0.0, 0.0, 1.0),
        ),
        # Viton neck face O-ring gland (Z = 966.00 -> 968.00, ID 12.10 mm)
        Part.makeCylinder(
            p["oring_gland_id"] / 2.0,
            p["oring_gland_z1"] - p["oring_gland_z0"] + 0.5,
            FreeCAD.Vector(0.0, 0.0, p["oring_gland_z0"]),
            FreeCAD.Vector(0.0, 0.0, 1.0),
        ),
        # Main cartridge chamber bore (Z = 968.00 -> 1043.00, ID 19.20 mm)
        Part.makeCylinder(
            p["barrel_id"] / 2.0,
            p["cap_z0"] - p["oring_gland_z1"] + 1.0,
            FreeCAD.Vector(0.0, 0.0, p["oring_gland_z1"]),
            FreeCAD.Vector(0.0, 0.0, 1.0),
        ),
        # Rear cap mating bore (Z = 1043.00 -> 1048.00, ID 22.20 mm)
        Part.makeCylinder(
            p["barrel_thread_bore_id"] / 2.0,
            p["barrel_z1"] - p["cap_z0"] + 1.0,
            FreeCAD.Vector(0.0, 0.0, p["cap_z0"]),
            FreeCAD.Vector(0.0, 0.0, 1.0),
        ),
    ]

    # 4x M4 flange bolt clearance holes on Ø38.00 mm BCD @ 45, 135, 225, 315 deg
    bolt_r = p["bolt_bcd"] / 2.0
    for az in p["bolt_azimuths_deg"]:
        rad = math.radians(az)
        bx = bolt_r * math.cos(rad)
        by = bolt_r * math.sin(rad)
        sleeve_cutters.append(
            Part.makeCylinder(
                p["bolt_hole_dia"] / 2.0,
                p["flange_z1"] - p["flange_z0"] + 2.0,
                FreeCAD.Vector(bx, by, p["flange_z0"] - 1.0),
                FreeCAD.Vector(0.0, 0.0, 1.0),
            )
        )

    # 4x Ø5.00 mm radial gas outlet ports at Z = 969.00 mm (0, 90, 180, 270 deg)
    # Start at R = 8.5 mm outward to R = 16.0 mm (cleanly through barrel wall R=9.6->14.0, well clear of O-ring R<=6.0)
    for az in p["vent_azimuths_deg"]:
        rad = math.radians(az)
        vx = math.cos(rad)
        vy = math.sin(rad)
        sleeve_cutters.append(
            Part.makeCylinder(
                p["vent_dia"] / 2.0,
                8.0,
                FreeCAD.Vector(8.5 * vx, 8.5 * vy, p["vent_z"]),
                FreeCAD.Vector(vx, vy, 0.0),
            )
        )

    sleeve_shape = sleeve_outer.cut(Part.makeCompound(sleeve_cutters)).removeSplitter()

    # 2. Rear Clamping Screw-Cap (6061-T6 Al, Z = 1043.00 -> 1055.00 mm)
    cap_lip = Part.makeCylinder(
        p["cap_thread_lip_od"] / 2.0,
        p["cap_collar_z0"] - p["cap_z0"],
        FreeCAD.Vector(0.0, 0.0, p["cap_z0"]),
        FreeCAD.Vector(0.0, 0.0, 1.0),
    )
    cap_collar = Part.makeCylinder(
        p["cap_od"] / 2.0,
        p["cap_hex_z0"] - p["cap_collar_z0"],
        FreeCAD.Vector(0.0, 0.0, p["cap_collar_z0"]),
        FreeCAD.Vector(0.0, 0.0, 1.0),
    )
    cap_hex = _make_hex_prism(
        p["cap_hex_z0"],
        p["cap_z1"] - p["cap_hex_z0"],
        p["cap_hex_af"],
    )
    cap_outer = cap_lip.fuse([cap_collar, cap_hex]).removeSplitter()
    cap_cavity = Part.makeCylinder(
        p["cap_inner_id"] / 2.0,
        p["cap_seat_z"] - p["cap_z0"] + 1.0,
        FreeCAD.Vector(0.0, 0.0, p["cap_z0"] - 1.0),
        FreeCAD.Vector(0.0, 0.0, 1.0),
    )
    cap_shape = cap_outer.cut(cap_cavity).removeSplitter()

    # 3. Viton Neck Face O-Ring (ID 8.00 x CS 2.00 mm -> major_r = 5.00, minor_r = 1.00 @ Z = 967.00)
    oring_major_r = (p["oring_id"] + p["oring_cs"]) / 2.0
    oring_minor_r = p["oring_cs"] / 2.0
    oring_shape = Part.makeTorus(
        oring_major_r,
        oring_minor_r,
        FreeCAD.Vector(0.0, 0.0, p["oring_z_center"]),
        FreeCAD.Vector(0.0, 0.0, 1.0),
    )

    # 4. 12g Unthreaded CO2 Cartridge Reference Solid (Z = 968.00 -> 1051.00 mm)
    cart_shape = _make_co2_cartridge(p)

    # Create named FreeCAD objects
    specs = [
        ("P24_CO2_HousingSleeve_Al", sleeve_shape, p["al_density_g_cm3"], p["al_color_rgb"], 0, None),
        ("P24_CO2_RearClampCap_Al", cap_shape, p["al_density_g_cm3"], p["cap_color_rgb"], 0, None),
        ("P24_VitonNeckORing", oring_shape, p["viton_density_g_cm3"], p["viton_color_rgb"], 0, None),
        ("P24_CO2_Cartridge_12g_Ref", cart_shape, None, p["cart_color_rgb"], 25, p["cart_ref_mass_g"]),
    ]

    objs = []
    al_mass_g = 0.0
    total_mass_g = 0.0
    for name, shp, dens, rgb, transp, fixed_mass in specs:
        assert shp.isValid(), f"OCCT Shape INVALID for {name}!"
        assert len(shp.Solids) == 1, f"Expected 1 closed solid for {name}, got {len(shp.Solids)}!"
        obj = doc.addObject("Part::Feature", name)
        obj.Label = name
        obj.Shape = shp
        if FreeCAD.GuiUp:
            obj.ViewObject.ShapeColor = rgb
            obj.ViewObject.Transparency = transp
        objs.append(obj)

        bb = shp.BoundBox
        vol_cm3 = shp.Volume / 1000.0
        mass_g = fixed_mass if fixed_mass is not None else (vol_cm3 * dens)
        if dens == p["al_density_g_cm3"]:
            al_mass_g += mass_g
        total_mass_g += mass_g
        print(
            f"CADCHECK|{name}|valid={shp.isValid()}|solids={len(shp.Solids)}"
            f"|X=[{bb.XMin:.2f},{bb.XMax:.2f}]|Y=[{bb.YMin:.2f},{bb.YMax:.2f}]|Z=[{bb.ZMin:.2f},{bb.ZMax:.2f}]"
            f"|vol_cm3={vol_cm3:.2f}|mass_g={mass_g:.1f}"
        )

    doc.recompute()

    # Internal pairwise zero-clash verification
    for i in range(len(objs)):
        for j in range(i + 1, len(objs)):
            ov = objs[i].Shape.common(objs[j].Shape).Volume
            assert ov < 0.05, f"Internal clash between {objs[i].Name} and {objs[j].Name}: {ov:.3f} mm^3"

    # Bounding box & clearance assertions
    bb_all = Part.makeCompound([o.Shape for o in objs]).BoundBox
    assert abs(bb_all.ZMin - p["z_min"]) < 0.05, f"ZMin mismatch: {bb_all.ZMin:.3f}"
    assert abs(bb_all.ZMax - p["z_max"]) < 0.05, f"ZMax mismatch: {bb_all.ZMax:.3f}"

    eyebolt_gap = (p["p15_eyebolt_r"] - p["p15_eyebolt_collar_r"]) - (p["flange_od"] / 2.0)
    chute_gap = p["p27_main_chute_z0"] - bb_all.ZMax
    assert eyebolt_gap >= 15.0, f"Flange too close to P15 eye-bolt collar: {eyebolt_gap:.2f} mm"
    assert chute_gap >= 15.0, f"CO2 sleeve aft tip too close to Main Parachute: {chute_gap:.2f} mm"

    print(
        f"SUMMARY|{p['part_id']}|al_mass_g={al_mass_g:.1f}|total_mass_g={total_mass_g:.1f}"
        f"|Z=[{bb_all.ZMin:.2f},{bb_all.ZMax:.2f}]|eyebolt_gap={eyebolt_gap:.2f}mm"
        f"|chute_gap={chute_gap:.2f}mm|internal_clashes=0"
    )

    os.makedirs(os.path.dirname(FCSTD_PATH), exist_ok=True)
    os.makedirs(os.path.dirname(STEP_PATH), exist_ok=True)
    doc.saveAs(FCSTD_PATH)
    Part.export(objs, STEP_PATH)
    print(f"SAVED|{FCSTD_PATH}")
    print(f"EXPORTED|{STEP_PATH}")
    return objs


if __name__ == "__main__":
    build_p24()

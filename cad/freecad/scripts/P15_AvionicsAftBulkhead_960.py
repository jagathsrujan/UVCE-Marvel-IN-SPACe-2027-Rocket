"""
UVCE Marvel — IN-SPACe Model Rocketry 2027 (Rev 2.2)
Stage C | Part 15: P15_AvionicsAftBulkhead_960

Coordinate System (Global Rule 1):
  Origin (0, 0, 0) = Nose Cone external tip (Z = 0.00 mm)
  +Z = Aft axis
  Bulkhead Disc (Birch Ply)   : Z = 950.00 -> 960.00 mm, OD 153.00 mm (0.15 mm slip fit in 153.3 mm G10 Coupler)
  Central CO2 Hub (6061-T6 Al): Z = 950.00 -> 960.00 mm, OD 46.00 mm, Ø6.10 mm bore + Ø9.00x2.00 mm Viton O-ring groove
  Viton Shaft O-Ring          : ID 6.00 x CS 1.50 mm seated at Z = 955.00 mm (Rule 9 pressure boundary seal)
  DIN 580 M8 Forged Eye-Bolt  : (X = 48.00, Y = 0.00), Collar Z = 960..966, Ring Z = 960..996 (h = 36 mm, OD 36 / ID 20)

Phase II Onshape ShapeForge Mate Connectors (Global Rule 12):
  MC_AVIONICS_AFT : origin=(0.00, 0.00, 950.00), normal=(0.0, 0.0, 1.0) [+Z]
  MC_CO2_MOUNT    : origin=(0.00, 0.00, 960.00), normal=(0.0, 0.0, 1.0) [+Z]
  MC_EYEBOLT_SEAT : origin=(48.00, 0.00, 960.00), normal=(0.0, 0.0, 1.0) [+Z]
"""

import math
import os
import FreeCAD
import Part

PARAMS = {
    "part_id": "P15_AvionicsAftBulkhead_960",
    # Main Birch Plywood Disc (fits inside 153.30 mm ID G10 coupler)
    "z_min": 950.00,
    "z_max": 960.00,
    "thickness": 10.00,
    "disc_od": 153.00,
    "disc_r": 76.50,
    "ply_density_g_cm3": 0.63,
    "ply_color_rgb": (0.78, 0.60, 0.38),
    # Central 6061-T6 Al CO2 Striker & Sleeve Hub Insert
    "hub_od": 46.00,
    "hub_r": 23.00,
    "al_density_g_cm3": 2.70,
    "al_color_rgb": (0.72, 0.76, 0.82),
    "striker_bore_dia": 6.10,
    # Internal Viton shaft O-ring gland (ID 6.0 x CS 1.5 mm -> groove Ø9.00 x 2.00 mm @ Z = 954..956)
    "oring_groove_dia": 9.00,
    "oring_groove_w": 2.00,
    "oring_z_center": 955.00,
    "oring_id": 6.00,
    "oring_cs": 1.50,
    "viton_density_g_cm3": 1.85,
    "viton_color_rgb": (0.14, 0.14, 0.16),
    # 4x M4 CO2 housing flange bolt holes on Ø38.00 mm BCD (45, 135, 225, 315 deg)
    "co2_bolt_bcd": 38.00,
    "co2_bolt_r": 19.00,
    "co2_bolt_dia": 4.30,
    "co2_bolt_azimuths_deg": (45.0, 135.0, 225.0, 315.0),
    # 2x M6 Avionics Sled rail holes (90, 270 deg @ r = 65.00 mm — matches Part 14 exact)
    "sled_hole_dia": 6.40,
    "sled_r": 65.00,
    "sled_azimuths_deg": (90.0, 270.0),
    # 1x DIN 580 M8 Forged Recovery Eye-Bolt (0 deg @ r = 48.00 mm)
    "eyebolt_r": 48.00,
    "eyebolt_azimuth_deg": 0.0,
    "eyebolt_hole_dia": 8.40,
    "eyebolt_shank_dia": 8.00,
    "eyebolt_shank_z_min": 942.00,
    "eyebolt_collar_dia": 20.00,
    "eyebolt_collar_h": 6.00,
    "eyebolt_ring_od": 36.00,
    "eyebolt_ring_id": 20.00,
    "eyebolt_ring_cs": 8.00,
    "eyebolt_total_h": 36.00,  # DIN 580 M8: h = 36.0 mm above collar seat (Z = 960 -> 996 mm)
    "eyebolt_washer_od": 20.00,
    "eyebolt_washer_t": 1.60,
    "eyebolt_nut_af": 13.00,
    "eyebolt_nut_h": 6.50,
    "ss_density_g_cm3": 7.85,
    "ss_color_rgb": (0.42, 0.45, 0.50),
    # Reference clearance check against Part 26 CO2 Diffuser (OD 45.0 -> R = 22.5 mm)
    "diffuser_ref_r": 22.50,
}

WORKSPACE_ROOT = "/Users/jagathsrujan/Documents/internal model rocketry comepetetion 2027 uvce"
FCSTD_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/parts/P15_AvionicsAftBulkhead_960.FCStd")
STEP_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/step/P15_AvionicsAftBulkhead_960.step")


def _make_hex_prism(cx, cy, z_start, height, across_flats):
    r_circum = across_flats / math.sqrt(3.0)
    pts = []
    for k in range(6):
        ang = math.radians(60.0 * k)
        pts.append(FreeCAD.Vector(cx + r_circum * math.cos(ang), cy + r_circum * math.sin(ang), z_start))
    pts.append(pts[0])
    wire = Part.makePolygon(pts)
    face = Part.Face(wire)
    return face.extrude(FreeCAD.Vector(0.0, 0.0, height))


def build_p15(doc=None):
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

    z0 = p["z_min"]
    z1 = p["z_max"]
    t = p["thickness"]

    # 1. Birch Plywood Bulkhead Disc (Z = 950 -> 960, OD 153.00, central Ø46.00 hub bore)
    disc_outer = Part.makeCylinder(p["disc_r"], t, FreeCAD.Vector(0.0, 0.0, z0), FreeCAD.Vector(0.0, 0.0, 1.0))
    disc_cutters = [
        # Central Ø46.00 mm bore for Al CO2 hub insert
        Part.makeCylinder(p["hub_r"], t + 2.0, FreeCAD.Vector(0.0, 0.0, z0 - 1.0), FreeCAD.Vector(0.0, 0.0, 1.0)),
    ]
    # 2x Ø6.40 mm M6 sled rail holes (90, 270 deg @ r = 65.0 mm)
    for az in p["sled_azimuths_deg"]:
        rad = math.radians(az)
        cx = p["sled_r"] * math.cos(rad)
        cy = p["sled_r"] * math.sin(rad)
        disc_cutters.append(
            Part.makeCylinder(
                p["sled_hole_dia"] / 2.0, t + 2.0, FreeCAD.Vector(cx, cy, z0 - 1.0), FreeCAD.Vector(0.0, 0.0, 1.0)
            )
        )
    # 1x Ø8.40 mm M8 recovery eye-bolt bore (0 deg @ r = 48.0 mm)
    eb_rad = math.radians(p["eyebolt_azimuth_deg"])
    eb_x = p["eyebolt_r"] * math.cos(eb_rad)
    eb_y = p["eyebolt_r"] * math.sin(eb_rad)
    disc_cutters.append(
        Part.makeCylinder(
            p["eyebolt_hole_dia"] / 2.0, t + 2.0, FreeCAD.Vector(eb_x, eb_y, z0 - 1.0), FreeCAD.Vector(0.0, 0.0, 1.0)
        )
    )
    disc_shape = disc_outer.cut(Part.makeCompound(disc_cutters)).removeSplitter()

    # 2. Central 6061-T6 Al CO2 Hub Insert (Z = 950 -> 960, OD 46.00)
    hub_outer = Part.makeCylinder(p["hub_r"], t, FreeCAD.Vector(0.0, 0.0, z0), FreeCAD.Vector(0.0, 0.0, 1.0))
    hub_cutters = [
        # Central Ø6.10 mm striker shaft bore
        Part.makeCylinder(
            p["striker_bore_dia"] / 2.0, t + 2.0, FreeCAD.Vector(0.0, 0.0, z0 - 1.0), FreeCAD.Vector(0.0, 0.0, 1.0)
        ),
        # Internal Viton shaft O-ring groove (Ø9.00 x 2.00 mm centered at Z = 955.0)
        Part.makeCylinder(
            p["oring_groove_dia"] / 2.0,
            p["oring_groove_w"],
            FreeCAD.Vector(0.0, 0.0, p["oring_z_center"] - p["oring_groove_w"] / 2.0),
            FreeCAD.Vector(0.0, 0.0, 1.0),
        ),
    ]
    # 4x Ø4.30 mm M4 CO2 housing bolt holes on Ø38.00 mm BCD @ 45, 135, 225, 315 deg
    for az in p["co2_bolt_azimuths_deg"]:
        rad = math.radians(az)
        cx = p["co2_bolt_r"] * math.cos(rad)
        cy = p["co2_bolt_r"] * math.sin(rad)
        hub_cutters.append(
            Part.makeCylinder(
                p["co2_bolt_dia"] / 2.0, t + 2.0, FreeCAD.Vector(cx, cy, z0 - 1.0), FreeCAD.Vector(0.0, 0.0, 1.0)
            )
        )
    hub_shape = hub_outer.cut(Part.makeCompound(hub_cutters)).removeSplitter()

    # 3. Viton Shaft O-Ring (ID 6.0 x CS 1.5 mm -> major_r = 3.75, minor_r = 0.75 @ Z = 955.0)
    oring_major_r = (p["oring_id"] + p["oring_cs"]) / 2.0
    oring_minor_r = p["oring_cs"] / 2.0
    oring_shape = Part.makeTorus(
        oring_major_r,
        oring_minor_r,
        FreeCAD.Vector(0.0, 0.0, p["oring_z_center"]),
        FreeCAD.Vector(0.0, 0.0, 1.0),
    )

    # 4. DIN 580 M8 Forged Recovery Eye-Bolt + Forward Washer & Hex Nut at (X = 48.0, Y = 0.0)
    # Orient eye torus in Y-Z plane (axis +X) so it maximizes radial clearance to central Ø45 CO2 diffuser
    shank = Part.makeCylinder(
        p["eyebolt_shank_dia"] / 2.0,
        z1 - p["eyebolt_shank_z_min"] + 1.0,
        FreeCAD.Vector(eb_x, eb_y, p["eyebolt_shank_z_min"]),
        FreeCAD.Vector(0.0, 0.0, 1.0),
    )
    collar = Part.makeCylinder(
        p["eyebolt_collar_dia"] / 2.0,
        p["eyebolt_collar_h"],
        FreeCAD.Vector(eb_x, eb_y, z1),
        FreeCAD.Vector(0.0, 0.0, 1.0),
    )
    ring_major_r = (p["eyebolt_ring_od"] + p["eyebolt_ring_id"]) / 4.0  # 14.0 mm
    ring_minor_r = p["eyebolt_ring_cs"] / 2.0  # 4.0 mm
    ring_z_center = z1 + p["eyebolt_total_h"] - (p["eyebolt_ring_od"] / 2.0)  # 960 + 36 - 18 = 978.0 mm
    eye_ring = Part.makeTorus(
        ring_major_r,
        ring_minor_r,
        FreeCAD.Vector(eb_x, eb_y, ring_z_center),
        FreeCAD.Vector(1.0, 0.0, 0.0),
    )
    # Forward M8 fender washer (Z = 948.4 -> 950.0) and M8 hex nut (Z = 941.9 -> 948.4)
    washer = Part.makeCylinder(
        p["eyebolt_washer_od"] / 2.0,
        p["eyebolt_washer_t"],
        FreeCAD.Vector(eb_x, eb_y, z0 - p["eyebolt_washer_t"]),
        FreeCAD.Vector(0.0, 0.0, 1.0),
    )
    nut = _make_hex_prism(
        eb_x,
        eb_y,
        z0 - p["eyebolt_washer_t"] - p["eyebolt_nut_h"],
        p["eyebolt_nut_h"],
        p["eyebolt_nut_af"],
    )
    eyebolt_shape = shank.fuse([collar, eye_ring, washer, nut]).removeSplitter()

    # Create named FreeCAD objects
    specs = [
        ("P15_BulkheadDisc_Ply", disc_shape, p["ply_density_g_cm3"], p["ply_color_rgb"]),
        ("P15_CO2HubInsert_Al", hub_shape, p["al_density_g_cm3"], p["al_color_rgb"]),
        ("P15_VitonShaftORing", oring_shape, p["viton_density_g_cm3"], p["viton_color_rgb"]),
        ("P15_RecoveryEyeBolt_M8_SS", eyebolt_shape, p["ss_density_g_cm3"], p["ss_color_rgb"]),
    ]
    objs = []
    total_mass = 0.0
    for name, shp, dens, rgb in specs:
        assert shp.isValid(), f"OCCT Shape INVALID for {name}!"
        assert len(shp.Solids) == 1, f"Expected 1 closed solid for {name}, got {len(shp.Solids)}!"
        obj = doc.addObject("Part::Feature", name)
        obj.Label = name
        obj.Shape = shp
        if FreeCAD.GuiUp:
            obj.ViewObject.ShapeColor = rgb
            obj.ViewObject.Transparency = 0
        objs.append(obj)

        bb = shp.BoundBox
        vol_cm3 = shp.Volume / 1000.0
        mass_g = vol_cm3 * dens
        total_mass += mass_g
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

    # Clearance assertions
    collar_to_diffuser = (p["eyebolt_r"] - p["eyebolt_collar_dia"] / 2.0) - p["diffuser_ref_r"]
    ring_to_diffuser = (p["eyebolt_r"] - p["eyebolt_ring_cs"] / 2.0) - p["diffuser_ref_r"]
    coupler_gap = 76.65 - p["disc_r"]
    assert collar_to_diffuser >= 15.0, f"Eye-bolt collar too close to CO2 diffuser: {collar_to_diffuser:.2f} mm"
    assert coupler_gap >= 0.10, f"Disc OD too tight for G10 coupler: {coupler_gap:.2f} mm"

    print(
        f"SUMMARY|{p['part_id']}|total_mass_g={total_mass:.1f}"
        f"|collar_to_diffuser={collar_to_diffuser:.2f}mm|ring_to_diffuser={ring_to_diffuser:.2f}mm"
        f"|coupler_radial_gap={coupler_gap:.2f}mm|internal_clashes=0"
    )

    os.makedirs(os.path.dirname(FCSTD_PATH), exist_ok=True)
    os.makedirs(os.path.dirname(STEP_PATH), exist_ok=True)
    doc.saveAs(FCSTD_PATH)
    Part.export(objs, STEP_PATH)
    print(f"SAVED|{FCSTD_PATH}")
    print(f"EXPORTED|{STEP_PATH}")
    return objs


if __name__ == "__main__":
    build_p15()

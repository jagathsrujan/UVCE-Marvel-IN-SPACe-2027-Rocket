"""
UVCE Marvel — IN-SPACe Model Rocketry 2027 (Rev 2.2)
Stage C | Part 14: P14_PayloadAftBulkhead_750

Coordinate System (Global Rule 1):
  Origin (0, 0, 0) = Nose Cone external tip (Z = 0.00 mm)
  +Z = Aft axis
  Forward spring bosses: Z = 747.00 -> 750.00 mm
  Main bulkhead disc   : Z = 750.00 -> 760.00 mm (OD 156.60 mm, seats inside 157.0 mm Upper PVC)
  Aft pilot step       : Z = 760.00 -> 764.00 mm (OD 153.00 mm, slip-fits inside 153.3 mm G10 Coupler)
  Aft cam-ring pocket  : Z = 758.00 -> 764.00 mm (Ø46.00 mm × 6.00 mm deep for Part 20 Cam-Ring)

Phase II Onshape ShapeForge Mate Connectors (Global Rule 12):
  MC_PAYLOAD_FLOOR : origin=(0.00, 0.00, 750.00), normal=(0.0, 0.0, 1.0) [+Z]
  MC_COUPLER_SEAT  : origin=(0.00, 0.00, 760.00), normal=(0.0, 0.0, 1.0) [+Z]
  MC_CAM_POCKET    : origin=(0.00, 0.00, 758.00), normal=(0.0, 0.0, 1.0) [+Z]
  MC_AFT_FACE      : origin=(0.00, 0.00, 764.00), normal=(0.0, 0.0, 1.0) [+Z]
"""

import math
import os
import FreeCAD
import Part

PARAMS = {
    "part_id": "P14_PayloadAftBulkhead_750",
    "material": "Birch Plywood",
    "density_g_cm3": 0.63,
    "color_rgb": (0.78, 0.60, 0.38),
    "transparency": 0,
    # Main disc (seats inside Upper PVC ID=157.00 mm with 0.20 mm radial clearance)
    "z_main_min": 750.00,
    "z_main_max": 760.00,
    "main_od": 156.60,
    "main_r": 78.30,
    # Aft pilot step (slip-fits inside G10 Coupler ID=153.30 mm with 0.15 mm radial clearance)
    "z_step_min": 760.00,
    "z_step_max": 764.00,
    "step_od": 153.00,
    "step_r": 76.50,
    "step_chamfer": 0.50,
    # Central Phase 2 bayonet through-bore & aft cam-ring recess
    "bayonet_bore_dia": 36.00,
    "cam_pocket_dia": 46.00,
    "cam_pocket_z_min": 758.00,
    "cam_pocket_z_max": 764.00,
    # 3x Phase 2 helical spring alignment bosses on forward face (0, 120, 240 deg @ r=46.0 mm)
    "spring_boss_dia": 20.00,
    "spring_boss_h": 3.00,
    "spring_boss_z_min": 747.00,
    "spring_boss_r": 46.00,
    "spring_boss_azimuths_deg": (0.0, 120.0, 240.0),
    # 3x M5 boost hard-stop pillar mount through-holes (60, 180, 300 deg @ r=62.0 mm)
    "hardstop_hole_dia": 5.30,
    "hardstop_r": 62.00,
    "hardstop_azimuths_deg": (60.0, 180.0, 300.0),
    # 2x M6 avionics sled all-thread rod through-holes (90, 270 deg @ r=65.0 mm)
    "sled_hole_dia": 6.40,
    "sled_r": 65.00,
    "sled_azimuths_deg": (90.0, 270.0),
    # 1x FFC wire pass-through grommet hole (0 deg @ r=68.0 mm)
    "ffc_hole_dia": 8.00,
    "ffc_r": 68.00,
    "ffc_azimuth_deg": 0.0,
}

WORKSPACE_ROOT = "/Users/jagathsrujan/Documents/internal model rocketry comepetetion 2027 uvce"
FCSTD_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/parts/P14_PayloadAftBulkhead_750.FCStd")
STEP_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/step/P14_PayloadAftBulkhead_750.step")


def build_p14(doc=None):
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

    z0 = p["z_main_min"]
    z1 = p["z_main_max"]
    z2 = p["z_step_max"]
    total_h = z2 - z0  # 14.00 mm

    # 1. Main disc (Z = 750 -> 760, OD 156.60) + Aft pilot step (Z = 760 -> 764, OD 153.00)
    main_disc = Part.makeCylinder(
        p["main_r"], z1 - z0, FreeCAD.Vector(0.0, 0.0, z0), FreeCAD.Vector(0.0, 0.0, 1.0)
    )
    pilot_step = Part.makeCylinder(
        p["step_r"], z2 - z1, FreeCAD.Vector(0.0, 0.0, z1), FreeCAD.Vector(0.0, 0.0, 1.0)
    )

    # Apply 0.50 mm x 45 deg lead-in chamfer on outer aft rim of pilot step (Z = 764.00, R = 76.50)
    chamfer_edges = []
    for edge in pilot_step.Edges:
        if isinstance(edge.Curve, Part.Circle):
            if abs(edge.Curve.Center.z - z2) < 0.05 and abs(edge.Curve.Radius - p["step_r"]) < 0.05:
                chamfer_edges.append(edge)
    if chamfer_edges:
        pilot_step = pilot_step.makeChamfer(p["step_chamfer"], chamfer_edges)

    shape = main_disc.fuse(pilot_step)

    # 2. Add 3x Phase 2 spring alignment bosses on forward face (Z = 747.0 -> 750.0, Ø20.0 mm)
    for az in p["spring_boss_azimuths_deg"]:
        rad = math.radians(az)
        cx = p["spring_boss_r"] * math.cos(rad)
        cy = p["spring_boss_r"] * math.sin(rad)
        boss = Part.makeCylinder(
            p["spring_boss_dia"] / 2.0,
            p["spring_boss_h"] + 0.5,  # 0.5 mm overlap into main disc for clean boolean fuse
            FreeCAD.Vector(cx, cy, p["spring_boss_z_min"]),
            FreeCAD.Vector(0.0, 0.0, 1.0),
        )
        shape = shape.fuse(boss)

    # 3. Cut central Ø36.00 mm bayonet through-bore + aft Ø46.00 x 6.00 mm cam-ring pocket (Z = 758 -> 764)
    cutters = [
        Part.makeCylinder(
            p["bayonet_bore_dia"] / 2.0,
            total_h + 4.0,
            FreeCAD.Vector(0.0, 0.0, z0 - 2.0),
            FreeCAD.Vector(0.0, 0.0, 1.0),
        ),
        Part.makeCylinder(
            p["cam_pocket_dia"] / 2.0,
            (p["cam_pocket_z_max"] - p["cam_pocket_z_min"]) + 2.0,
            FreeCAD.Vector(0.0, 0.0, p["cam_pocket_z_min"]),
            FreeCAD.Vector(0.0, 0.0, 1.0),
        ),
    ]

    # 4. Cut 3x Ø5.30 mm M5 boost hard-stop pillar holes (60, 180, 300 deg @ r = 62.0 mm)
    for az in p["hardstop_azimuths_deg"]:
        rad = math.radians(az)
        cx = p["hardstop_r"] * math.cos(rad)
        cy = p["hardstop_r"] * math.sin(rad)
        cutters.append(
            Part.makeCylinder(
                p["hardstop_hole_dia"] / 2.0,
                total_h + 4.0,
                FreeCAD.Vector(cx, cy, z0 - 2.0),
                FreeCAD.Vector(0.0, 0.0, 1.0),
            )
        )

    # 5. Cut 2x Ø6.40 mm M6 avionics sled rail holes (90, 270 deg @ r = 65.0 mm)
    for az in p["sled_azimuths_deg"]:
        rad = math.radians(az)
        cx = p["sled_r"] * math.cos(rad)
        cy = p["sled_r"] * math.sin(rad)
        cutters.append(
            Part.makeCylinder(
                p["sled_hole_dia"] / 2.0,
                total_h + 4.0,
                FreeCAD.Vector(cx, cy, z0 - 2.0),
                FreeCAD.Vector(0.0, 0.0, 1.0),
            )
        )

    # 6. Cut 1x Ø8.00 mm FFC wire pass-through grommet hole (0 deg @ r = 68.0 mm)
    rad_ffc = math.radians(p["ffc_azimuth_deg"])
    cx_ffc = p["ffc_r"] * math.cos(rad_ffc)
    cy_ffc = p["ffc_r"] * math.sin(rad_ffc)
    cutters.append(
        Part.makeCylinder(
            p["ffc_hole_dia"] / 2.0,
            total_h + 4.0,
            FreeCAD.Vector(cx_ffc, cy_ffc, z0 - 2.0),
            FreeCAD.Vector(0.0, 0.0, 1.0),
        )
    )

    cut_compound = Part.makeCompound(cutters)
    shape = shape.cut(cut_compound).removeSplitter()

    # Add object to document
    obj = doc.addObject("Part::Feature", p["part_id"])
    obj.Label = p["part_id"]
    obj.Shape = shape
    doc.recompute()

    if FreeCAD.GuiUp:
        obj.ViewObject.ShapeColor = p["color_rgb"]
        obj.ViewObject.Transparency = p["transparency"]

    # Mandatory Rule 4 CADCHECK verification
    assert shape.isValid(), "OCCT Shape INVALID!"
    assert len(shape.Solids) == 1, f"Expected 1 closed solid, got {len(shape.Solids)}!"
    bb = shape.BoundBox
    assert abs(bb.XMin - (-p["main_r"])) < 0.05 and abs(bb.XMax - p["main_r"]) < 0.05, f"X BB mismatch: {bb}"
    assert abs(bb.YMin - (-p["main_r"])) < 0.05 and abs(bb.YMax - p["main_r"]) < 0.05, f"Y BB mismatch: {bb}"
    assert abs(bb.ZMin - p["spring_boss_z_min"]) < 0.05, f"ZMin mismatch: {bb.ZMin}"
    assert abs(bb.ZMax - p["z_step_max"]) < 0.05, f"ZMax mismatch: {bb.ZMax}"

    # Verify clearance margins
    ffc_to_boss_gap = (p["ffc_r"] - p["ffc_hole_dia"] / 2.0) - (p["spring_boss_r"] + p["spring_boss_dia"] / 2.0)
    ffc_to_step_wall = p["step_r"] - (p["ffc_r"] + p["ffc_hole_dia"] / 2.0)
    assert ffc_to_boss_gap >= 7.5, f"FFC hole too close to 0-deg spring boss: {ffc_to_boss_gap:.2f} mm"
    assert ffc_to_step_wall >= 4.0, f"FFC hole too close to pilot step OD: {ffc_to_step_wall:.2f} mm"

    vol_cm3 = shape.Volume / 1000.0
    mass_g = vol_cm3 * p["density_g_cm3"]
    print(
        f"CADCHECK|{p['part_id']}|valid={shape.isValid()}|solids={len(shape.Solids)}"
        f"|X=[{bb.XMin:.2f},{bb.XMax:.2f}]|Y=[{bb.YMin:.2f},{bb.YMax:.2f}]|Z=[{bb.ZMin:.2f},{bb.ZMax:.2f}]"
        f"|vol_cm3={vol_cm3:.2f}|mass_g={mass_g:.1f}"
    )
    print(
        f"CLEARANCES|ffc_to_boss={ffc_to_boss_gap:.2f}mm|ffc_to_step_wall={ffc_to_step_wall:.2f}mm"
        f"|pvc_radial_gap={78.50 - p['main_r']:.2f}mm|coupler_radial_gap={76.65 - p['step_r']:.2f}mm"
    )

    os.makedirs(os.path.dirname(FCSTD_PATH), exist_ok=True)
    os.makedirs(os.path.dirname(STEP_PATH), exist_ok=True)
    doc.saveAs(FCSTD_PATH)
    Part.export([obj], STEP_PATH)
    print(f"SAVED|{FCSTD_PATH}")
    print(f"EXPORTED|{STEP_PATH}")
    return obj


if __name__ == "__main__":
    build_p14()

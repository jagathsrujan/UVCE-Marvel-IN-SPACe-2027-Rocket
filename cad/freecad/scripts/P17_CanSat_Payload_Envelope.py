"""
UVCE Marvel — IN-SPACe Model Rocketry 2027 (Rev 2.2)
Stage D | Part 17: P17_CanSat_Payload_Envelope

Coordinate System (Global Rule 1):
  Origin (0, 0, 0) = Nose Cone external tip (Z = 0.00 mm)
  +Z = Aft axis
  Payload Envelope : Z = 315.00 -> 715.00 mm (Length 400.00 mm, OD 150.00 mm / R = 75.00 mm)
  End Chamfers     : 1.00 mm x 45 deg at Z = 315.00 mm and Z = 715.00 mm
  Reference Mass   : 1000.0 g exact (fixed payload specification)

Clearances:
  - Radial to Upper PVC ID (R = 78.50 mm)      : +3.50 mm
  - Radial to 3x PTFE Glide Strips (R = 77.50) : +2.50 mm
  - Forward gap to Nose Shoulder (Z = 300.00)  : +15.00 mm
  - Aft zone to Bulkhead 750 (Z = 750.00)      : 35.00 mm (1.00 mm gap to Pusher Plate @ Z=716.00)

Phase II Onshape ShapeForge Mate Connectors (Global Rule 12):
  MC_FWD_FACE : origin=(0.00, 0.00, 315.00), normal=(0.0, 0.0, 1.0) [+Z]
  MC_CG       : origin=(0.00, 0.00, 515.00), normal=(0.0, 0.0, 1.0) [+Z]
  MC_AFT_FACE : origin=(0.00, 0.00, 715.00), normal=(0.0, 0.0, 1.0) [+Z]
"""

import os
import FreeCAD
import Part

PARAMS = {
    "part_id": "P17_CanSat_Payload_Envelope",
    "material": "Reference Dummy Solid (CAN-7-USAT)",
    "fixed_mass_g": 1000.0,
    "color_rgb": (0.15, 0.45, 0.90),  # Cobalt Blue
    "transparency": 50,
    # Cylindrical envelope dimensions
    "z_min": 315.00,
    "z_max": 715.00,
    "length": 400.00,
    "od": 150.00,
    "radius": 75.00,
    "end_chamfer": 1.00,
    # Reference bay dimensions for clearance verification
    "pvc_id_r": 78.50,
    "ptfe_inner_r": 77.50,
    "nose_shoulder_z_max": 300.00,
    "bulkhead_750_z_min": 750.00,
    "pusher_plate_z_min": 716.00,
}

WORKSPACE_ROOT = "/Users/jagathsrujan/Documents/internal model rocketry comepetetion 2027 uvce"
FCSTD_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/parts/P17_CanSat_Payload_Envelope.FCStd")
STEP_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/step/P17_CanSat_Payload_Envelope.step")


def build_p17(doc=None):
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

    # 1. Main cylinder (Z = 315.00 -> 715.00 mm, R = 75.00 mm)
    cyl = Part.makeCylinder(
        p["radius"],
        p["length"],
        FreeCAD.Vector(0.0, 0.0, p["z_min"]),
        FreeCAD.Vector(0.0, 0.0, 1.0),
    )

    # 2. Apply 1.00 mm x 45 deg chamfers on both circular end edges
    end_edges = []
    for edge in cyl.Edges:
        if isinstance(edge.Curve, Part.Circle):
            if abs(edge.Curve.Center.z - p["z_min"]) < 0.05 or abs(edge.Curve.Center.z - p["z_max"]) < 0.05:
                end_edges.append(edge)
    assert len(end_edges) == 2, f"Expected 2 circular end edges, found {len(end_edges)}"
    shape = cyl.makeChamfer(p["end_chamfer"], end_edges).removeSplitter()

    # 3. Add object to document
    obj = doc.addObject("Part::Feature", p["part_id"])
    obj.Label = p["part_id"]
    obj.Shape = shape
    doc.recompute()

    if FreeCAD.GuiUp:
        obj.ViewObject.ShapeColor = p["color_rgb"]
        obj.ViewObject.Transparency = p["transparency"]

    # 4. Mandatory Rule 4 CADCHECK verification
    assert shape.isValid(), "OCCT Shape INVALID!"
    assert len(shape.Solids) == 1, f"Expected 1 closed solid, got {len(shape.Solids)}!"
    bb = shape.BoundBox
    assert abs(bb.XMin - (-p["radius"])) < 0.05 and abs(bb.XMax - p["radius"]) < 0.05, f"X BB mismatch: {bb}"
    assert abs(bb.YMin - (-p["radius"])) < 0.05 and abs(bb.YMax - p["radius"]) < 0.05, f"Y BB mismatch: {bb}"
    assert abs(bb.ZMin - p["z_min"]) < 0.05, f"ZMin mismatch: {bb.ZMin}"
    assert abs(bb.ZMax - p["z_max"]) < 0.05, f"ZMax mismatch: {bb.ZMax}"

    # Verify clearances
    pvc_radial_gap = p["pvc_id_r"] - p["radius"]
    ptfe_radial_gap = p["ptfe_inner_r"] - p["radius"]
    fwd_axial_gap = p["z_min"] - p["nose_shoulder_z_max"]
    aft_zone_len = p["bulkhead_750_z_min"] - p["z_max"]
    pusher_gap = p["pusher_plate_z_min"] - p["z_max"]
    assert abs(pvc_radial_gap - 3.50) < 0.01
    assert abs(ptfe_radial_gap - 2.50) < 0.01
    assert abs(fwd_axial_gap - 15.00) < 0.01
    assert abs(aft_zone_len - 35.00) < 0.01
    assert abs(pusher_gap - 1.00) < 0.01

    vol_cm3 = shape.Volume / 1000.0
    mass_g = p["fixed_mass_g"]
    eff_density = mass_g / vol_cm3
    print(
        f"CADCHECK|{p['part_id']}|valid={shape.isValid()}|solids={len(shape.Solids)}"
        f"|X=[{bb.XMin:.2f},{bb.XMax:.2f}]|Y=[{bb.YMin:.2f},{bb.YMax:.2f}]|Z=[{bb.ZMin:.2f},{bb.ZMax:.2f}]"
        f"|vol_cm3={vol_cm3:.2f}|mass_g={mass_g:.1f}|eff_density_g_cm3={eff_density:.4f}"
    )
    print(
        f"CLEARANCES|pvc_radial_gap={pvc_radial_gap:.2f}mm|ptfe_radial_gap={ptfe_radial_gap:.2f}mm"
        f"|fwd_gap_to_shoulder={fwd_axial_gap:.2f}mm|aft_zone={aft_zone_len:.2f}mm|gap_to_pusher={pusher_gap:.2f}mm"
    )

    os.makedirs(os.path.dirname(FCSTD_PATH), exist_ok=True)
    os.makedirs(os.path.dirname(STEP_PATH), exist_ok=True)
    doc.saveAs(FCSTD_PATH)
    Part.export([obj], STEP_PATH)
    print(f"SAVED|{FCSTD_PATH}")
    print(f"EXPORTED|{STEP_PATH}")
    return obj


if __name__ == "__main__":
    build_p17()

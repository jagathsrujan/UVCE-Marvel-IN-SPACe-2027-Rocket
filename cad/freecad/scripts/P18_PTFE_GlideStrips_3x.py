"""
UVCE Marvel — IN-SPACe Model Rocketry 2027 (Rev 2.2)
Stage D | Part 18: P18_PTFE_GlideStrips_3x

Coordinate System (Global Rule 1):
  Origin (0, 0, 0) = Nose Cone external tip (Z = 0.00 mm)
  +Z = Aft axis
  3x Conformal Arc Strips : Azimuths 0, 120, 240 deg
  Axial Span              : Z = 302.00 -> 715.00 mm (Length 413.00 mm; +2.00 mm aft of Nose Shoulder)
  Radial Envelope         : R = 77.50 -> 78.50 mm (1.00 mm thick, bonded flush to 157.00 mm PVC ID)
  Arc Width               : 12.00 mm at mean radius R=78.00 mm (+/-4.407 deg half-angle)
  End Ramps               : 3.00 mm x 15.0 deg tapered lead-in ramps at BOTH ends (Z=302..305 & 712..715)

Clearances:
  - Radial to CAN-7-USAT OD 150.0 (R=75.00) : +2.50 mm uniform radial clearance
  - Axial to Nose Cone Shoulder (Z=300.00)  : +2.00 mm
  - Angular to Static Vents (45+90k deg)    : 15.0 deg center-to-center (9.5 deg / ~13.0 mm edge-to-edge)
  - Radial to Pusher Plate OD 146 (R=73.00) : +4.50 mm

Phase II Onshape ShapeForge Mate Connectors (Global Rule 12):
  MC_CENTER    : origin=(0.00, 0.00, 508.50), normal=(0.0, 0.0, 1.0) [+Z]
  MC_STRIP_0   : origin=(78.50, 0.00, 302.00), normal=(0.0, 0.0, 1.0) [+Z]
  MC_STRIP_120 : origin=(-39.25, 67.9830, 302.00), normal=(0.0, 0.0, 1.0) [+Z]
  MC_STRIP_240 : origin=(-39.25, -67.9830, 302.00), normal=(0.0, 0.0, 1.0) [+Z]
"""

import math
import os
import FreeCAD
import Part

PARAMS = {
    "part_id": "P18_PTFE_GlideStrips_3x",
    "material": "PTFE / Virgin Teflon",
    "density_g_cm3": 2.20,
    "color_rgb": (0.94, 0.96, 0.98),  # Crisp PTFE White
    "transparency": 0,
    # Strip geometry
    "azimuths_deg": (0.0, 120.0, 240.0),
    "z_min": 302.00,
    "z_max": 715.00,
    "length": 413.00,
    "r_inner": 77.50,
    "r_outer": 78.50,
    "thickness": 1.00,
    "arc_width": 12.00,
    "ramp_len": 3.00,
    "ramp_angle_deg": 15.0,
    # Reference bay dimensions for clearance assertions
    "cansat_r": 75.00,
    "pvc_id_r": 78.50,
    "nose_shoulder_z_max": 300.00,
    "vent_azimuths_deg": (45.0, 135.0, 225.0, 315.0),
    "vent_dia": 3.00,
}

WORKSPACE_ROOT = "/Users/jagathsrujan/Documents/internal model rocketry comepetetion 2027 uvce"
FCSTD_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/parts/P18_PTFE_GlideStrips_3x.FCStd")
STEP_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/step/P18_PTFE_GlideStrips_3x.step")
P17_STEP_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/step/P17_CanSat_Payload_Envelope.step")
P02_STEP_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/step/P02_UpperBodyTube_PVC.step")


def build_p18(doc=None):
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

    r_in = p["r_inner"]
    r_out = p["r_outer"]
    r_mean = 0.5 * (r_in + r_out)
    arc_angle_deg = math.degrees(p["arc_width"] / r_mean)
    half_angle_deg = 0.5 * arc_angle_deg

    z0 = p["z_min"]
    z1 = p["z_max"]
    ramp_len = p["ramp_len"]
    # 3.0 mm x 15 deg taper: radial drop = 3.0 * tan(15 deg) = 0.8038 mm -> 0.1962 mm clean feathered tip
    ramp_drop = ramp_len * math.tan(math.radians(p["ramp_angle_deg"]))
    r_tip = r_in + ramp_drop
    assert r_tip < r_out - 0.05, f"Ramp tip {r_tip} too close to outer radius {r_out}"

    # 2D meridian profile in X-Z plane (X = radius, Z = axial station)
    pts = [
        FreeCAD.Vector(r_out, 0.0, z0),
        FreeCAD.Vector(r_out, 0.0, z1),
        FreeCAD.Vector(r_tip, 0.0, z1),
        FreeCAD.Vector(r_in, 0.0, z1 - ramp_len),
        FreeCAD.Vector(r_in, 0.0, z0 + ramp_len),
        FreeCAD.Vector(r_tip, 0.0, z0),
        FreeCAD.Vector(r_out, 0.0, z0),
    ]
    wire = Part.makePolygon(pts)
    face = Part.Face(wire)

    # Revolve by exact arc angle around +Z axis, then place at 0, 120, 240 deg
    base_strip = face.revolve(
        FreeCAD.Vector(0.0, 0.0, 0.0),
        FreeCAD.Vector(0.0, 0.0, 1.0),
        arc_angle_deg,
    )

    strips = []
    for az in p["azimuths_deg"]:
        s = base_strip.copy()
        s.rotate(FreeCAD.Vector(0.0, 0.0, 0.0), FreeCAD.Vector(0.0, 0.0, 1.0), az - half_angle_deg)
        assert s.isValid(), f"Strip at {az} deg invalid!"
        strips.append(s)

    shape = Part.makeCompound(strips)

    obj = doc.addObject("Part::Feature", p["part_id"])
    obj.Label = p["part_id"]
    obj.Shape = shape
    doc.recompute()

    if FreeCAD.GuiUp:
        obj.ViewObject.ShapeColor = p["color_rgb"]
        obj.ViewObject.Transparency = p["transparency"]

    # Mandatory Rule 4 CADCHECK verification
    assert shape.isValid(), "OCCT Compound INVALID!"
    assert len(shape.Solids) == 3, f"Expected 3 closed solids, got {len(shape.Solids)}!"
    bb = shape.BoundBox
    assert abs(bb.ZMin - z0) < 0.05, f"ZMin mismatch: {bb.ZMin}"
    assert abs(bb.ZMax - z1) < 0.05, f"ZMax mismatch: {bb.ZMax}"
    assert abs(bb.XMax - r_out) < 0.05, f"XMax mismatch: {bb.XMax} vs {r_out}"

    # Clearance & clash checks
    cansat_radial_gap = r_in - p["cansat_r"]
    shoulder_axial_gap = z0 - p["nose_shoulder_z_max"]
    assert abs(cansat_radial_gap - 2.50) < 0.01, f"CanSat radial gap mismatch: {cansat_radial_gap}"
    assert abs(shoulder_axial_gap - 2.00) < 0.01, f"Shoulder axial gap mismatch: {shoulder_axial_gap}"

    # Angular clearance to 4x static barometric vents (45, 135, 225, 315 deg)
    vent_half_deg = math.degrees((p["vent_dia"] / 2.0) / r_out)
    min_center_deg = 360.0
    min_edge_deg = 360.0
    for az in p["azimuths_deg"]:
        for vaz in p["vent_azimuths_deg"]:
            diff = abs((az - vaz + 180.0) % 360.0 - 180.0)
            min_center_deg = min(min_center_deg, diff)
            min_edge_deg = min(min_edge_deg, diff - half_angle_deg - vent_half_deg)
    assert min_center_deg >= 15.0 - 1e-6, f"Vent center angle too small: {min_center_deg}"
    assert min_edge_deg >= 9.0, f"Vent edge clearance too small: {min_edge_deg}"

    # Direct OCCT boolean clash check against P17 and P02 if STEP files exist
    clash_p17 = 0.0
    if os.path.exists(P17_STEP_PATH):
        p17_shape = Part.read(P17_STEP_PATH)
        clash_p17 = shape.common(p17_shape).Volume
        assert clash_p17 < 0.01, f"Clash with P17 CanSat: {clash_p17:.3f} mm3!"

    clash_p02 = 0.0
    if os.path.exists(P02_STEP_PATH):
        p02_shape = Part.read(P02_STEP_PATH)
        clash_p02 = shape.common(p02_shape).Volume
        assert clash_p02 < 0.01, f"Clash with P02 Upper PVC: {clash_p02:.3f} mm3!"

    vol_cm3 = shape.Volume / 1000.0
    mass_g = vol_cm3 * p["density_g_cm3"]
    print(
        f"CADCHECK|{p['part_id']}|valid={shape.isValid()}|solids={len(shape.Solids)}"
        f"|X=[{bb.XMin:.2f},{bb.XMax:.2f}]|Y=[{bb.YMin:.2f},{bb.YMax:.2f}]|Z=[{bb.ZMin:.2f},{bb.ZMax:.2f}]"
        f"|vol_cm3={vol_cm3:.2f}|mass_g={mass_g:.1f}"
    )
    print(
        f"CLEARANCES|cansat_radial_gap={cansat_radial_gap:.2f}mm|shoulder_axial_gap={shoulder_axial_gap:.2f}mm"
        f"|vent_center_deg={min_center_deg:.2f}deg|vent_edge_deg={min_edge_deg:.2f}deg"
        f"|clash_P17={clash_p17:.4f}mm3|clash_P02={clash_p02:.4f}mm3"
    )

    os.makedirs(os.path.dirname(FCSTD_PATH), exist_ok=True)
    os.makedirs(os.path.dirname(STEP_PATH), exist_ok=True)
    doc.saveAs(FCSTD_PATH)
    Part.export([obj], STEP_PATH)
    print(f"SAVED|{FCSTD_PATH}")
    print(f"EXPORTED|{STEP_PATH}")
    return obj


if __name__ == "__main__":
    build_p18()

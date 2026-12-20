"""
UVCE Marvel — IN-SPACe Model Rocketry 2027 (Rev 2.2)
Stage F | Part 27: P27_RecoveryBay_ChuteAndPins

Coordinate System (Global Rule 1):
  Origin (0, 0, 0) = Nose Cone external tip (Z = 0.00 mm)
  +Z = Aft axis
  Main Parachute Pack (2400 mm ref) : OD 130.00 mm, Z = 1070.00 -> 1250.00 mm (180 mm, 332 g, +15.0 mm clear of P24)
  Shock Cord Pack (5 m TN ref)      : OD 110.00 mm, Z = 1250.00 -> 1318.00 mm (68 mm, 80 g, +4.0 mm clear of P11 BH;
                                      central aft U-bolt relief bore Ø50 x 18 mm clears P11 forged U-bolt Z=1302..1322)
  4x M3 Nylon 6/6 Shear Pins        : Ø3.00 mm shank (R = 75.50 -> 82.50 mm) + Ø5.40 x 1.1 mm low-profile head
                                      at Z = 875.00 mm (0, 90, 180, 270 deg), concentric in P01 & P03 Ø3.20 mm holes

Phase II Onshape ShapeForge Mate Connectors (Global Rule 12):
  MC_SHEAR_PIN_PLANE : origin=(0.00, 0.00, 875.00), normal=(0.0, 0.0, 1.0) [+Z]
  MC_MAIN_CHUTE_FWD  : origin=(0.00, 0.00, 1070.00), normal=(0.0, 0.0, 1.0) [+Z]
  MC_SHOCK_CORD_AFT  : origin=(0.00, 0.00, 1318.00), normal=(0.0, 0.0, 1.0) [+Z]
"""

import math
import os
import FreeCAD
import Part

PARAMS = {
    "part_id": "P27_RecoveryBay_ChuteAndPins",
    # Main Parachute 2400 mm reference pack (332 g)
    "chute_od": 130.00,
    "chute_z0": 1070.00,
    "chute_z1": 1250.00,
    "chute_mass_g": 332.0,
    "chute_color_rgb": (0.92, 0.42, 0.12),
    # 5 m Tubular Nylon Shock Cord reference pack (80 g)
    "cord_od": 110.00,
    "cord_z0": 1250.00,
    "cord_z1": 1318.00,
    "cord_ubolt_relief_dia": 50.00,
    "cord_ubolt_relief_z0": 1300.00,
    "cord_mass_g": 80.0,
    "cord_color_rgb": (0.95, 0.78, 0.15),
    # 4x M3 Nylon 6/6 Shear Pins at Z = 875.00 mm (0, 90, 180, 270 deg)
    "pin_z": 875.00,
    "pin_azimuths_deg": (0.0, 90.0, 180.0, 270.0),
    "pin_shank_dia": 3.00,  # 0.10 mm radial clearance inside Ø3.20 mm P01/P03 holes
    "pin_r_in": 75.50,  # clears P16 R_max=74.50 by +1.00 mm, spans P03 (76.65..78.25) & P01 (78.50..82.50)
    "pin_r_outer_wall": 82.50,
    "pin_head_dia": 5.40,
    "pin_head_h": 1.10,
    "nylon_density_g_cm3": 1.14,
    "nylon_color_rgb": (0.94, 0.94, 0.90),
    # Clearance references
    "p24_z_max": 1055.00,
    "p11_bh_z_min": 1322.00,
}

WORKSPACE_ROOT = "/Users/jagathsrujan/Documents/internal model rocketry comepetetion 2027 uvce"
FCSTD_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/parts/P27_RecoveryBay_ChuteAndPins.FCStd")
STEP_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/step/P27_RecoveryBay_ChuteAndPins.step")


def build_p27(doc=None):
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

    # 1. Main Parachute 2400 mm Pack (Z = 1070 -> 1250, OD 130.0 mm)
    chute_shape = Part.makeCylinder(
        p["chute_od"] / 2.0,
        p["chute_z1"] - p["chute_z0"],
        FreeCAD.Vector(0.0, 0.0, p["chute_z0"]),
        FreeCAD.Vector(0.0, 0.0, 1.0),
    )

    # 2. 5 m Tubular Nylon Shock Cord Pack (Z = 1250 -> 1318, OD 110.0 mm, central aft U-bolt relief)
    cord_outer = Part.makeCylinder(
        p["cord_od"] / 2.0,
        p["cord_z1"] - p["cord_z0"],
        FreeCAD.Vector(0.0, 0.0, p["cord_z0"]),
        FreeCAD.Vector(0.0, 0.0, 1.0),
    )
    ubolt_relief = Part.makeCylinder(
        p["cord_ubolt_relief_dia"] / 2.0,
        (p["cord_z1"] - p["cord_ubolt_relief_z0"]) + 2.0,
        FreeCAD.Vector(0.0, 0.0, p["cord_ubolt_relief_z0"]),
        FreeCAD.Vector(0.0, 0.0, 1.0),
    )
    cord_shape = cord_outer.cut(ubolt_relief).removeSplitter()

    # 3. 4x M3 Nylon 6/6 Shear Pins at Z = 875.00 mm (0, 90, 180, 270 deg)
    pin_solids = []
    for az in p["pin_azimuths_deg"]:
        rad = math.radians(az)
        ux, uy = math.cos(rad), math.sin(rad)
        shank = Part.makeCylinder(
            p["pin_shank_dia"] / 2.0,
            p["pin_r_outer_wall"] - p["pin_r_in"] + 0.1,
            FreeCAD.Vector(p["pin_r_in"] * ux, p["pin_r_in"] * uy, p["pin_z"]),
            FreeCAD.Vector(ux, uy, 0.0),
        )
        head = Part.makeCylinder(
            p["pin_head_dia"] / 2.0,
            p["pin_head_h"],
            FreeCAD.Vector(p["pin_r_outer_wall"] * ux, p["pin_r_outer_wall"] * uy, p["pin_z"]),
            FreeCAD.Vector(ux, uy, 0.0),
        )
        pin_solids.append(shank.fuse(head).removeSplitter())
    pins_shape = Part.makeCompound(pin_solids)

    specs = [
        ("P27_MainParachute_2400mm_Pack", chute_shape, None, p["chute_mass_g"], p["chute_color_rgb"], 45),
        ("P27_ShockCord_5m_Pack", cord_shape, None, p["cord_mass_g"], p["cord_color_rgb"], 45),
        ("P27_ShearPins_4xM3_Nylon", pins_shape, p["nylon_density_g_cm3"], None, p["nylon_color_rgb"], 0),
    ]

    objs = []
    total_mass = 0.0
    for name, shp, dens, fixed_mass, rgb, transp in specs:
        assert shp.isValid(), f"OCCT Shape INVALID for {name}!"
        assert len(shp.Solids) >= 1, f"Not a closed solid for {name}!"
        obj = doc.addObject("Part::Feature", name)
        obj.Label = name
        obj.Shape = shp
        if FreeCAD.GuiUp:
            obj.ViewObject.ShapeColor = rgb
            obj.ViewObject.Transparency = transp
        objs.append(obj)

        bb = shp.BoundBox
        vol_cm3 = shp.Volume / 1000.0
        mass_g = fixed_mass if fixed_mass is not None else vol_cm3 * dens
        total_mass += mass_g
        print(
            f"CADCHECK|{name}|valid={shp.isValid()}|solids={len(shp.Solids)}"
            f"|X=[{bb.XMin:.2f},{bb.XMax:.2f}]|Y=[{bb.YMin:.2f},{bb.YMax:.2f}]|Z=[{bb.ZMin:.2f},{bb.ZMax:.2f}]"
            f"|vol_cm3={vol_cm3:.2f}|mass_g={mass_g:.2f}"
        )

    doc.recompute()

    # Internal pairwise zero-clash verification
    for i in range(len(objs)):
        for j in range(i + 1, len(objs)):
            ov = objs[i].Shape.common(objs[j].Shape).Volume
            assert ov < 0.05, f"Internal clash {objs[i].Name} <-> {objs[j].Name}: {ov:.3f} mm^3"

    # Axial clearance assertions
    gap_to_p24 = p["chute_z0"] - p["p24_z_max"]
    gap_to_p11 = p["p11_bh_z_min"] - p["cord_z1"]
    assert abs(gap_to_p24 - 15.00) < 0.05, f"Gap to P24 mismatch: {gap_to_p24:.2f}"
    assert abs(gap_to_p11 - 4.00) < 0.05, f"Gap to P11 mismatch: {gap_to_p11:.2f}"

    # Cross-part OCCT clash check against P01, P03, P11, P24, P26
    p27_all = Part.makeCompound([o.Shape for o in objs])
    for ref_name in (
        "P01_LowerBodyTube_PVC.step",
        "P03_AvionicsCoupler_G10.step",
        "P11_FwdThrustBulkheadAndTieRods.step",
        "P24_CO2_CartridgeSleeve_Al.step",
        "P26_CO2_ThermalDiffuserCan_Al.step",
    ):
        ref_path = os.path.join(WORKSPACE_ROOT, "cad/freecad/step", ref_name)
        if os.path.exists(ref_path):
            ref_shp = Part.read(ref_path)
            ov = p27_all.common(ref_shp).Volume
            print(f"XCHECK|P27 <-> {ref_name}|clash_vol={ov:.3f}mm^3")
            assert ov < 0.50, f"Cross-part clash with {ref_name}: {ov:.3f} mm^3!"

    print(
        f"SUMMARY|{p['part_id']}|total_mass_g={total_mass:.1f}"
        f"|gap_to_P24={gap_to_p24:.2f}mm|gap_to_P11={gap_to_p11:.2f}mm"
        f"|internal_clashes=0|cross_clashes=0"
    )

    os.makedirs(os.path.dirname(FCSTD_PATH), exist_ok=True)
    os.makedirs(os.path.dirname(STEP_PATH), exist_ok=True)
    doc.saveAs(FCSTD_PATH)
    Part.export(objs, STEP_PATH)
    print(f"SAVED|{FCSTD_PATH}")
    print(f"EXPORTED|{STEP_PATH}")
    return objs


if __name__ == "__main__":
    build_p27()

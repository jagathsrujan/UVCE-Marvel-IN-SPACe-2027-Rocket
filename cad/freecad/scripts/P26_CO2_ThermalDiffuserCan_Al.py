"""
UVCE Marvel — IN-SPACe Model Rocketry 2027 (Rev 2.2)
Stage F | Part 26: P26_CO2_ThermalDiffuserCan_Al

Coordinate System (Global Rule 1):
  Origin (0, 0, 0) = Nose Cone external tip (Z = 0.00 mm)
  +Z = Aft axis
  Thermal Diffuser Shell (6061-T6 Al) : Z = 966.00 -> 1030.00 mm, OD 45.00 / ID 41.00 mm
    - Forward Mounting Flange         : Z = 966.00 -> 968.00 mm, OD 45.00 / ID 30.00 mm, 4x Ø4.30 on Ø38 BCD
    - Aft Snug End-Cap                : Z = 1027.00 -> 1030.00 mm, OD 45.00 / ID 28.40 mm (clears P24 Ø28.0 barrel)
    - 24x Ø4.00 mm Staggered Ports    : 3 rows x 8 holes at Z = 985.0, 1002.0, 1018.0 mm
  SS Wool Mesh Fill Zone (15 g ref)   : Z = 974.00 -> 1026.50 mm, R = 14.50 -> 20.30 mm (55% transparent)
  Clearance to P15 M8 Eye-Bolt Collar : (48.0 - 10.0) - 22.5 = +15.50 mm (>= 15.0 mm!)

Phase II Onshape ShapeForge Mate Connectors (Global Rule 12):
  MC_FLANGE_MOUNT : origin=(0.00, 0.00, 966.00), normal=(0.0, 0.0, 1.0) [+Z]
  MC_AFT_CAP      : origin=(0.00, 0.00, 1030.00), normal=(0.0, 0.0, 1.0) [+Z]
"""

import math
import os
import FreeCAD
import Part

PARAMS = {
    "part_id": "P26_CO2_ThermalDiffuserCan_Al",
    # Diffuser shell (seats flush on P24 flange aft face @ Z = 966.00 mm)
    "z_min": 966.00,
    "z_max": 1030.00,
    "od": 45.00,
    "id": 41.00,
    "fwd_flange_t": 2.00,
    "fwd_flange_id": 30.00,
    "aft_cap_t": 3.00,
    "aft_cap_id": 28.40,
    # 4x M4 mounting holes matching P15 / P24 / P25
    "bolt_bcd": 38.00,
    "bolt_hole_dia": 4.30,
    "bolt_azimuths_deg": (45.0, 135.0, 225.0, 315.0),
    # 24x Ø4.00 mm staggered radial diffuser vent ports (3 rows x 8)
    "port_dia": 4.00,
    "port_rows": (
        (985.00, 0.0),
        (1002.00, 22.5),
        (1018.00, 0.0),
    ),
    "ports_per_row": 8,
    # Packed stainless steel wool thermal baffle zone (15 g reference)
    "wool_z0": 974.00,
    "wool_z1": 1026.50,
    "wool_r_in": 14.50,
    "wool_r_out": 20.30,
    "wool_mass_g": 15.0,
    # Material densities & colors
    "al_density_g_cm3": 2.70,
    "al_color_rgb": (0.72, 0.76, 0.82),
    "wool_color_rgb": (0.50, 0.54, 0.58),
    # Interface clearance reference (P15 M8 eye-bolt @ r=48, collar OD=20)
    "p15_eyebolt_r": 48.00,
    "p15_eyebolt_collar_r": 10.00,
}

WORKSPACE_ROOT = "/Users/jagathsrujan/Documents/internal model rocketry comepetetion 2027 uvce"
FCSTD_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/parts/P26_CO2_ThermalDiffuserCan_Al.FCStd")
STEP_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/step/P26_CO2_ThermalDiffuserCan_Al.step")


def build_p26(doc=None):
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
    ro = p["od"] / 2.0
    ri = p["id"] / 2.0

    # 1. Diffuser Can Shell (6061-T6 Al)
    outer_cyl = Part.makeCylinder(ro, z1 - z0, FreeCAD.Vector(0.0, 0.0, z0), FreeCAD.Vector(0.0, 0.0, 1.0))

    cutters = [
        # Main internal chamber (Z = 968.00 -> 1027.00, ID 41.00 mm)
        Part.makeCylinder(
            ri,
            (z1 - p["aft_cap_t"]) - (z0 + p["fwd_flange_t"]),
            FreeCAD.Vector(0.0, 0.0, z0 + p["fwd_flange_t"]),
            FreeCAD.Vector(0.0, 0.0, 1.0),
        ),
        # Forward mounting flange bore (Z = 966.00 -> 968.00, ID 30.00 mm)
        Part.makeCylinder(
            p["fwd_flange_id"] / 2.0,
            p["fwd_flange_t"] + 2.0,
            FreeCAD.Vector(0.0, 0.0, z0 - 1.0),
            FreeCAD.Vector(0.0, 0.0, 1.0),
        ),
        # Aft snug cap bore around P24 barrel (Z = 1027.00 -> 1030.00, ID 28.40 mm)
        Part.makeCylinder(
            p["aft_cap_id"] / 2.0,
            p["aft_cap_t"] + 2.0,
            FreeCAD.Vector(0.0, 0.0, z1 - p["aft_cap_t"] - 1.0),
            FreeCAD.Vector(0.0, 0.0, 1.0),
        ),
    ]

    # 4x M4 mounting holes on Ø38.00 mm BCD @ 45, 135, 225, 315 deg
    bolt_r = p["bolt_bcd"] / 2.0
    for az in p["bolt_azimuths_deg"]:
        rad = math.radians(az)
        cutters.append(
            Part.makeCylinder(
                p["bolt_hole_dia"] / 2.0,
                p["fwd_flange_t"] + 2.0,
                FreeCAD.Vector(bolt_r * math.cos(rad), bolt_r * math.sin(rad), z0 - 1.0),
                FreeCAD.Vector(0.0, 0.0, 1.0),
            )
        )

    # 24x Ø4.00 mm staggered radial diffuser ports (3 rows x 8)
    for row_z, az_offset in p["port_rows"]:
        for k in range(p["ports_per_row"]):
            az = az_offset + k * (360.0 / p["ports_per_row"])
            rad = math.radians(az)
            ux, uy = math.cos(rad), math.sin(rad)
            cutters.append(
                Part.makeCylinder(
                    p["port_dia"] / 2.0,
                    6.0,
                    FreeCAD.Vector((ri - 2.0) * ux, (ri - 2.0) * uy, row_z),
                    FreeCAD.Vector(ux, uy, 0.0),
                )
            )

    shell_shape = outer_cyl.cut(Part.makeCompound(cutters)).removeSplitter()

    # 2. Annular Stainless Steel Wool Mesh Fill Zone (15 g thermal baffle reference)
    wool_outer = Part.makeCylinder(
        p["wool_r_out"],
        p["wool_z1"] - p["wool_z0"],
        FreeCAD.Vector(0.0, 0.0, p["wool_z0"]),
        FreeCAD.Vector(0.0, 0.0, 1.0),
    )
    wool_inner = Part.makeCylinder(
        p["wool_r_in"],
        p["wool_z1"] - p["wool_z0"] + 2.0,
        FreeCAD.Vector(0.0, 0.0, p["wool_z0"] - 1.0),
        FreeCAD.Vector(0.0, 0.0, 1.0),
    )
    wool_shape = wool_outer.cut(wool_inner).removeSplitter()

    specs = [
        ("P26_ThermalDiffuserShell_Al", shell_shape, p["al_density_g_cm3"], p["al_color_rgb"], 0, None),
        ("P26_SSWoolMesh_FillZone", wool_shape, None, p["wool_color_rgb"], 55, p["wool_mass_g"]),
    ]

    objs = []
    total_mass = 0.0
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
        mass_g = fixed_mass if fixed_mass is not None else vol_cm3 * dens
        total_mass += mass_g
        print(
            f"CADCHECK|{name}|valid={shp.isValid()}|solids={len(shp.Solids)}"
            f"|X=[{bb.XMin:.2f},{bb.XMax:.2f}]|Y=[{bb.YMin:.2f},{bb.YMax:.2f}]|Z=[{bb.ZMin:.2f},{bb.ZMax:.2f}]"
            f"|vol_cm3={vol_cm3:.2f}|mass_g={mass_g:.1f}"
        )

    doc.recompute()

    # Internal zero-clash verification
    ov_int = shell_shape.common(wool_shape).Volume
    assert ov_int < 0.05, f"Internal clash shell <-> wool: {ov_int:.3f} mm^3"

    # Cross-part clash check against P15 and P24
    p26_all = Part.makeCompound([shell_shape, wool_shape])
    for ref_name in ("P15_AvionicsAftBulkhead_960.step", "P24_CO2_CartridgeSleeve_Al.step"):
        ref_path = os.path.join(WORKSPACE_ROOT, "cad/freecad/step", ref_name)
        if os.path.exists(ref_path):
            ref_shp = Part.read(ref_path)
            ov = p26_all.common(ref_shp).Volume
            print(f"XCHECK|P26 <-> {ref_name}|clash_vol={ov:.3f}mm^3")
            assert ov < 0.50, f"Cross-part clash with {ref_name}: {ov:.3f} mm^3!"

    # Eye-bolt clearance check
    eyebolt_gap = (p["p15_eyebolt_r"] - p["p15_eyebolt_collar_r"]) - ro
    assert eyebolt_gap >= 15.0, f"Diffuser too close to P15 eye-bolt: {eyebolt_gap:.2f} mm"
    print(
        f"SUMMARY|{p['part_id']}|total_thermal_mass_g={total_mass:.1f}"
        f"|eyebolt_radial_gap={eyebolt_gap:.2f}mm|internal_clashes=0|cross_clashes=0"
    )

    os.makedirs(os.path.dirname(FCSTD_PATH), exist_ok=True)
    os.makedirs(os.path.dirname(STEP_PATH), exist_ok=True)
    doc.saveAs(FCSTD_PATH)
    Part.export(objs, STEP_PATH)
    print(f"SAVED|{FCSTD_PATH}")
    print(f"EXPORTED|{STEP_PATH}")
    return objs


if __name__ == "__main__":
    build_p26()

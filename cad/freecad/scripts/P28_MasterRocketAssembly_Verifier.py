"""
UVCE Marvel — IN-SPACe Model Rocketry 2027 (Rev 2.2)
Stage F | Part 28: P28_MasterRocketAssembly_Verifier

Executed via `freecad:execute_code_headless`:
  1. Integrates Stage F Parts 24-27 + P28_Motor_94x313_Ref (3.000 kg loaded motor envelope) into UVCE_Marvel_Master.FCStd.
  2. Runs the full 28-part (378-pair) OCCT `common().Volume` pairwise interference matrix.
  3. Computes exact 28-part Mass, Volume, and Axial CG cross-checked against IN-SPACe_2027_UVCE_Marvel.ork (14.07 kg, CG 1128 mm).
  4. Saves `cad/freecad/assemblies/UVCE_Marvel_Master.FCStd` and exports `cad/freecad/assemblies/UVCE_Marvel_Master_Rev2.2.step`.
"""

import os
import FreeCAD
import Part

WORKSPACE_ROOT = "/Users/jagathsrujan/Documents/internal model rocketry comepetetion 2027 uvce"
MASTER_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/assemblies/UVCE_Marvel_Master.FCStd")
MASTER_STEP_PATH = os.path.join(WORKSPACE_ROOT, "cad/freecad/assemblies/UVCE_Marvel_Master_Rev2.2.step")

STAGE_F_PARTS = [
    ("P24", os.path.join(WORKSPACE_ROOT, "cad/freecad/parts/P24_CO2_CartridgeSleeve_Al.FCStd")),
    ("P25", os.path.join(WORKSPACE_ROOT, "cad/freecad/parts/P25_CO2_SpringStrikerAndSear.FCStd")),
    ("P26", os.path.join(WORKSPACE_ROOT, "cad/freecad/parts/P26_CO2_ThermalDiffuserCan_Al.FCStd")),
    ("P27", os.path.join(WORKSPACE_ROOT, "cad/freecad/parts/P27_RecoveryBay_ChuteAndPins.FCStd")),
]

# OpenRocket Rev 2.2 baseline targets
ORK_MASS_KG = 14.07
ORK_CG_MM = 1128.0

# Density & fixed-mass lookup by object-name substring (Section 3.4 & Part scripts)
def _object_mass_g(obj_name: str, vol_cm3: float):
    """Return (mass_g, note) for a given FreeCAD object in UVCE_Marvel_Master."""
    n = obj_name
    # Remove-Before-Flight pin is removed on the launch pad (0 g flight mass)
    if "RBF_SafetyPin" in n:
        return 0.0, "RBF (removed at launch)"
    # Fixed COTS / Reference envelope masses
    if "P28_Motor" in n:
        return 3000.0, "COTS Motor (94x313, 3.000 kg)"
    if "P17_" in n:
        return 1000.0, "CAN-7-USAT Payload (1.000 kg)"
    if "NoseDragChute" in n or ("P21_" in n and "Chute" in n):
        return 45.2, "800 mm Nose Chute ref"
    if "MainParachute" in n:
        return 332.0, "2400 mm Main Chute ref"
    if "ShockCord" in n:
        return 80.0, "5 m TN Shock Cord ref"
    if "CO2_Cartridge_12g" in n:
        return 42.0, "12 g CO2 Cartridge ref"
    if "SSWoolMesh" in n:
        return 15.0, "SS Wool Thermal Mesh ref"
    if "MG996R" in n:
        return 55.0, "MG996R Servo ref"
    if "DS3218MG" in n or ("Servo" in n and ("P20" in n or "P23" in n)):
        return 60.0, "DS3218MG Servo ref"
    # P16 COTS electronics
    if "PrimaryFlightComputer" in n:
        return 70.0, "Primary FC ref"
    if "BackupAltimeter" in n:
        return 60.0, "Backup Altimeter ref"
    if "LiPo_2S_1500mAh" in n:
        return 85.0, "2S 1500mAh LiPo ref"
    if "LiPoVelcroStraps" in n:
        return 6.0, "Velcro straps ref"
    if "UBEC_Hobbywing" in n:
        return 21.0, "5A UBEC ref"
    if "BarrierStrip_TB1504" in n:
        return 16.0, "TB-1504 strip ref"
    if "BarrierStripCover" in n:
        return 2.0, "TB cover ref"
    if "RotaryArmingSwitch" in n:
        return 18.0, "Arming switch ref"
    if "WiringHarness" in n:
        return 14.0, "Wiring harness ref"
    # Material density calculations (Section 3.4)
    if "Ballast" in n:
        return vol_cm3 * 7.26, "Lead+Epoxy (7.26)"
    if "PVC" in n:
        return vol_cm3 * 1.39, "uPVC (1.39)"
    if "PTFE" in n and "Bronze" not in n:
        return vol_cm3 * 2.20, "PTFE (2.20)"
    if "Bronze" in n:
        return vol_cm3 * 8.40, "PTFE-Bronze (8.40)"
    if "Delrin" in n or "RailButton" in n or "PushFeet" in n or "Spacer" in n or "Washer_PTFE" in n:
        if "PTFE" in n:
            return vol_cm3 * 2.20, "PTFE (2.20)"
        return vol_cm3 * 1.42, "Delrin (1.42)"
    if "Nylon" in n or "ShearPin" in n:
        return vol_cm3 * 1.14, "Nylon 6/6 (1.14)"
    if "Viton" in n or "ORing" in n:
        return vol_cm3 * 1.85, "Viton (1.85)"
    if "Ply" in n or "BulkheadDisc" in n or "CenteringRing" in n or "ThrustRing" in n:
        return vol_cm3 * 0.63, "Birch Ply (0.63)"
    if "G10" in n or "FG" in n or "Fiberglass" in n or "Coupler" in n or "SledBoard" in n:
        return vol_cm3 * 1.85, "FG/G10 (1.85)"
    if any(k in n for k in ("SS", "Spring", "TieRod", "Bolt", "Pin", "Striker", "Pushrod", "Rail", "EyeBolt")):
        if "RailButton" not in n and "Al" not in n:
            return vol_cm3 * 7.85, "SS/MW (7.85)"
    # Default: 6061-T6 Aluminum
    return vol_cm3 * 2.70, "6061-T6 Al (2.70)"


def _part_prefix(obj_name: str) -> str:
    if obj_name.startswith("P") and len(obj_name) >= 3 and obj_name[1:3].isdigit():
        return obj_name[:3]
    return obj_name


def run_p28_master_audit():
    assert os.path.exists(MASTER_PATH), f"Master assembly not found: {MASTER_PATH}"
    master = FreeCAD.openDocument(MASTER_PATH)

    # Remove any previous Stage F / P28 objects so re-runs are idempotent
    for obj in list(master.Objects):
        if obj.Name.startswith(("P24_", "P25_", "P26_", "P27_", "P28_")):
            master.removeObject(obj.Name)

    # Import Stage F parts (P24-P27)
    for prefix, path in STAGE_F_PARTS:
        assert os.path.exists(path), f"Missing Stage F part: {path}"
        pdoc = FreeCAD.openDocument(path)
        for obj in pdoc.Objects:
            if hasattr(obj, "Shape") and not obj.Shape.isNull():
                # Avoid double prefix if obj.Name already starts with P24_ etc.
                m_name = obj.Name if obj.Name.startswith(f"{prefix}_") else f"{prefix}_{obj.Name}"
                m_obj = master.addObject("Part::Feature", m_name)
                m_obj.Label = m_name
                m_obj.Shape = obj.Shape.copy()
        FreeCAD.closeDocument(pdoc.Name)

    # Add P28_Motor_94x313_Ref (loaded 94x313 mm motor envelope, OD 93.80 mm slip-fit inside 94.00 mm ID MMT)
    motor_cyl = Part.makeCylinder(46.90, 313.00, FreeCAD.Vector(0.0, 0.0, 1337.00), FreeCAD.Vector(0.0, 0.0, 1.0))
    m_motor = master.addObject("Part::Feature", "P28_Motor_94x313_Ref")
    m_motor.Label = "P28_Motor_94x313_Ref"
    m_motor.Shape = motor_cyl

    master.recompute()
    master.save()

    # Collect all 28 part groups (P01..P28)
    groups = {}
    for obj in master.Objects:
        if hasattr(obj, "Shape") and not obj.Shape.isNull():
            pref = _part_prefix(obj.Name)
            groups.setdefault(pref, []).append((obj.Name, obj.Shape))

    part_keys = sorted(groups.keys())
    print(f"MASTER_PARTS|count={len(part_keys)}|keys={','.join(part_keys)}")
    assert len(part_keys) == 28, f"Expected 28 part groups (P01..P28), got {len(part_keys)}!"

    # Overall span
    z_min, z_max = 1e9, -1e9
    for k in part_keys:
        for _, shp in groups[k]:
            bb = shp.BoundBox
            z_min = min(z_min, bb.ZMin)
            z_max = max(z_max, bb.ZMax)
    print(f"MASTER_SPAN|Z_min={z_min:.2f}|Z_max={z_max:.2f}|total_len={z_max - z_min:.2f}")

    # Full 28-part Mass, Volume & Axial CG summation
    total_mass_g = 0.0
    total_moment_g_mm = 0.0
    print("MASS_TABLE_START")
    for k in part_keys:
        p_vol_cm3 = 0.0
        p_mass_g = 0.0
        p_mom_g_mm = 0.0
        pz0, pz1 = 1e9, -1e9
        for name, shp in groups[k]:
            vol_cm3 = shp.Volume / 1000.0
            mass_g, _ = _object_mass_g(name, vol_cm3)
            # Compute center of mass Z cleanly (fallback to BoundBox center for compounds if needed)
            try:
                com_z = shp.CenterOfMass.z
            except Exception:
                com_z = 0.5 * (shp.BoundBox.ZMin + shp.BoundBox.ZMax)
            p_vol_cm3 += vol_cm3
            p_mass_g += mass_g
            p_mom_g_mm += mass_g * com_z
            pz0 = min(pz0, shp.BoundBox.ZMin)
            pz1 = max(pz1, shp.BoundBox.ZMax)
        p_cg_z = (p_mom_g_mm / p_mass_g) if p_mass_g > 0 else 0.5 * (pz0 + pz1)
        total_mass_g += p_mass_g
        total_moment_g_mm += p_mom_g_mm
        print(
            f"PART_MASS|{k}|objs={len(groups[k])}|Z=[{pz0:.1f},{pz1:.1f}]"
            f"|vol_cm3={p_vol_cm3:.2f}|mass_g={p_mass_g:.1f}|cg_z={p_cg_z:.1f}"
        )
    print("MASS_TABLE_END")

    cad_mass_kg = total_mass_g / 1000.0
    cad_cg_mm = total_moment_g_mm / total_mass_g
    mass_delta_pct = 100.0 * (cad_mass_kg - ORK_MASS_KG) / ORK_MASS_KG
    cg_delta_mm = cad_cg_mm - ORK_CG_MM
    print(
        f"VEHICLE_MASS_CG|CAD_mass_kg={cad_mass_kg:.3f}|ORK_mass_kg={ORK_MASS_KG:.2f}|delta_pct={mass_delta_pct:+.2f}%"
        f"|CAD_CG_mm={cad_cg_mm:.1f}|ORK_CG_mm={ORK_CG_MM:.1f}|delta_mm={cg_delta_mm:+.1f}"
    )

    # Full 378-pair OCCT common() interference audit
    clashes = []
    pairs_checked = 0
    bb_overlaps = 0
    for i in range(len(part_keys)):
        k1 = part_keys[i]
        for j in range(i + 1, len(part_keys)):
            k2 = part_keys[j]
            pairs_checked += 1
            pair_vol = 0.0
            for n1, s1 in groups[k1]:
                bb1 = s1.BoundBox
                for n2, s2 in groups[k2]:
                    bb2 = s2.BoundBox
                    if not bb1.intersect(bb2):
                        continue
                    bb_overlaps += 1
                    try:
                        cv = s1.common(s2).Volume
                    except Exception as exc:
                        print(f"WARN_COMMON|{n1}|{n2}|{exc}")
                        cv = 0.0
                    if cv > 0.05:
                        pair_vol += cv
            if pair_vol > 0.50:
                clashes.append((k1, k2, pair_vol))

    print(f"CLASH_AUDIT|part_pairs={pairs_checked}|bb_overlaps={bb_overlaps}|clashes_gt_0.5mm3={len(clashes)}")
    for k1, k2, vol in clashes:
        print(f"CLASH_PAIR|{k1}<->{k2}|vol_mm3={vol:.3f}")

    # Export full-vehicle STEP (AP214)
    export_objs = [o for o in master.Objects if hasattr(o, "Shape") and not o.Shape.isNull()]
    Part.export(export_objs, MASTER_STEP_PATH)
    step_mb = os.path.getsize(MASTER_STEP_PATH) / (1024.0 * 1024.0)
    print(f"EXPORTED_STEP|{MASTER_STEP_PATH}|size_MB={step_mb:.2f}|objs={len(export_objs)}")

    FreeCAD.closeDocument(master.Name)
    print("P28_MASTER_AUDIT_DONE")


if __name__ == "__main__":
    run_p28_master_audit()

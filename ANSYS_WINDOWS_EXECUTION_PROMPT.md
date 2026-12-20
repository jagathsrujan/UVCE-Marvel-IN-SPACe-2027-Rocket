# UVCE Marvel IN-SPACe 2027 — ANSYS Student FEM & CFD Execution Playbook
### Automated Verification Pipeline for Windows PC (Antigravity Desktop + ANSYS Student Edition + ANSYS MCP)

**Target Repository:** `https://github.com/jagathsrujan/UVCE-Marvel-IN-SPACe-2027-Rocket`  
**CAD Coordinate System (Identical Across All STEP Files):**
- Origin `(0, 0, 0)` = Nose Cone External Tip (`Z = 0.00 mm`)
- **`+Z` Axis** = Runs **AFT** toward motor/fins (`Z = 0.00 → 1656.00 mm`)
- **`+X / +Y / -X / -Y`** = `0° / 90° / 180° / 270°` Fin Azimuths; `45°` = Rail Buttons & NE Tie-Rod
- **Units in STEP files:** Millimeters (`mm`)

---

## 0. CRITICAL ANSYS STUDENT EDITION LICENSE GUARDRAILS

ANSYS Student Edition enforces strict solver mesh limits. **You MUST enforce these ceilings on every single run so the solver NEVER aborts with a license limit error:**

| Solver Module | ANSYS Student Hard Cap | Target Working Mesh Budget | Enforcement Strategy |
|---|---:|---:|---|
| **ANSYS Mechanical (Structural / Modal / Buckling)** | **128,000** nodes/elements | **`25,000 – 95,000` nodes** | Analyze ONE critical part/subassembly `.step` per study; suppress cosmetic chamfers/threads if needed; verify node count `< 115,000` BEFORE calling `Solve()`. |
| **ANSYS Fluent (Aerodynamic CFD)** | **1,048,576 (1M)** cells/nodes | **`350,000 – 750,000` cells** | Use a **`90°` quarter-symmetry sector** (`0° ≤ θ ≤ 90°`, `1` fin + `1/4` fuselage) for `AoA = 0°`, and a **`180°` half-symmetry domain** (`Y ≥ 0`, `2` full fins + `1/2` fuselage, coarser far-field) for `AoA = 4° / 8°`. Verify total cell count `< 900,000` BEFORE initializing! |

---

## 1. Material Property Library (Exact Baseline — Use Identical Values Across All FEA)

| Material | Used On | Density (`kg/m³`) | Young's Modulus `E` (`GPa`) | Poisson's Ratio `ν` | Yield Strength `Sy` (`MPa`) | Ultimate `Su` (`MPa`) |
|---|---|---:|---:|---:|---:|---:|
| **6061-T6 Aluminum** | `P06`, `P07`, `P11 (plate)`, `P12`, `P13`, `P24`, `P26` | `2,700` | `68.9` | `0.33` | **`276.0`** | `310.0` |
| **uPVC (Rigid Schedule 40)** | `P01`, `P02` | `1,390` | `3.10` | `0.38` | **`52.0`** | `55.0` |
| **Birch Plywood (Isotropic Equiv.)** | `P08`, `P09`, `P10`, `P11 (disc)`, `P15 (disc)` | `630` | `10.5` | `0.30` | **`45.0`** *(bearing/bending)* | `60.0` |
| **A2-70 / SS304 Stainless** | `P11 (tie-rods/U-bolt)`, `P15 (M8 eye-bolt)` | `7,850` | `193.0` | `0.29` | **`450.0`** | `700.0` |
| **G10 / E-Glass Fiberglass** | `P03`, `P04`, `P05` | `1,850` | `18.0` | `0.28` | **`240.0`** | `300.0` |

---

## 2. Structural FEA Suite (ANSYS Mechanical — 5 Presentation-Grade Studies)

Run all 5 studies below in exact order using the **ANSYS MCP** tools (or PyMAPDL / PyMechanical scripts invoked via ANSYS MCP / local ANSYS Student Python if needed). Save every quantitative metric into `ansys/results/fea_summary.csv` and export crisp **`1920 × 1080` PNG contour plots** into `ansys/results/images/`.

### Study `FEA-01` — Aft Aluminum Thrust Lip Flange (`P06_AftThrustLipFlange_Al.step`)
- **Engineering Question:** Does the `6 mm` 6061-T6 Al thrust lip safely transfer `3×` factored peak motor thrust (`3,522 N`) in uniform 360° end-compression into the squared `4 mm` uPVC tube rim?
- **Geometry:** `cad/freecad/step/P06_AftThrustLipFlange_Al.step` (`Z = 1650–1656 mm`, `OD 165 / ID 94 mm`).
- **Material:** 6061-T6 Aluminum (`E = 68.9 GPa`, `Sy = 276 MPa`).
- **Mesh Target:** Tetrahedral quadratic (`SOLID187`), `2.0 mm` global size, `0.8 mm` refinement around `Ø6.5 mm` tie-rod holes → `~35k–60k` nodes.
- **Boundary Conditions:**
  - **Fixed Support:** Cylindrical inner faces + forward spot-faces of the **`4× Ø6.50 mm` M6 tie-rod bolt holes** on `Ø128 mm` BCD (`45°/135°/225°/315°`).
  - **Applied Load:** **`3,522 N`** (`3×` factored `1,174 N` peak thrust) distributed uniformly in **`+Z` (or `-Z` reaction)** across the outer `4.0 mm` annular PVC bearing lip (`R = 78.5 → 82.5 mm`, area `2,023 mm²` → `1.741 MPa` uniform pressure) on the forward face (`Z = 1650.0 mm`).
- **Required Outputs & Pass Criteria:**
  - Peak Equivalent Von Mises Stress (`MPa`), Minimum Safety Factor (`SF = 276 / σ_max`, **PASS if `SF ≥ 2.0`**), Max Total Deformation (`mm`, **PASS if `< 0.50 mm`**).
  - Plots: `ansys/results/images/FEA01_AftLip_VonMises.png`, `ansys/results/images/FEA01_AftLip_Deformation.png`.

---

### Study `FEA-02` — `4 mm` 6061-T6 Airfoil Fin: Aero Gust + Modal Flutter + Landing Impact (`P12_TrapezoidalFin_Al.step`)
- **Engineering Question:** Does the Rev 2.2 `190/85/260/105 mm × 4.0 mm` Al airfoil fin survive Max-Q cross-gust, avoid aeroelastic flutter (`V_flutter > 2.0 × 143 m/s`), and survive a `500 N`–`800 N` recovery touchdown impact elastically?
- **Geometry:** `cad/freecad/step/P12_TrapezoidalFin_Al.step` (single fin at `0° / +X`, `X = 49.0 → 342.5 mm`).
- **Material:** 6061-T6 Aluminum (`E = 68.9 GPa`, `Sy = 276 MPa`).
- **Mesh Target:** Quadratic tetrahedrons (`2.5 mm` body, `1.0 mm` refinement on root transition `X = 82.5 mm` and `4× Ø5.30 mm` bolt holes) → `~40k–70k` nodes.
- **Shared Support (All 3 Load Cases):**
  - **Fixed Support:** Inside bores of the **`4× Ø5.30 mm` M5 L-angle bolt holes** (`X = 61.0 mm`, `Z = 1486, 1526, 1566, 1606 mm`) + `Y = ±2.0 mm` clamping strip (`X = 49.0 → 69.0 mm`, `Z = 1466 → 1626 mm`) representing the bolted `20×15×2 mm` Al L-angles.
- **Sub-Cases:**
  - **`FEA-02A` (Max-Q Factored Aero Gust):** Apply **`215.2 N`** (`2×` factored `107.6 N` normal gust load at `Max-Q = 12.9 kPa`, `8.33 m/s` gust) uniformly along `+Y` across the external fin wetted face (`X > 82.5 mm`). Report Max Von Mises Stress, Tip Deflection (`mm`), Min SF (**PASS if `SF ≥ 3.0`**).
  - **`FEA-02B` (Modal / Flutter Frequency Extraction):** Pre-stressed or free-vibration **Modal Analysis**, extract the **first 6 natural frequencies (`f1 – f6` in Hz)** and identify 1st cantilever bending mode (`f_bend`) and 1st torsional mode (`f_torsion`). Cross-check against OpenRocket/NACA TN 4197 analytical `f1 ≈ 70 Hz` & flutter velocity `V_f > 286 m/s`.
  - **`FEA-02C` (Recovery Touchdown Impact):** Apply **`500 N`** (nominal hard landing) and **`800 N`** (extreme side-slap) distributed over the outer `30 mm` of the fin tip trailing corner (`X = 312–342.5 mm`, `+Y` lateral). Report Max Von Mises Stress & SF (**PASS if `500 N` stays elastic `SF ≥ 1.0`**).
- **Required Plots:**
  - `ansys/results/images/FEA02A_Fin_Gust_VonMises.png`
  - `ansys/results/images/FEA02B_Fin_Modal_Mode1_Mode2.png`
  - `ansys/results/images/FEA02C_Fin_Landing500N_VonMises.png`

---

### Study `FEA-03` — Phase 3 `12 g` CO₂ Cartridge Sleeve Pressure Vessel (`P24_CO2_CartridgeSleeve_Al.step`)
- **Engineering Question:** Does the CNC 6061-T6 CO₂ housing sleeve safely contain `64 bar` (`6.4 MPa`) liquid/vapor CO₂ discharge pressure and `2×` hydrostatic proof pressure (`12.8 MPa`) around the `4× Ø5.0 mm` radial gas outlet ports?
- **Geometry:** Import `P24_CO2_HousingSleeve_Al` solid only from `cad/freecad/step/P24_CO2_CartridgeSleeve_Al.step` (suppress reference cartridge/O-ring/cap or keep cap bonded to sleeve lip).
- **Material:** 6061-T6 Aluminum (`E = 68.9 GPa`, `Sy = 276 MPa`).
- **Mesh Target:** `1.2 mm` global, `0.5 mm` around the `4× Ø5.0 mm` radial ports (`Z = 969 mm`) and O-ring step → `~40k–75k` nodes.
- **Boundary Conditions:**
  - **Fixed Support:** `4× Ø4.30 mm` M4 flange bolt holes (`Ø38 mm` BCD) + forward mounting flange face (`Z = 960.0 mm`).
  - **Applied Load:** Internal pressure **`6.40 MPa` (`64 bar` operating)** AND **`12.80 MPa` (`128 bar`, `2×` proof)** on all internal bore faces (`ID 12.1`, `ID 19.2`, and inner walls of the `4× Ø5.0 mm` vent ports) + equivalent axial blow-off thrust (`F_end = P × π × 9.6² = 1,853 N` @ `64 bar`, `3,706 N` @ `128 bar`) on the rear cap thread seat (`Z = 1043–1048 mm`).
- **Required Outputs & Plots:**
  - Max Von Mises Stress at `64 bar` and `128 bar`, Min SF (**PASS if `SF ≥ 3.0` at `64 bar` and `SF ≥ 1.5` at `128 bar`**).
  - Plot: `ansys/results/images/FEA03_CO2Sleeve_64bar_VonMises.png`.

---

### Study `FEA-04` — Recovery Opening Shock on Avionics Aft Bulkhead `960` (`P15_AvionicsAftBulkhead_960.step`) & Forward Thrust Bulkhead (`P11_FwdThrustBulkheadAndTieRods.step`)
- **Engineering Question:** Can the `M8` forged recovery eye-bolt in Bulkhead `960` (`P15`) and the `Ø6 mm` forged U-bolt in Forward Thrust Bulkhead (`P11`) withstand a peak **`1,800 N`** (`~15 G` snatch) `2400 mm` Main Parachute opening shock?
- **Geometry & Sub-Cases:**
  - **`FEA-04A` (`P15_AvionicsAftBulkhead_960.step`):** Birch Ply disc + bonded Al hub + bonded SS304 `M8` eye-bolt (`X = 48.0, Y = 0`). Fixed on outer cylindrical perimeter (`OD 153.0 mm`, epoxy/pinned to G10 coupler). Apply **`1,800 N`** axial tension (`+Z`) inside the `M8` eye-bolt ring bore.
  - **`FEA-04B` (`P11_FwdThrustBulkheadAndTieRods.step` — Bulkhead Disc + Al Plate + U-Bolt only, suppress long tie-rods to keep mesh crisp):** Fixed at `4× Ø6.50 mm` tie-rod bolt holes (`Ø128` BCD). Apply **`1,800 N`** axial tension (`-Z`, forward) inside the `Ø6 mm` U-bolt loop.
- **Required Outputs & Plots:**
  - Peak stress in steel eye-bolt/U-bolt (`Sy = 450 MPa`), peak stress in birch plywood (`Sy = 45 MPa`) & Al plate (`Sy = 276 MPa`), Min SF (**PASS if `SF ≥ 2.0`**).
  - Plot: `ansys/results/images/FEA04_RecoveryBulkheads_Shock_VonMises.png`.

---

### Study `FEA-05` — Lower uPVC Airframe Fin-Slot Stress Concentration & Axial Boost Buckling (`P01_LowerBodyTube_PVC.step`)
- **Engineering Question:** Do the `Ø6.0 mm` circular crack-arrest relief holes at both ends of all 4 TTW fin slots keep uPVC stress safe under `3×` factored peak boost compression (`3,522 N`), and what is the linear Euler/shell buckling margin?
- **Geometry:** `cad/freecad/step/P01_LowerBodyTube_PVC.step` (`Z = 850–1650 mm`, `OD 165 / ID 157 mm`).
- **Material:** Rigid uPVC (`E = 3.10 GPa`, `ν = 0.38`, `Sy = 52.0 MPa`).
- **Mesh Target:** `6.0 mm` global on tube, `1.5 mm` refinement around the `Ø6.0 mm` fin-slot crack-arrest holes (`Z = 1460` & `1632 mm`) → `~55k–95k` nodes (`< 115k` cap!).
- **Boundary Conditions:**
  - **Fixed Support:** Forward rim face at `Z = 850.0 mm` (upper airframe inertia reaction).
  - **Applied Load:** **`3,522 N`** axial compression (`-Z`, pushing forward) applied uniformly on the squared aft PVC rim face (`Z = 1650.0 mm`, bearing directly against `P06` Aft Al Thrust Lip!).
- **Analysis Steps:**
  1. **Static Structural:** Peak Von Mises stress at fin-slot crack-arrest fillets (`MPa`), Safety Factor (`52 / σ_max`, **PASS if `SF ≥ 3.0`**), axial compression shortening (`mm`).
  2. **Eigenvalue Buckling (linked to Static Structural):** First 3 buckling load multipliers `λ_1, λ_2, λ_3` (**PASS if `λ_1 ≥ 5.0`**).
- **Required Plots:**
  - `ansys/results/images/FEA05_PVC_FinSlot_VonMises.png`
  - `ansys/results/images/FEA05_PVC_Buckling_Mode1.png`

---

## 3. Aerodynamic CFD Suite (ANSYS Fluent — 3 Presentation-Grade Studies)

### Clean External Geometry Preparation (CRITICAL FOR FAST, CLEAN MESHING!)
Do **NOT** mesh the internal avionics/springs/bulkheads in Fluent! Extract ONLY the external wet aerodynamic skin (`Z = 0.00 → 1656.00 mm`):
- Outer airframe envelope from `P04_NoseCone_Fiberglass.step` (`Z = 0–250`, tangent ogive `OD 165`) + `P02` & `P01` outer cylinder (`Z = 250–1650`, `OD 165`) + `P06` aft face (`Z = 1650–1656`, `OD 165`, capped flat base) + **`4×` external fin planforms** from `P12_TrapezoidalFin_Al.step` (`X = 82.5 → 342.5 mm`, `Z = 1460–1650`, `4 mm` airfoil).
- If boolean-uniting `P04 + P02 + P01 + P06 + P12` leaves tiny internal holes/slots, simply build a **watertight external solid** matching the exact Rev 2.2 outer geometry in SpaceClaim / Discovery / DesignModeler (or FreeCAD script): `250 mm` tangent ogive (`ρ = 420.0379 mm`, `R_tip = 2.5 mm`) + `1406 mm` cylinder (`OD 165.0 mm`) + `4×` symmetric airfoil fins (`190/85/260/105 mm`, `4 mm` thick, `Z = 1460–1650`).

### Computational Domain & Student-Safe Mesh (`≤ 750,000` cells)
- **Domain Size:** Cylindrical wind tunnel:
  - Inlet: `3.0 m` (`~1.8 L`) upstream of nose tip (`Z = -3000 mm`)
  - Outlet: `8.0 m` (`~4.8 L`) downstream of aft base (`Z = +9656 mm`)
  - Far-field radius: `2.5 m` (`~15 D`, `< 0.5%` blockage!)
- **Symmetry Sector:**
  - **`CFD-01` (`AoA = 0°`):** **`90°` quarter-symmetry sector** (`1` fin, symmetry planes at `θ = 45°` & `135°` or `±45°`) → allows rich boundary-layer inflation (`5–8` prism layers, `y+ ≈ 30–80` with wall functions, `k-ω SST`) inside **`400k – 650k` cells**!
  - **`CFD-02` & `CFD-03` (`AoA = 4°, 8°`):** **`180°` half-symmetry domain** (`Y ≥ 0` plane aligned with freestream velocity vector in `X-Z` plane) → target **`550k – 800k` cells** (`< 900k` hard safety ceiling!).
- **Physics Model:**
  - Steady-state Pressure-Based Coupled solver, **SST `k-ω`** turbulence model, Air (`ρ = 1.225 kg/m³`, `μ = 1.7894e-5 Pa·s`, ideal gas / compressible at Mach 0.42), second-order upwind for momentum & turbulence.
  - Reference Area `A_ref = π × (0.0825)² = 0.021382 m²` (`0.005346 m²` for 1/4 model, `0.010691 m²` for 1/2 model); Reference Length `L_ref = 0.165 m` (1 caliber); Moment Reference Center = Nose Tip `(0, 0, 0)` so **`X_CP = M_pitch / F_normal`** directly in meters from nose tip!
  - Convergence: Residuals `< 1e-4` AND `C_D` / `C_N` monitor flat within `±0.2%` over last 50 iterations.

### CFD Run Matrix
| Case ID | Condition | Velocity `V` (`m/s`) | Mach | `AoA` (°) | Key Metrics to Extract |
|---|---|---:|---:|---:|---|
| **`CFD-01`** | **Max-Q / Burnout Cruise** | **`143.0`** | `0.420` | `0.0°` | Total `F_D` (N), **`C_D`** (pressure + viscous breakdown; cross-check vs OpenRocket `C_D ≈ 0.37–0.38`), Nose stagnation `P_max`, Base wake recirculation zone |
| **`CFD-02A`** | **Max-Q Crosswind Stability** | **`143.0`** | `0.420` | `4.0°` | Normal Force `F_N` (N), `C_N`, Pitching Moment `M_y` (N·m), **CFD Center of Pressure `X_CP` (mm)**, Static Margin `(X_CP - 1065.1) / 165` calibers! |
| **`CFD-02B`** | **High-Gust Crosswind** | **`143.0`** | `0.420` | `8.0°` | Fin root loading & `X_CP` shift under steep gust (verify no fin stall and `SM > 1.2 cal`) |
| **`CFD-03`** | **Launch Rail Exit (`6 m/s` Wind)** | **`22.0`** | `0.065` | `8.0°` | Off-rail `C_N`, `X_CP` (mm), Static Margin at rail departure (**PASS if `SM ≥ 1.0 cal`**) |

### Required CFD Plots (`1920 × 1080` PNG in `ansys/results/images/`)
1. `CFD01_Mach042_PressureContour.png` — Longitudinal symmetry-plane static pressure / `C_p` contour + nose-to-fin zoom.
2. `CFD01_Mach042_VelocityStreamlines.png` — Velocity magnitude contour + aft base wake & fin-body junction streamlines.
3. `CFD02_AoA4_SurfaceCp_And_CP.png` — Surface pressure coefficient (`C_p`) on windward vs leeward body & fins at `AoA = 4°`.
4. `CFD03_RailExit_22ms_Flow.png` — Low-speed rail-exit velocity & streamline plot at `V = 22 m/s, AoA = 8°`.

---

## 4. Mandatory Deliverables & GitHub Upload Protocol

After completing all FEA (`FEA-01` to `FEA-05`) and CFD (`CFD-01` to `CFD-03`) runs:

1. **Create structured CSV summaries:**
   - `ansys/results/fea_summary.csv` with columns: `case_id,part,load_case,mesh_nodes,max_von_mises_mpa,yield_mpa,min_sf,max_deflection_mm,freq_or_buckling,pass_fail`
   - `ansys/results/cfd_summary.csv` with columns: `case_id,velocity_ms,mach,aoa_deg,mesh_cells,drag_n,cd_total,cd_pressure,cd_viscous,normal_force_n,cn,cp_mm,static_margin_cal,pass_fail`
2. **Write the complete executive markdown report:**
   - `ansys/results/ANSYS_Summary_Report.md` containing:
     - All FEA & CFD summary tables (formatted cleanly for direct copy-paste into IN-SPACe 2027 CDR presentation slides),
     - Direct cross-check comparisons against OpenRocket Rev 2.2 (`C_D`, `X_CP`, fin flutter frequency, static stability margin),
     - Embedded relative markdown links to every PNG in `ansys/results/images/`,
     - Any engineering observations or recommended refinements.
3. **Save lightweight automation scripts** used for ANSYS Mechanical / Fluent under `ansys/scripts/` (do NOT commit multi-hundred-MB `.rst`/`.cas.h5`/`.dat.h5` solver scratch files — `.gitignore` already excludes them).
4. **Push everything back to GitHub using GitHub CLI / `git`:**
   ```bash
   git status
   git add ansys/results/ ansys/scripts/
   git commit -m "Add ANSYS Student FEM (FEA-01..05) and CFD (CFD-01..03) verification results and plots"
   git push origin main
   ```
5. **Confirm completion** to the user with the GitHub commit URL and a concise PASS/FAIL summary table so the macOS Antigravity session can `git pull` and integrate all ANSYS plots & tables directly into the IN-SPACe 2027 presentation!

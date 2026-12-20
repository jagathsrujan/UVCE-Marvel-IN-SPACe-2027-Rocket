# UVCE Marvel — IN-SPACe Rocketry 2027
## Model Rocket Design, Modeling & Build Process Document

**Document Status:** Revision 2.1 — Fully Audited & Re-Verified Task 1 Baseline: Split `1400 mm` PVC Airframe (`600 + 800 mm`) with `850 mm` Fiberglass Separation Coupler & Redundant Avionics, Zero-Collision TTW Fin Tabs (`1445–1632 mm`), `45°` Fin-Clear Rail Buttons, Ogive-Clear Nose Ballast, Hybrid Motor Model, 4-Fin Trade Study, Bolted PVC Fin Mounts & Flush `6 mm` Aluminum Lip  
**Team / Event:** UVCE Marvel — IN-SPACe Model Rocketry / CAN-7-USAT 2027  
**OpenRocket Project File:** `IN-SPACe_2027_UVCE_Marvel.ork`  
**Motor Curve File:** `motors/2412K1085-94x313.rse`  
**Interactive 3D Viewer:** `IN-SPACe_2027_UVCE_Marvel-view.html`  
**Reference Problem Statement:** `Rocketry_Internal.pdf`

---

## 1. Mission Overview & Mandatory Reference Configuration

This document records all engineering decisions, OpenRocket modeling parameters, propulsion assumptions, structural load paths, verification simulations, and step-by-step fabrication procedures for the **UVCE Marvel IN-SPACe 2027** model rocket. The vehicle is designed to lift a **1.0 kg CAN-7-USAT** payload to the IN-SPACe Model Rocketry target altitude (**1,000 m ± 100 m**), release the payload safely at deployment altitude, and recover the airframe under parachute.

### 1.1 Mandatory Baseline Constraints (from `Rocketry_Internal.pdf`)

Every baseline dimension and mass constraint specified in the problem statement is strictly enforced in the OpenRocket model:

| Parameter | Problem Statement Specification | Modeled Value in `.ork` | Compliance |
|---|---|---|---|
| **Body Material** | PVC | PVC (`1390 kg/m³`) | Exact |
| **Body Outer Diameter (OD)** | 165 mm | 165 mm (`R_o = 82.5 mm`) | Exact |
| **Body Inner Diameter (ID)** | 157 mm | 157 mm (`R_i = 78.5 mm`, 4.0 mm wall) | Exact |
| **Main Body Tube Length** | 1400 mm | 1400 mm total (`600 mm` Upper `250–850 mm` + `800 mm` Lower `850–1650 mm` with `850 mm` separation coupler) | Exact |
| **Nose Cone Length** | 250 mm | 250 mm (stations `0 – 250 mm`, `165 mm` base OD) | Exact |
| **Motor Diameter** | 94 mm | 94 mm (`94 mm ID` motor mount tube) | Exact |
| **Motor Casing Length** | 313 mm | 313 mm (stations `1337 – 1650 mm`) | Exact |
| **Motor Loaded Mass** | Approximately 3 kg | 3.000 kg (`1.199 kg` prop + `1.801 kg` casing) | Exact |
| **Fin Configuration** | 4 fins (candidate design) | 4× Swept Trapezoidal (`205/95/220/110 mm`), `4 mm` 6061-T6 Al, Airfoil, Bolted L-Angle TTW + `360°` Hoop Wrap | Optimized & Verified |
| **Payload Compartment Length** | 450 mm | 450 mm clear internal bay (`300 – 750 mm`) | Exact |
| **Payload Identity & Mass** | CAN-7-USAT, 1 kg | 1.000 kg (`Payload` mass component) | Exact |
| **Payload Dimensions** | 150 mm Ø × 400 mm height | 150 mm OD × 400 mm L (`315 – 715 mm`) | Exact |

### 1.2 Key Engineering Drivers Identified from the Reference Frame
1. **Heavy Aft-Biased Airframe:** The `1400 mm` PVC body tube (`165 mm OD / 157 mm ID`, `4 mm` wall) weighs **`3.937 kg`** by itself (`1.687 kg` upper + `2.250 kg` lower), and the **`3.000 kg`** motor plus bolted thrust cage sits at the aft end (`1322 – 1656 mm`). Together, these pull the rocket's Center of Gravity (CG) aft to `64.7%` of the `1656 mm` total vehicle length (`1071 mm`), requiring aft-biased fin placement, stiff flutter-resistant fins, and secured nose-tip trim ballast (`950 g`).
2. **Positive Mechanical Thrust Transfer & Bearing Lip Required on PVC:** Standard epoxy exhibits poor lap-shear adhesion on smooth uPVC (`~1–3 MPa`). Transferring `1,174 N` peak thrust (`3,522 N` factored 3× design load) reliably into a `4 mm` PVC shell therefore uses a **flush `6 mm` 6061-T6 Aluminum Aft Thrust Lip Flange** bearing in uniform 360° end-compression directly against the flat squared aft rim of the PVC tube, backed by a **100% bolted mechanical Thrust Transfer Cage** (detailed in Section 5) rather than relying on glue fillets.
3. **Tight Payload Bay Clearances:** Housing a `150 mm` OD × `400 mm` tall CAN-7-USAT inside a `157 mm` ID tube leaves only **`3.5 mm` radial clearance** (`7 mm` diametral) and **`50 mm` axial clearance** inside the `450 mm` payload bay, requiring low-profile glide surfaces and an axial-end release actuator in the aft `35 mm` zone of the bay.

---

## 2. Vehicle Architecture, Station Map & Mass Budget

Total vehicle external length is **`1656 mm`** (`250 mm` nose cone + `1400 mm` main PVC body tube + `6 mm` flush Aluminum Aft Thrust Lip Flange), with a fineness ratio of **`L/D = 10.04`**. All axial stations below are measured aft from the nose cone tip (`0 mm`).

![Rocket 2D Cutaway Schematic](plots/rocket_cutaway.svg)

### 2.1 Axial Station Layout (`0 – 1656 mm`)

| Zone / Bay | Station Range (mm) | Clear Length | Contents & Structural Boundaries |
|---|---|---|---|
| **Nose Cone (External)** | `0 – 250` | 250 mm | Tangent Ogive PVC shell (`4 mm` wall, `165 mm` base OD) housing `950 g` secured nose-tip trim ballast (`35 – 85 mm`, `r = 18 mm < 18.65 mm` inner ogive radius; physical lead-shot + epoxy pour fills `30 – 77 mm`, exact CG `60 mm`) |
| **Nose Cone Shoulder** | `250 – 300` | 50 mm | Capped `157 mm OD` PVC shoulder (`4 mm` wall) closing the forward end of the payload bay (separates at `250 mm` for Task 2 payload deployment) |
| **Payload Compartment** *(Upper PVC Tube `250 – 850 mm`)* | **`300 – 750`** | **450 mm** | **CAN-7-USAT** (`315 – 715 mm`, `150 mm Ø × 400 mm`, `1.000 kg`) + Payload Release Mechanism envelope (`718 – 748 mm`, `250 g` allowance); closed aft by `10 mm` birch plywood **Payload Aft Bulkhead** (`750 – 760 mm`) |
| **Avionics Bay & Mid-Airframe Separation Coupler** | **`760 – 960`** *(splits at `850 mm`)* | **190 mm** internal (`200 mm` coupler) | **`1.6 mm` wall Fiberglass Separation Coupler** (`157 mm OD / 153.8 mm ID × 200 mm`: `90 mm` permanently pinned in Upper Tube + `110 mm` (`0.67 D`) slip-fit into Lower Tube with `4× M3` nylon shear pins at `850 mm`). Houses **Primary Flight Computer (`70 g`) + Backup Redundant Altimeter (`60 g`)** (`775 – 845 mm`, `±28 mm`) & **2× Independent LiPo Batteries + Sled (`2× 85 g`)** (`850 – 920 mm`, `±28 mm`); sealed aft by `10 mm` birch plywood **Avionics Aft Bulkhead** (`950 – 960 mm`, `153.8 mm OD`) carrying the recovery U-bolt |
| **Recovery Bay** *(Lower PVC Tube `850 – 1650 mm`)* | **`960 – 1322`** | **362 mm** clear | **Main Parachute** (`2400 mm` ripstop nylon, packed `130 mm Ø × 200 mm` at `975 – 1175 mm`) + **Shock Cord** (`5 m` of `14 mm` tubular nylon, packed at `1200 – 1300 mm`), leaving `15 mm` forward & `22 mm` aft clearances; deploys cleanly via the `850 mm` mid-airframe coupler separation joint |
| **Motor Thrust Cage & Fin Section** | **`1322 – 1650`** | **328 mm** (`313 mm` motor) | **Forward Thrust Bulkhead** (`12 mm` Ply + `3 mm` Al, `1322 – 1337 mm`), **Forward Thrust/Shear Ring** (`15 mm` Ply, `1337 – 1352 mm`), **Middle Centering Ring** (`6 mm` Ply, `1439 – 1445 mm`), **Aft Thrust/Shear Ring** (`18 mm` Ply, `1632 – 1650 mm`, flush with aft PVC end and directly backing the `45°` Aft Rail Button), **4× M6 Stainless Steel Axial Tie-Rods** (`45°, 135°, 225°, 315°`, `334 mm` L) + **16× M6 Radial Shear Bolts**, **Fiberglass Motor Mount Tube** (`94 mm ID / 98 mm OD`, `2.0 mm` wall × `313 mm`), **4× 6061-T6 Aluminum Fins** (`1445 – 1650 mm`, `205/95/220/110 mm`, `187 × 29.5 mm` TTW tabs flush at `1445 – 1632 mm`, `tabOffset = −9 mm`), **Bolted Fin Mounting System** (`8×` `20×15×2 mm` Al L-angles + `16× M5` SS bolts + `360°` E-glass hoop wrap, `500 g`), and **`94 × 313 mm` Motor** (`3.000 kg`) |
| **Aft Thrust Lip Flange** | **`1650 – 1656`** | **6 mm** | Flush **`6 mm` 6061-T6 Aluminum Aft Thrust Lip Flange** (`165 mm` OD flush with PVC wall / `90 mm` ID inner motor retention lip); its `4 mm` outer radial lip bears directly in 360° end-compression against the squared aft rim of the `1400 mm` PVC body tube |

### 2.2 Detailed Component & Mass Budget (Verified from `.ork`)

| Component | Material / Type | Key Dimensions | Station (mm) | Mass |
|---|---|---|---|---|
| Nose Cone (with 50 mm capped shoulder) | PVC (`1390 kg/m³`) | `250 mm` L, `165 mm` OD, `4 mm` wall | `0 – 250` (+`50` shldr) | 721.6 g |
| Nose Cone Ballast (Stability Trim) | Potted lead shot + epoxy (`7.26 g/cm³`) | `36 mm Ø × 50 mm` equiv. (actual pour `30 – 77 mm`, CG `60 mm`) | `35 – 85` | 950.0 g |
| Upper Body Tube — Payload & Avionics | PVC (`1390 kg/m³`) | `600 mm` L, `165 mm` OD / `157 mm` ID | `250 – 850` | 1,687.0 g |
| CAN-7-USAT Payload | Payload MassComponent | `150 mm` OD × `400 mm` L | `315 – 715` | 1,000.0 g |
| Payload Release Mechanism (allowance) | Mechanical / Actuator Mass | `140 mm` OD × `30 mm` L | `718 – 748` | 250.0 g |
| Payload Aft Bulkhead (`10 mm` Ply) | Plywood (birch, `630 kg/m³`) | `157 mm` OD × `10 mm` thick | `750 – 760` | 122.0 g |
| Avionics Separation Coupler | Fiberglass (`1850 kg/m³`) | `200 mm` L, `157 mm` OD / `153.8 mm` ID (`1.6 mm` wall) | `760 – 960` | 289.0 g |
| Primary Flight Computer & Altimeter | FlightComputer (`r = 28 mm, 0°`) | `50 mm` OD × `70 mm` L | `775 – 845` | 70.0 g |
| Backup Redundant Altimeter | Altimeter (`r = 28 mm, 180°`) | `50 mm` OD × `70 mm` L | `775 – 845` | 60.0 g |
| Avionics Battery 1 (Primary LiPo + Sled) | Battery (`r = 28 mm, 0°`) | `50 mm` OD × `70 mm` L | `850 – 920` | 85.0 g |
| Avionics Battery 2 (Backup LiPo + Sled) | Battery (`r = 28 mm, 180°`) | `50 mm` OD × `70 mm` L | `850 – 920` | 85.0 g |
| Avionics Aft Bulkhead (`10 mm` Ply) | Plywood (birch, `630 kg/m³`) | `153.8 mm` OD × `10 mm` thick (inside coupler) | `950 – 960` | 117.0 g |
| Lower Body Tube — Recovery & Booster | PVC (`1390 kg/m³`) | `800 mm` L, `165 mm` OD / `157 mm` ID *(Upper+Lower = `1400 mm` exact)* | `850 – 1650` | 2,250.0 g |
| Main Parachute | Ripstop nylon + 12× braided lines | `2400 mm` canopy (`Cd = 0.97`, `4.524 m²`), packed `130 × 200 mm` | `975 – 1175` (packed) | 331.9 g |
| Shock Cord | Tubular nylon (`14 mm`) | `5.0 m` length, packed `110 × 100 mm` | `1200 – 1300` (packed) | 80.0 g |
| Rail Buttons (2× at `45°` azimuth) | Delrin (POM) | Spaced `623 mm` apart (`56.5 mm` aft of coupler; aft over `18 mm` Ring) | `1016.5` & `1639.5` | 1.7 g |
| Forward Thrust Bulkhead (`12 mm` Ply) | Plywood (birch, `630 kg/m³`) | `157 mm` OD × `12 mm` thick | `1322 – 1334` | 146.4 g |
| Forward Thrust Plate (`3 mm` Al) | Aluminum 6061-T6 (`2700 kg/m³`) | `148 mm` OD × `3 mm` thick | `1334 – 1337` | 139.3 g |
| Motor Mount Tube (`94 mm`) | Fiberglass (`1850 kg/m³`) | `313 mm` L, `94 mm` ID / `98 mm` OD (`2.0 mm` wall) | `1337 – 1650` | 349.3 g |
| Forward Thrust/Shear Ring (`15 mm` Ply) | Plywood (birch, `630 kg/m³`) | `157 mm` OD / `98 mm` ID × `15 mm` | `1337 – 1352` | 111.7 g |
| Middle Centering Ring (Fin Forward) | Plywood (birch, `630 kg/m³`) | `157 mm` OD / `98 mm` ID × `6 mm` | `1439 – 1445` | 44.7 g |
| Aft Thrust/Shear Ring (`18 mm` Ply) | Plywood (birch, `630 kg/m³`) | `157 mm` OD / `98 mm` ID × `18 mm` | `1632 – 1650` | 134.0 g |
| Aft Aluminum Thrust Lip Flange (`6 mm` Al) | Aluminum 6061-T6 (`2700 kg/m³`) | `165 mm` OD / `90 mm` ID × `6 mm` (`4 mm` PVC bearing lip + `2 mm` motor lip) | `1650 – 1656` | 243.3 g |
| Thrust Cage Hardware (4× Quadrant Sets) | 4× M6 SS Tie-Rods + 16× M6 Radial Shear Bolts + Anchor Blocks + Cap Margin | `334 mm` L at `r = 64 mm` (`45°/135°/225°/315°`) | `1322 – 1656` | 380.0 g |
| Fin Mount Hardware & Hoop Wrap (4× Fin Sets) | 8× `20×15×2 mm` 6061-T6 L-Angles (`175 mm`) + 16× M5 SS Bolts + `360°` 2-ply `200 gsm` E-glass Hoop Wrap | `175 mm` L at `r = 58 mm` (`0°/90°/180°/270°`) | `1451 – 1626` | 500.0 g |
| Fins (4× Optimized Swept Trapezoidal + TTW Tabs + Fillets) | Aluminum 6061-T6 (`2700 kg/m³`) + `6 mm` fiberglass fillets | Root `205`, Tip `95`, Span `220`, Sweep `110`, `4 mm` thick, `187 × 29.5 mm` tab (`tabOffset = −9 mm`) | `1445 – 1650` (tab `1445–1632`) | 1,471.0 g |
| **Total Dry Vehicle Mass (No Motor)** | — | — | **Dry CG: `958 mm`** | **11.620 kg** |
| Motor Dry Casing (`2412K1085-94x313`) | Problem-statement envelope | `94 mm` OD × `313 mm` L | `1337 – 1650` | 1.801 kg |
| Motor Propellant (`CTI 2412K1085-P`) | White Thunder APCP | Burn time `2.256 s` | `1337 – 1650` | 1.199 kg |
| **Total Loaded Pad Mass (Liftoff)** | — | — | **Pad CG: `1071 mm`** | **14.620 kg** |
| **Burnout / Recovery Mass** | — | — | **Burnout CG: `1034 mm`** | **13.421 kg** |

---

## 3. Propulsion Selection & Hybrid Motor Modeling Methodology

### 3.1 Required Impulse & Thrust Envelope
For a `165 mm` OD PVC rocket with a liftoff mass of **`12.8 – 14.6 kg`** (`W_0 ≈ 126 – 143 N`), kinematic and OpenRocket 6-DOF sizing established the required propulsion envelope for the IN-SPACe ~1 km mission:
- **Total Impulse:** **`2,200 – 2,450 Ns`** (mid-to-high **K-class**, well within the typical `2,800 Ns` competition cap) to place apogee squarely inside **`1,000 m ± 100 m`**.
- **Average Thrust:** **`850 – 1,200 N`** to ensure a safe thrust-to-weight ratio (`≥ 6:1`, giving `> 20 m/s` rail exit velocity off a `3.6 m` rail) while keeping peak axial acceleration **`≤ 10 G`** to protect the PVC airframe and `1 kg` CAN-7-USAT payload.
- **Burn Time:** **`2.0 – 3.0 s`**.

### 3.2 Commercial Off-The-Shelf (COTS) Motor Survey
A comprehensive search was performed across major COTS high-power motor producers (**AeroTech**, **Cesaroni Technology Inc. / CTI**, **Loki Research**, and **Animal Motor Works**) using OpenRocket's certified motor database and ThrustCurve.org records:

- **Why a COTS reference motor was selected:** No commercial manufacturer produces a standard **`94 mm`** casing (`94 mm × 313 mm` is custom competition/organizer hardware). Commercial high-power diameters are **`75 mm`** and **`98 mm`**.
- **Summary of Top COTS Candidates Evaluated in OpenRocket (`3.6 m` rail, `2°` tilt, `3 m/s` wind):**
  - **Cesaroni `Pro75-2G 2412K1085-P` (White Thunder)** (`75 × 350 mm`, `2.43 kg`, `2,379 Ns`, `1,054 N` avg / `1,174 N` peak, `2.26 s` burn): **Selected COTS performance reference.** Delivered the cleanest overall flight profile — crisp rail departure (`~22–23 m/s`, `~7–8:1` rail T/W), gentle peak acceleration (`< 9 G`), strong stability, and apogee right on the `1,000 m` target.
  - **AeroTech `RMS-75/2560 K780R` (Redline)** (`75 × 395 mm`, `2.93 kg`, `2,361 Ns`, `809 N` avg, `2.92 s`): Strong runner-up, slightly lower off-rail T/W (`5.4:1`).
  - **AeroTech `RMS-98/2560 K680R` (Redline)** (`98 × 289 mm`, `3.04 kg`, `2,358 Ns`, `691 N` avg, `3.41 s`): Closest physical mass/size to `94 × 313 mm`, but borderline `3.6 m` rail exit (`< 18 m/s`, `4.83:1` T/W) without a longer rail.
  - **AeroTech `RMS-98/2560 K1999N` (Warp-9)** (`98 × 289 mm`, `2.99 kg`, `2,541 Ns`, `1,881 N` avg, `1.35 s`): Very high rail exit (`31.3 m/s`) but harsh `17.7 G` peak load.
  - *Other brands:* Loki commercial 76 mm reloads start in L-class (`> 3,000 Ns`); AMW 75 mm K-class motors are discontinued; CTI `Pro98-2G` starts at `4,800+ Ns`.

### 3.3 Hybrid Motor Modeling Approach (`CTI-Ref 2412K1085-94x313`)
Because the problem statement mandates a fixed motor geometry and mass (**`94 mm` diameter × `313 mm` casing length, `~3 kg` mass**) without supplying an official `.eng`/`.rse` thrust curve file, we constructed a **hybrid reference motor** (`motors/2412K1085-94x313.rse`) using the following explicit engineering methodology:

1. **Physical Body & Total Mass Taken Strictly from the Problem Statement:**
   - Outer Diameter: **`94.0 mm`**
   - Casing Length: **`313.0 mm`**
   - Total Loaded Motor Mass: **`3.000 kg`**
   - Mounted directly in the **`94 mm ID × 313 mm`** fiberglass motor mount tube with zero adapter distortion.
2. **Certified Thrust Curve & Propellant Mass Copied Verbatim from the Chosen COTS Motor (`Cesaroni Pro75-2G 2412K1085-P`):**
   - All **39 piecewise-linear thrust-time knot points** were extracted directly from OpenRocket's certified motor database for **Cesaroni Technology `2412K1085-P` White Thunder**.
   - **Propellant Mass:** **`1.199 kg`** (exact CTI `2412K1085-P` propellant mass).
   - **Dry Casing Mass:** `3.000 kg − 1.199 kg =` **`1.801 kg`** (representing the problem-statement `94 × 313 mm` motor casing).
   - **Verified Integrated Ballistics (Identical to CTI `2412K1085-P`):**
     - Total Impulse: **`2,379 Ns`** (K-class, plugged — electronic deployment at apogee)
     - Average Thrust: **`1,054 N`** | Peak Thrust: **`1,174 N`** (at `t = 1.00 s`)
     - Burn Time: **`2.256 s`** (tail-off complete at `t = 2.281 s`)
     - Effective Specific Impulse: **`202.3 s`** (textbook APCP solid propellant)

#### Key Thrust-Time Milestones of `2412K1085-94x313` (Copied from CTI `2412K1085-P`)
| Time (s) | 0.00 | 0.02 | 0.04 | 0.10 | 0.30 | 0.50 | 0.80 | **1.00 (Peak)** | 1.40 | 1.80 | 2.12 | 2.20 | 2.25 | 2.281 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **Thrust (N)** | 0.0 | 656.8 | 1059.0 | 950.2 | 1046.0 | 1085.0 | 1149.0 | **1174.0** | 1123.0 | 1052.0 | 1026.0 | 663.9 | 136.6 | 0.0 |

> **Why this approach is ideal for Task 1:** It keeps the rocket's physical envelope, motor mount geometry, mass budget, CG travel, and moment of inertia **100% faithful to the problem statement**, while grounding all trajectory, rail-exit, aerodynamic load, and flutter simulations in a **real, certified COTS K-class thrust curve** rather than an idealized boxcar estimate.

---

## 4. Aerodynamic Design, Four-Fin Trade Study, Materials & PVC Mounting System

### 4.1 Nose Cone Profile
- **Selected Geometry:** **`250 mm` Tangent Ogive** (`165 mm` base OD, `4 mm` PVC shell, `50 mm` capped shoulder at `157 mm` OD, mass `721.6 g`).
- **Rationale:** At our subsonic peak speed (`Mach 0.420`) and low nose fineness ratio (`L/D = 1.515`), OpenRocket's `compare_shapes` study confirmed that skin friction and base drag dominate over nose wave drag (`Cd_nose = 0.0211`, only `5.9%` of total vehicle drag at `Mach 0.30`). Tangent ogive avoids blunt-profile penalties while providing `131 cm³` of internal cavity inside `x = 30 – 77 mm` for the `950 g` lead-shot + epoxy stability trim ballast.

### 4.2 Comparative 4-Fin Geometry (Planform) & Cross-Section Study
To satisfy the problem statement's requirement to *explore different fin geometries and compare their influence on aerodynamic stability and flight performance*, **seven 4-fin planforms** (all modeled on the exact Revision 1.3 airframe at `4 mm` 6061-T6 Aluminum, Airfoil cross-section, `28.5 mm` TTW tabs, `3.6 m` rail, `2°` tilt, `3 m/s` nominal & `6 m/s` crosswind) plus **three edge cross-sections** were benchmarked in OpenRocket:

#### A. 4-Fin Planform Performance Comparison (OpenRocket 6-DOF, NACA TN 4197 Flutter & Root Bending)
| Fin Planform | Root / Tip / Span / Sweep (mm) | LE Sweep (°) | 4-Fin / Pad Mass (kg) | CP @ M0.3 (mm) | Static Stab. Pad → BO (cal) | 3 m/s Apogee (m) / Rail Exit (m/s) | 6 m/s Apogee (m) / Exit Stab. (cal) | `Cd` @ Max Mach | Flutter Margin (`V_f/V`) | Root Stress (MPa) / 1st Freq (Hz) | Verdict |
|---|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---|
| **1. Swept Trapezoidal (Base)** | `240 / 110 / 215 / 130` | `31.2°` | `1.680` / `14.27` | `1331` | `1.626 → 1.865` | `961.7` / `21.40` | `934.1` / `1.095` | `0.3778` | **`2.415×`** | `15.85` / `70.6` | **Selected Family (refined to `205/95/220/110`)** |
| **2. Clipped Delta (`280` Root)** | `280 / 75 / 215 / 205` | `43.6°` | `1.703` / `14.29` | `1319` | `1.554 → 1.793` | `960.6` / `21.36` | `933.6` / `1.030` | `0.3755` | `2.098×` | `12.30` / `70.6` | **Rejected** (`34 mm` Middle Ring overlap) |
| **2b. Clipped Delta (Ring-Safe)** | `240 / 70 / 220 / 170` | `37.7°` | `1.550` / `14.14` | `1335` | `1.673 → 1.917` | `978.1` / `21.63` | `950.1` / `1.129` | `0.3717` | `2.104×` | `14.96` / `67.4` | **Runner-Up** (narrow `70 mm` tip; lower stiffness) |
| **3. Elliptical (`240×215`)** | `240 / — / 215 / curved` | curved | `1.783` / `14.37` | `1308` | `1.482 → 1.719` | `949.5` / `21.22` | `922.7` / **`0.993`** | `0.3820` | `2.583×` | `13.58` / `70.6` | **Rejected** (`<1.5` pad, `<1.0` in `6 m/s` wind) |
| **3b. Elliptical Tuned (`240×230`)** | `240 / — / 230 / curved` | curved | `1.887` / `14.47` | `1323` | `1.551 → 1.784` | `936.3` / `21.04` | `908.2*` / `1.078` | `0.3872` | `2.384×` | `15.97` / `61.7` | **Rejected** (heaviest, highest drag, chute warn) |
| **4. Near-Rectangular (Low-Sweep)** | `210 / 180 / 200 / 30` | `8.5°` | `1.690` / `14.28` | `1314` | `1.519 → 1.758` | `959.1` / `21.38` | `933.0` / **`0.990`** | `0.3822` | `3.321×` | `17.53` / `81.6` | **Rejected** (`<1.0 cal` in `6 m/s` wind, high `Cd`) |
| **5. Aft-Swept Overhang** | `220 / 95 / 210 / 165` | `38.2°` | `1.486` / `14.07` | `1341` | `1.709 → 1.955` | `986.3` / `21.75` | `958.7` / `1.130` | `0.3691` | `2.457×` | `15.43` / `74.0` | **Rejected** (`+34 mm` exposed aft tips on landing) |

*\*Elliptical Tuned `240×230` triggered a `20.1 m/s` high-speed parachute deployment warning at `6 m/s` wind.*

#### B. Fin Cross-Section Comparison (`compare_shapes`, Baseline Rocket, Mach 0.431)
| Cross-Section | Apogee (m) | Change vs. Airfoil | `Cd` @ Mach 0.431 | Min Ascent Stab. (cal) | Launch Mass (kg) | Verdict |
|---|---:|---:|---:|---:|---:|---|
| **Airfoil (Selected)** | **`961.7`** | **`0.0%`** | **`0.3778`** | **`1.498`** | **`14.27`** | **Selected** — lowest drag & lightest mass |
| **Rounded** | `934.3` | `−2.85%` (`−27.4 m`) | `0.3894` | `1.443` | `14.49` | Rejected — `+220 g` heavier, `−27.4 m` apogee |
| **Square** | `873.1` | `−9.21%` (`−88.6 m`) | `0.4953` | `1.436` | `14.51` | Rejected — severe base/pressure drag (`+31% Cd`) |

#### C. Summary: Why **Swept Trapezoidal (Airfoil)** Was Chosen — And Why Every Other Planform Was Rejected
- **Why Swept Trapezoidal (Flush Vertical TE, Airfoil) Won:** Combines high aft-CP efficiency (`CP = 1345 mm` once root-chord optimized), zero aft tip overhang (landing impact goes straight into the `6 mm` Aluminum Aft Thrust Lip Flange, not fin tips), strong `95–110 mm` landing-durable tips, `> 2.4×` flutter safety, straightforward straight-edge CNC/waterjet airfoiling, and clean full-length TTW lock-in between the Middle and Aft centering rings.
- **Why Clipped Delta (`280/75`) Was Rejected:** Leading edge sits at `1370 mm`, physically interfering with the `Middle Centering Ring (1404–1410 mm)` by `34 mm`, while dropping pad stability to `1.554 cal` and flutter margin to `2.10×`. *(Even the ring-safe `240/70` delta variant has a narrow `70 mm` tip more prone to landing damage and lower flutter stiffness `2.10×` / `67.4 Hz` vs. `2.48×`.)*
- **Why Elliptical (`240×215` & `240×230`) Was Rejected:** Worst CG/CP efficiency and heaviest mass (`1.78–1.89 kg`), highest fin drag (`19–20%`), drops below `1.5 cal` statically (`1.482 cal`) and below `1.0 cal` in `6 m/s` crosswind (`0.993 cal`), triggers a chute speed warning when scaled up, and is difficult to symmetrically airfoil on `4 mm` Aluminum plate.
- **Why Near-Rectangular (`210/180`) Was Rejected:** Despite high flutter stiffness (`3.32×`), its forward-shifted area centroid yields poor stability (`1.519 cal` pad, **`0.990 cal < 1.0`** in `6 m/s` wind exit) and higher drag (`Cd = 0.3822`).
- **Why Aft-Swept Overhang (`220/95/210/165`) Was Rejected:** Although aerodynamically strong (`986 m`, `1.71 cal`), the fin tips protrude `+40 mm` behind the PVC tube (`+34 mm` behind the Aft Thrust Lip Flange), taking the full `7–9.5 m/s` touchdown shock directly on the fin tips and risking structural fin/PVC damage during recovery or pad handling.

---

### 4.3 Parametric Fin Dimension Sensitivity Study & Optimization
Starting from the winning Swept Trapezoidal family (`4 mm` 6061-T6 Aluminum, Airfoil, flush vertical TE), controlled one-at-a-time sweeps were performed across **semispan ($b$)**, **root chord ($c_r$)**, **tip chord ($c_t$)**, and **thickness ($t$)**, followed by multi-objective `optimize_fins`:

#### A. Semispan ($b$) Sweep (`root 240, tip 110, sweep 130, t 4.0 mm`)
| Span $b$ (mm) | 4-Fin Mass (kg) | CP (mm) | Pad / BO Stab (cal) | Min Ascent >100 ft/s | Apogee `3 m/s` (m) | Rail Exit (m/s) | Flutter Margin |
|---:|---:|---:|---:|---:|---:|---:|---:|
| `185` | `1.487` | `1292` | `1.428 / 1.675` | `1.225` | `988.2` | `21.75` | `2.898×` |
| `200` | `1.583` | `1313` | `1.537 / 1.780` | `1.345` | `974.8` | `21.57` | `2.635×` |
| `215` | `1.680` | `1331` | `1.626 / 1.865` | `1.498` | `961.7` | `21.40` | `2.415×` |
| `230` | `1.776` | `1347` | `1.699 / 1.935` | `1.581` | `949.1` | `21.23` | `2.229×` |
| `245` | `1.872` | `1360` | `1.758 / 1.991` | `1.650` | `936.7` | `21.07` | `2.069×` |

*Trend:* Each `+15 mm` of span adds `+0.06–0.11 cal` pad stability and `+96 g`, while costing `~12.6 m` apogee and `−0.18×` flutter margin. **`215 – 220 mm`** is the optimal balance.

#### B. Root Chord ($c_r$) Sweep (Flush TE, `span 215, tip 110, t 4.0 mm`) — *Key Optimization Discovery*
| Root $c_r$ (mm) | Sweep (mm) | 4-Fin Mass (kg) | CP (mm) | Pad / BO Stab (cal) | Min Ascent >100 ft/s | Apogee `3 m/s` (m) | Rail Exit (m/s) | Flutter Margin |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **`200`** | `90` | **`1.468`** | **`1341`** | **`1.719 / 1.966`** | **`1.530`** | **`985.2`** | **`21.78`** | **`2.585×`** |
| `220` | `110` | `1.574` | `1336` | `1.674 / 1.917` | `1.489` | `973.4` | `21.59` | `2.491×` |
| `240` | `130` | `1.680` | `1331` | `1.626 / 1.865` | `1.498` | `961.7` | `21.40` | `2.415×` |
| `260` | `150` | `1.761` | `1326` | `1.580 / 1.817` | `1.454` | `952.5` | `21.26` | `2.347×` |
| `280` | `170` | `1.842` | `1320` | `1.532 / 1.766` | `1.408` | `943.5` | `21.12` | `2.291×` |

*Key Engineering Finding:* Shortening the root chord from `240 mm` down to **`200 – 210 mm`** (with a flush vertical trailing edge) **improves EVERY metric simultaneously** — moving the fin leading edge aft shifts CP aft (`+10 mm`), cuts tail mass (`−212 g`), boosts pad & ascent stability, adds `+23.5 m` apogee, raises rail exit velocity, and increases thickness-to-chord ratio ($t/c$) → higher flutter margin (`2.59×`).

#### C. Tip Chord / Taper Ratio ($c_t$) Sweep (Flush TE, `root 240, span 215, t 4.0 mm`)
| Tip $c_t$ (mm) | Taper $\lambda$ | LE Sweep (°) | 4-Fin Mass (kg) | Pad / BO Stab (cal) | Apogee `3 m/s` (m) | Flutter Margin | Landing Durability |
|---:|---:|---:|---:|---:|---:|---:|---|
| `70` | `0.292` | `38.3°` | `1.522` | `1.646 / 1.891` | `982.0` | `2.163×` | Low (narrow tip) |
| **`90`** | **`0.375`** | **`34.9°`** | **`1.601`** | **`1.640 / 1.882`** | **`971.8`** | **`2.288×`** | Moderate-Good |
| `110` | `0.458` | `31.2°` | `1.680` | `1.626 / 1.865` | `961.7` | `2.415×` | Good |
| `140` | `0.583` | `24.9°` | `1.798` | `1.593 / 1.829` | `947.1` | `2.607×` | High (heavy) |
| `175` | `0.729` | `16.8°` | `1.936` | `1.541 / 1.772` | `930.9` | `2.835×` | Very high (heavy) |

#### D. Thickness ($t$) Sweep on 6061-T6 Aluminum (`240/110/215/130`)
| Thickness $t$ (mm) | 4-Fin Mass (kg) | Pad / BO Stab (cal) | Apogee `3 m/s` (m) | Flutter $V_f$ (m/s) | Flutter Margin | Landing `500 N` / `800 N` Survival |
|---:|---:|---:|---:|---:|---:|---|
| `2.5` | `1.059` | `1.761 / 2.026` | `1023.0` | `174.6` | **`1.137×` (FAIL)** | Yields severely |
| `3.0` | `1.266` | `1.715 / 1.970` | `1002.0` | `229.5` | `1.519×` (tight) | Yields at `500 N` (`299 MPa`) |
| `3.5` | `1.473` | `1.670 / 1.917` | `981.8` | `289.2` | `1.945×` | Elastic `500 N`, yields `800 N`; non-std metric stock |
| **`4.0` (Selected)** | **`1.680`** | **`1.626 / 1.865`** | **`961.7`** | **`353.3`** | **`2.415×` (PASS)** | **Elastic at `500 N` (`1.64×`) & `800 N` (`1.03×`); standard stock** |
| `5.0` | `2.093` | `1.542 / 1.767` | `923.2` | `493.6` | `3.482×` | Overbuilt (`+413 g` tail penalty) |

*(Minimum analytical thickness for `≥ 1.5×` flutter on `240/110/215` is `3.01 mm`; for `≥ 2.0×` is `3.56 mm`.)*

#### E. Final Ideal Fin Dimensions Selected & Applied to `.ork` (Revision 2.1 Audited)
Combining the root-chord optimization discovery (`200–210 mm`), tip durability (`95 mm`), span authority (`220 mm` — offsetting the real `500 g` bolted PVC fin-mounting hardware!), exact flush TTW tab shift (`tabOffset = −9 mm`), and standard metric Bengaluru **`4.0 mm` 6061-T6 Aluminum** stock yields the final optimized 4-fin specification now active in `IN-SPACe_2027_UVCE_Marvel.ork`:

| Fin Parameter | Final Revision 2.1 Value | Change vs. Rev 1.3 (`240/110/215`) | Engineering Rationale |
|---|---|---|---|
| **Count & Planform** | **4× Swept Trapezoidal** (`90°` cruciform) | Same family | Won 7-planform comparative study |
| **Root Chord ($c_r$)** | **`205 mm`** (stations `1445 – 1650 mm`) | `−35 mm` | Shifts CP aft (`1331 → 1345 mm`), cuts `−209 g` fin mass, boosts flutter $t/c$ |
| **Tip Chord ($c_t$)** | **`95 mm`** ($\lambda = 0.463$) | `−15 mm` | Low drag while preserving durable landing tip |
| **Semispan ($b$)** | **`220 mm`** ($AR = 1.467$) | `+5 mm` | Offsets `500 g` aft L-angle/bolt/wrap mounting mass to lock **`1.657 cal`** pad stability (`1.505 cal` >100 ft/s) |
| **Sweep ($\Lambda$)** | **`110 mm`** (`26.57°` LE sweep) | `−20 mm` | Exact flush vertical TE (`110 + 95 = 205 mm`, `0 mm` overhang) |
| **Thickness & Material** | **`4.0 mm` 6061-T6 Aluminum** (`2700 kg/m³`) | Same | Standard metric stock, **`2.49×`** flutter margin (`354.8 m/s`), elastic `500–800 N` landing |
| **Cross-Section** | **Airfoil** | Same | Saves `27.4 m` over rounded / `88.6 m` over square |
| **TTW Tab** | **`29.5 mm` deep × `187 mm` long** (`1445 – 1632 mm`, **`tabOffset = −9 mm`**) | `−35 mm` L, `+1.0 mm` H (to `98 mm` OD MMT) | Seats flush (`+0.00 mm` gap/overlap) between Middle Ring (`1439–1445 mm`) & Aft Thrust Ring (`1632–1650 mm`) |
| **4-Fin Total Mass** | **`1.471 kg`** (with `6 mm` fillets) | **`−209 g` lighter** | Directly offsets part of the bolted PVC mounting hardware |

---

### 4.4 Fin Material Selection Study (16 OpenRocket-Verified Material/Thickness Combinations)
Evaluated via OpenRocket `compare_materials`, `fin_flutter`, and `fin_fea` (`max-q = 12.9 kPa`, `8.33 m/s` gust → `F_n = 107.6 N`, `M_root = 10.14 N·m` limit load):

| Material (OpenRocket Properties) | Stock Thick. (mm) | Pad Mass (kg) | Apogee `3 m/s` (m) | Ascent Stab. (cal) | Flutter Margin (req ≥ 1.5) | Root Bending SF (`×2`) | Flight Tip Defl. (mm) | Status & Practical Bengaluru Verdict |
|---|---:|---:|---:|---|---:|---:|---:|---|
| **6061-T6 Al** (`2700 kg/m³`, `G=26 GPa`, `Sy=276 MPa`) | `3.0` | `13.85` | `1002` | `1.55–1.99` | `1.52×` | `4.73×` | `3.35` | PASS (thin buffer; yields on `500 N` landing) |
| **6061-T6 Al** | `3.5` | `14.06` | `982` | `1.49–1.94` | `1.95×` | `6.55×` | `2.11` | PASS (non-standard metric sheet; yields `800 N`) |
| **6061-T6 Al ⭐ SELECTED** | **`4.0`** | **`14.27`** (`14.62`* Rev 2.1) | **`962`** (`933`* Rev 2.1) | **`1.50–1.91`** | **`2.42×`** (**`2.49×`* Rev 2.1**) | **`7.61×`** (`15.2×` raw* Rev 2.1) | **`1.41`** | **PASS — WINNER:** Stock in Peenya/SP Rd (₹2–4k/set), clean CNC airfoil, isotropic M5 bolting (`8.28 kN/bolt`), ductile elastic survival at `500–800 N` landing |
| **6061-T6 Al** | `5.0` | `14.68` | `923` | `1.40–1.78` | `3.48×` | `14.07×` | `0.72` | PASS (unnecessarily heavy, drops stability) |
| **G10 / FR-4 Fiberglass** (`1850 kg/m³`, `G=2.9 GPa`, `S=240 MPa`) | `3.0 / 4.0 / 5.0` | `13.46–14.03` | `982–1040` | `1.50–2.10` | **`0.49–1.11×`** | `4.0–11.6×` | — | **FAIL (flutter)** |
| **G10 / FR-4 Fiberglass** | `6.0` | `14.31` | `955` | `1.49–1.87` | **`1.48×` (FAIL)** | `17.11×` | `1.60` | **FAIL (needs `6.05+ mm`)** — heavier than `4 mm` Al, toxic dust, resin delaminates on hard landing |
| **Carbon Fiber Plate** (`1780 kg/m³`, `G=4.5 GPa`, `S=450 MPa`) | `3.0 / 4.0 / 5.0` | `13.43–13.98` | `987–1043` | `1.52–2.11` | **`0.61–1.37×`** | `7.4–21.7×` | — | **FAIL (flutter)** |
| **Carbon Fiber Plate** | `6.0` | `14.25` | `961` | `1.50–1.89` | `1.84×` | `31.92×` | `0.52` | PASS — **Rejected:** `>₹12–20k/set`, same mass as `4 mm` Al, lower flutter margin (`1.84×` vs `2.48×`), toxic conductive dust, brittle splintering on rock landing, bolt-hole delamination risk |
| **Birch Plywood** (`630 kg/m³`, `G=0.6 GPa`, `S=40 MPa`) | `4.0 / 6.0 / 8.0 / 10.0` | `13.00–13.58` | `1016–1083` | `1.61–2.24` | **`0.33–1.38×`** | `1.1–7.5×` | — | **FAIL (flutter even at `10 mm`!)** — crushes under M5 bolt preload and snaps on landing |

*\*Values marked Rev 2.1 reflect the final audited `205/95/220/110 mm` optimized fins (`fin_fea`: `q = 12.26 kPa`, `F_n = 102.7 N`, `M_root = 9.915 N·m`, `σ_root = 18.14 MPa` → `15.2×` raw / `7.61×` after `2×` SF, `1st freq = 67.44 Hz`), `500 g` bolted PVC fin mounts, and `850 mm` fiberglass separation coupler.*

**Material Verdict:** **`4.0 mm` 6061-T6 Aluminum** decisively outperforms G10, Carbon Fiber, and Birch Plywood on the exact metrics that matter for a PVC-bodied student competition rocket: highest shear modulus ($G = 26\text{ GPa}$ → `2.48×` flutter margin at thin `4 mm` profile), zero composite delamination around M5 mounting bolts, ductile landing survivability (`500–800 N` elastic), easy precision CNC airfoiling, and low local cost in Bengaluru.

---

### 4.5 Fin Mounting, Attachment & Structural Reinforcement System (Engineered for `4 mm` PVC)

#### Why Surface-Mount & Epoxy-Only TTW Fin Fillets Fail on uPVC
Conventional epoxy exhibits only **`1–3 MPa` lap-shear** and **`0.3–1.0 MPa` peel strength** on abraded uPVC. For `6 mm` radius external fillets (`16 mm` effective couple arm across a `4 mm` fin):
- At `2×` factored flight gust (`20.28 N·m`): fillet peel stress reaches **`0.44 MPa` avg** (peaking higher at leading/trailing edges — **peel onset!**).
- At a `500 N` / `800 N` lateral landing tip hit (`107.5` / `172.0 N·m`): fillet peel stress hits **`2.33 – 3.73 MPa` — instant adhesive debond**.

Therefore, **epoxy on PVC is treated strictly as an aerodynamic gap-filler and seal, NEVER as the primary structural fin joint.**

#### Three-Layer Mechanical-TTW Fin Mounting & Reinforcement Architecture (`500 g` Total, Modeled in `.ork`)

1. **Layer 1 — Precision Through-the-Wall (TTW) Slotting & Axial Trapping (`1445 – 1632 mm`):**
   - Four `4.2 mm × 187 mm` axial slots cut at `0° / 90° / 180° / 270°` (midway between the `4× M6` thrust-cage tie-rods at `45°/135°/225°/315°` and `45°` clear of the launch rail buttons).
   - **`Ø6.0 mm` circular end-relief holes** drilled at both ends of every PVC slot to eliminate sharp `90°` stress-riser corners that propagate cracks in brittle uPVC (`4.87 – 7.79 MPa` slot edge bearing at `500 – 800 N` landing — `6.7× – 10.7×` below uPVC yield once stress risers are removed).
   - `29.5 mm` deep Aluminum fin tabs (`tabOffset = −9 mm` so the `187 mm` tab spans **exact `1445 – 1632 mm`** with `+0.00 mm` interference!) seat solidly onto the **`98 mm OD` fiberglass motor mount tube** (epoxy bonds strongly to abraded fiberglass at `10–15 MPa`!) and are positively trapped axially between the **Middle Centering Ring (`1439 – 1445 mm`)** and the **Aft Thrust/Shear Ring (`1632 – 1650 mm`)**.
2. **Layer 2 — Internal Bolted 6061-T6 Aluminum L-Angle Clamping Brackets (`8×` brackets = `2/fin`, `16× M5` SS Bolts):**
   - **Brackets:** Two **`20 × 15 × 2.0 mm` 6061-T6 extruded Aluminum L-angles (`175 mm` long)** (trimmed from standard `20 × 20 × 2.0 mm` extrusion so the `15 mm` horizontal flange keeps chord curvature drop on the `R = 49 mm` MMT down to `3.0 mm` instead of `5.2 mm`; lightly pre-bent `12°` or bedded in milled-glass-fiber thickened epoxy!) flank each fin tab inside the fin can (`8` brackets total ≈ `250 g`), fitting cleanly inside the `187 mm` ring bay (`1451 – 1626 mm`).
   - **Through-Tab Fasteners:** **`4× M5` A2-70 Stainless Steel bolts + flat washers + nyloc nuts** per fin (`16` total ≈ `88 g`, `44 mm` pitch, `21 mm` end edge distance), positioned at **`r = 61 mm`** (`12 mm` radially above the `R = 49 mm` MMT surface — leaving `4 mm` clean edge margin past a `10 mm` M5 washer on BOTH the `r = 51 mm` inside heel and `r = 69 mm` vertical-leg edge!).
   - **MMT Base Interface (Zero Bore Protrusion!):** Because the `94 mm` motor fits tightly inside the `94 mm` ID fiberglass motor tube, **do NOT pass bolt heads inside the `94 mm` motor bore!** Instead, structurally bond the horizontal `15 × 175 mm` L-angle legs (`26.3 cm² × 2 = 52.5 cm²/fin`) directly onto the abraded **fiberglass motor mount tube** with milled-glass-fiber thickened structural epoxy (epoxy on fiberglass yields `>50 kN` shear capacity — over `100×` flight load!), `3–4` cross-drilled `Ø4 mm` epoxy-rivet holes in each horizontal leg, plus 1-ply `200 gsm` fiberglass tape wrapping over the horizontal legs onto the MMT.
3. **Layer 3 — Continuous `360°` Hoop-Locked Fiberglass Overwrap (`~155 g` cured laminate; total fin-mount assembly `~493 g → 500 g` modeled) & MMA Fillet Seal:**
   - **uPVC Surface Prep:** Wash with detergent → IPA degrease (never soak in acetone, which crazes uPVC) → coarse **80-grit mechanical abrasion** → second IPA wipe → PVC primer.
   - **External Fillets (`6 mm` radius):** Pull smooth external root fillets using a **Methyl Methacrylate Adhesive (MMA)** formulated for thermoplastics (e.g., **Plexus MA300 / Devcon Plastic Welder**) or toughened epoxy strictly as a contoured aerodynamic fillet bed.
   - **Continuous `360°` Hoop Fiberglass Overwrap:** Lay **2 plies of `200 gsm` E-glass twill** (`~0.45 mm` cured) continuously `360°` around the PVC fin can (`1425 – 1650 mm`), wrapping **`40 – 50 mm` up both flanks of each fin root** (mini tip-to-tip hoop lock). Because the laminate forms a closed `360°` structural ring around the `165 mm` cylinder, radial peel forces convert into **pure hoop tension in the E-glass sleeve** — making it mechanically impossible to peel off the PVC tube even under a hard landing!

#### Quantitative Mounting Load & Safety Factor Verification (`M5 A2-70 SS`, `20×15×2 mm` 6061-T6 L-Angles, `187 × 29.5 mm` Tab)
| Load Case (Per Fin) | Root Moment | Through-Tab M5 Bolt Tension *(L-angle alone, `12 mm` arm; yield `6.39 kN`)* | L-Angle Root Bending (`20×15×2 × 175 mm`, `Sy = 276 MPa`) | PVC Slot Edge Bearing (`187 × 4 mm`, `29.5 mm` tab couple) |
|---|---:|---:|---:|---:|
| **Flight Gust Limit (`102.7 N`, `q = 12.26 kPa`, Rev 2.1 `fin_fea`)** | `9.92 N·m` | `207 N/bolt` (**SF `30.9×`**) | `19.3 MPa` (**SF `14.3×`**) | `0.45 MPa` (**SF `116×`**) |
| **Hard Landing `500 N` Lateral Tip Hit** | `107.5 N·m` | `2,240 N/bolt` (**SF `2.85×`**) | `208.9 MPa` (**SF `1.32×`**) | `4.87 MPa` (**SF `10.7×`**) |
| **Extreme Landing `800 N` Lateral Tip Hit** | `172.0 N·m` | `3,583 N/bolt` (**SF `1.78×`**) | `334 MPa` *(ductile yield; bolts & hoop intact)* | `7.79 MPa` (**SF `6.7×`**) |

*(Note: If heavier `20×15×3.0 mm` L-angles are preferred for `2.1×` elastic survival even at `800 N` tip impact, add `+125 g` total mass and re-check CG.)*

#### Fin Alignment & Roll-Coupling Tolerance (`roll_analysis`)
OpenRocket's `roll_analysis` (Rev 2.1) confirmed **zero pitch-roll resonance crossings** across `0.0° – 2.0°` fin cant, with max roll rate scaling linearly (`0.605 rev/s` at `0.50°` cant, `1.209 rev/s` at `1.0°`, exceeding the `2.0 rev/s` limit at `2.0°`). **Build requirement:** Assemble all 4 fins in a laser-cut slip-on alignment jig holding **`90.0° ± 0.3°` spacing and `< 0.5°` cant** before torquing the `16× M5` bolts and curing the hoop overwrap.

#### OpenRocket Modeling of the `500 g` Fin Mounting System
Modeled directly inside `Lower Body Tube - Recovery & Booster (PVC)` as **four symmetric fin-axis `MassComponent` assemblies** (`Fin Mount L-Angles, M5 Bolts & Wrap (0 / 90 / 180 / 270 deg)`, **`125 g` each = `500 g` total**, `length = 175 mm`, `radius = 8 mm`, `radialPosition = 58 mm`, stations `1451 – 1626 mm`), capturing exact axial CG, roll/pitch moments of inertia, `0.0 mm` radial CG offset, and clear cutaway geometry.

---

### 4.6 Nose Cone Stability Trim Ballast
- **Mass & Ogive-Clear Location:** **`950 g`** (`6.5%` of launch mass) of **lead shot + structural epoxy** (`~7.26 g/cm³` packed bulk density, requiring **`130.9 cm³`**) poured into the inverted Tangent Ogive tip from **`x = 30.0 mm` to `77.0 mm`** (exact physical volumetric CG = **`59.9 mm`**). Modeled in OpenRocket as an equivalent `50 mm` cylinder at **`35 – 85 mm`** (`CG = 60.0 mm`, `radius = 18.0 mm`, strictly clearing the `18.65 mm` Tangent Ogive inner wall radius at `x = 35 mm` with zero wall interference!).
- **Effect:** Balances the bolted aft thrust cage, `6 mm` Aluminum lip flange, `500 g` bolted fin mounts, and `3.0 kg` motor, locking pad CG at **`1071 mm`** (`1.657 cal` pad static stability / `1.886 cal` burnout / **`1.505 cal` >100 ft/s PASS**) and placing apogee at **`933.4 m`** (`3 m/s`) / **`906.3 m`** (`6 m/s`) — BOTH cleanly inside `1,000 ± 100 m`.

### 4.7 Zero-AoA Aerodynamic Drag Breakdown (OpenRocket, `Mach 0.30` & `Mach 0.420`)
Total vehicle drag coefficient is **`Cd = 0.3551`** at `Mach 0.30` (`CN_α = 15.14 /rad`, zero aerodynamic penalty from the flush `850 mm` separation seam or flush `6 mm` Aft Lip):
- **Main Body Tube (Upper `600 mm` + Lower `800 mm` PVC = `1400 mm`):** `Cd = 0.1427` (**`40.2%`** — `0.0612` upper + `0.0815` lower skin friction)
- **Aft Base & Lip (`Aft Aluminum Thrust Lip Flange`, `6 mm`):** `Cd = 0.1323` (**`37.3%`** — `0.1317` base drag + `0.0006` friction; **`0.0000` pressure drag**, zero aerodynamic step!)
- **4× Optimized Airfoil Aluminum Fins (`205/95/220`):** `Cd = 0.0585` (**`16.5%`** — `0.0532` friction + `0.0053` pressure)
- **Nose Cone (Ogive):** `Cd = 0.0211` (**`5.9%`** — `0.0181` friction + `0.0030` pressure)
- **2× Rail Buttons (`45°` azimuth):** `Cd = 0.00055` (**`0.15%`**)

---

## 5. Motor Thrust Transfer Architecture & Structural Load Path

### 5.1 Why PVC Requires a Positive Mechanical Thrust Cage
During the `2.26 s` motor burn (`2,379 Ns` total impulse), the motor delivers **`1,054 N` average** and **`1,174 N` peak upward axial thrust** (`3,522 N` factored design load at `SF = 3.0` to cover ignition pressure spikes, dynamic amplification, and motor-to-motor variance).

In fiberglass or phenolic airframes, thick epoxy fillets can carry significant ring-to-tube shear. **On a PVC airframe, relying on epoxy adhesion alone is unsafe** because uPVC has low surface energy (`~1–3 MPa` typical epoxy lap shear even when abraded) and high thermal expansion mismatch — risked debonding would telescope the motor mount straight forward into the recovery bay.

To eliminate adhesive failure completely AND avoid concentrating boost thrust onto bolt holes, the motor bay is engineered as a **flush `6 mm` 6061-T6 Aluminum Aft Thrust Lip Flange** coupled to a **100% mechanically bolted Motor Thrust Transfer Cage** (`stations 1322 – 1656 mm`). Forward boost thrust bears uniformly across the entire 360° squared aft end-face of the `4 mm` PVC shell wall via the machined Aluminum outer lip, while 16 radial shear bolts and 4 axial tie-rods provide full load-sharing redundancy and coast/ejection retention.

### 5.2 Complete Thrust Load Path (Motor → Cage & Lip → PVC Airframe → Payload)

```text
[94 × 313 mm Solid Motor: 1,174 N peak / 3,522 N factored (3×)]
   ├──► Path A (Aft-Flanged Motor): Motor Aft Thrust Ring
   │       └─► Aft 6 mm 6061-T6 Aluminum Thrust Lip Flange (1650–1656 mm, 165 mm OD / 90 mm ID)
   │               ├─► PRIMARY: Outer 4 mm Radial Stepped Lip (157→165 mm OD)
   │               │       └─► Bears directly in 360° end-compression on squared PVC aft rim!
   │               └─► BACKUP: Bolted to Aft 18 mm Birch Plywood Thrust/Shear Ring (1632–1650 mm)
   ├──► Path B (Flat Forward-Closure Motor): Motor Forward Bulkhead
   │       └─► Forward 3 mm 6061-T6 Aluminum Thrust Plate (1334–1337 mm)
   │               └─► Forward 12 mm Birch Plywood Thrust Bulkhead (1322–1334 mm)
   │                       └─► Forward 15 mm Birch Plywood Thrust/Shear Ring (1337–1352 mm)
   ▼
[Unified Motor Thrust Cage — Load Sharing Across Full 334 mm Bay]
   • 4× M6 Stainless Steel (A2-70) Axial Tie-Rods at r = 64 mm (45°, 135°, 225°, 315°, 334 mm L)
     clamping Forward Thrust Bulkhead directly to Aft Aluminum Thrust Lip Flange!
   • 94 mm ID / 98 mm OD × 313 mm Fiberglass Motor Mount Tube (2.0 mm wall, parallel axial compression)
   • Middle 6 mm Centering Ring (1439–1445 mm) + 4× Aluminum TTW Fin Tabs locked in PVC slots + 8× Bolted L-Angles
   ▼
[Dual Redundant Transfer to 4 mm PVC Airframe — Zero Glue Reliance]
   • PRIMARY BOOST PATH: Full 360° direct end-bearing on PVC rim via 6 mm Al Outer Thrust Lip
     (2,023 mm² contact area → 0.553 MPa OpenRocket verified bearing stress; 90× below PVC yield!)
   • REDUNDANT SHEAR & RETENTION PATH: 8× M6 Countersunk SS Radial Shear Bolts at Forward Ring
     (1345 mm) + 8× M6 Countersunk SS Radial Shear Bolts at Aft Ring (1640 mm) into internal
     threaded anchor blocks (16 bolts total; holds cage rigidly during coast, ejection & landing)
   ▼
[4 mm PVC Main Body Tube Shell (Lower 800 mm + Upper 600 mm = 1400 mm, A = 2,023 mm²)]
   └─► Axial shell compression across the 850 mm Fiberglass Separation Coupler (403 N axial, 18.54 N·m
       gust bending → 252.7 kPa PVC / 1.13 MPa coupler stress) up to Payload Bulkhead (750 mm) & Nose Cone (250 mm).
```

### 5.3 Lip Design, Dual-Compatibility & Thermal Protection Features
- **Machined Outer Thrust Lip (`157 → 165 mm` OD, `6 mm` thick 6061-T6 Al):** Sits completely flush with the `165 mm` PVC outer diameter (**zero aerodynamic drag step**), contacting all **`2,023 mm²`** of the `4 mm` PVC wall end-face in pure uniform compression (`553.3 kPa` peak bearing stress verified directly by OpenRocket's `structural_loads` engine!).
- **Removable Inner Motor Retention Lip (`90 mm` ID bore):** A bolted `6061-T6` aluminum aft retainer cap (**`114 mm` OD / `90 mm` ID × `3 mm` thick**, `2 mm` radial overlap on the `94 mm` motor casing) fastens onto the aft face of the `6 mm` flange via **`4× M5` SS SHCS on a `Ø104 mm` BCD (`0°/90°/180°/270°`)** *after* sliding the motor in from the rear — clearing the `4× M6` tie-rod washers (`r = 58 – 70 mm` at `45°/135°/225°/315°`) cleanly with zero fastener interference.
- **Compatible with BOTH Aft-Flanged and Forward-Bearing `94 × 313 mm` Motors:** Forward-bearing motors push on the `3 mm Al + 12 mm Ply` Forward Thrust Bulkhead (`1322 – 1337 mm`), which transfers into both the 8 forward radial shear bolts AND down the 4× M6 tie-rods onto the `6 mm` Aft Aluminum Thrust Lip Flange.
- **Gas-Tight Recovery Barrier:** Because the motor is plugged (electronic apogee deployment), the solid `12 mm Ply + 3 mm Al` Forward Thrust Bulkhead acts as a rigid thermal shield isolating the `2400 mm` parachute bay from motor casing heat.
- **Integrated Aft Rail Button Backing:** Extending the flush `Aft Thrust/Shear Ring` to `18 mm` (`1632 – 1650 mm`) seats the Aft Rail Button (`1640 mm`) directly over solid structural plywood.

### 5.4 Structural Stress & Safety Factor Verification (`F_peak = 1,174 N`, `F_design = 3,522 N`)

| Load-Path Component / Failure Mode | Stress / Load at Peak (`1,174 N`) | Stress / Load at `3×` Design (`3,522 N`) | Material / Component Capacity | Safety Factor (vs. Peak) |
|---|---|---|---|---|
| **Aft Al Outer Thrust Lip — PVC Rim End-Bearing** (`2,023 mm²`, OpenRocket verified `1,147 N` axial at `t = 1 s`) | **`0.553 MPa`** (`553.3 kPa`, OpenRocket) | `1.74 MPa` | `52 MPa` (uPVC yield; `44.2×` margin above `2×` SF) | **`90×`** (**`44.2×`** after `2×` SF) |
| **Aft `6 mm` 6061-T6 Al Outer Lip — Circumferential Shear** (`A = 2,959 mm²`) | **`0.40 MPa`** | `1.19 MPa` | `160 MPa` (6061-T6 shear yield) | **`403×`** |
| **Forward `3 mm` 6061-T6 Al Thrust Plate Bending** (`17 mm` radial span to `r = 64 mm` tie-rods) | `38.7 MPa` (Al alone) | `116.0 MPa` (Al alone) | `276 MPa` (6061-T6 yield; `>15×` w/ `12 mm` ply) | **`7.1×`** (`>15×` composite) |
| **Forward `3 mm` Al Plate Punch Shear** (`94 mm` perimeter) | `1.33 MPa` | `3.98 MPa` | `160 MPa` (6061-T6 shear yield) | **`120×`** |
| **4× M6 A2-70 SS Tie-Rods — Axial Tension** (`A_s = 20.1 mm²` ea.) | `1,174 N` | `3,522 N` | `36.2 kN` (`450 MPa` yield) | **`30.8×`** |
| **4× M6 SS Tie-Rods — Euler Column Buckling** (`L = 187 mm`, $K = 0.5$) | `1,174 N` | `3,522 N` | `28.05 kN` (`7.01 kN/rod`) | **`23.9×`** |
| **Fiberglass Motor Tube Compression** (`98/94 mm`, `2.0 mm` wall, `A = 603 mm²`) | `1.95 MPa` | `5.84 MPa` | `200 MPa` (G10 compressive) | **`103×`** |
| **16× M6 SS Radial Shear Bolts — Single Shear** *(backup path)* | `73.4 N/bolt` (`147 N` on 8) | `220 N/bolt` (`440 N` on 8) | `5,226 N/bolt` (`260 MPa` shear) | **`71×`** (`35×` on 8 bolts) |
| **`4 mm` PVC Wall Bearing at M6 Bolts** *(backup path, `24 mm²/bolt`)* | `3.06 MPa` (`6.11 MPa` on 8) | `9.17 MPa` (`18.3 MPa` on 8) | `52 MPa` (uPVC tensile/bearing yield) | **`17.0×`** (`8.5×` on 8 bolts) |
| **PVC Body Shell Axial Compression & Buckling** (`A = 2,023 mm²`) | `0.58 MPa` / `1.17 kN` | `1.74 MPa` / `3.52 kN` | `52 MPa` / `>120 kN` (NASA SP-8007) | **`90× – 100×`** |
| **Aft Motor Retention Lip (Coast / Ejection Pull, `~150 N`)** | `150 N` aft | `450 N` aft | `>15 kN` (`4× M5` SHCS + `3 mm` Al cap) | **`>100×`** |

**Result:** With the **`6 mm` Aluminum Outer Thrust Lip**, boost thrust is transferred uniformly across the entire PVC pipe wall at **`0.55 MPa` (`90×` below PVC yield)** — while the `16× M6` radial bolts and `4× M6` tie-rods independently provide `≥ 17×` redundant shear/bearing capacity and `>130×` motor retention safety.

### 5.5 Complete Dimensional & Hardware Specification of the Thrust Cage & Outer Lip

Every dimension of the thrust-transfer sub-assembly is tabulated below for fabrication, CAD modeling, and inspection:

| Part / Feature | Material | Outer Dia. (mm) | Inner Dia. / Bore (mm) | Axial Length / Thick. (mm) | Rocket Station (mm) | Fastener / Bolt Pattern & Fit Details | Modeled Mass |
|---|---|---|---|---|---|---|---|
| **Forward Thrust Bulkhead** | Birch Plywood (`630 kg/m³`) | `157.0` (snug slip in PVC) | Solid (`0` bore) | `12.0` | `1322 – 1334` | `4× Ø6.5 mm` tie-rod holes on `Ø128 mm` BCD (`45°/135°/225°/315°`); seals parachute bay | `146.4 g` |
| **Forward Thrust Plate** | 6061-T6 Aluminum (`2700 kg/m³`) | `148.0` | Solid (`0` bore) | `3.0` | `1334 – 1337` | Match-drilled `4× Ø6.5 mm` on `Ø128 mm` BCD; bonded/bolted to aft face of Forward Bulkhead; backs `94 mm` motor forward closure directly | `139.3 g` |
| **Forward Thrust/Shear Ring** | Birch Plywood (`630 kg/m³`) | `157.0` | `98.0` | `15.0` | `1337 – 1352` | `4× Ø6.5 mm` axial tie-rod holes (`Ø128 mm` BCD) + **`8×` radial M6 threaded anchor blocks** centered at `1345 mm` (`22.5°` increments clearing fins & tie-rods) | `111.7 g` |
| **Motor Mount Tube (`94 mm`)** | Fiberglass (`1850 kg/m³`) | `98.0` (`2.0 mm` wall) | **`94.0`** (exact motor OD) | **`313.0`** (exact motor L) | `1337 – 1650` | Seats flush against Forward Thrust Plate (`1337 mm`) and Aft Aluminum Thrust Lip Flange (`1650 mm`) | `349.3 g` |
| **Middle Centering Ring** | Birch Plywood (`630 kg/m³`) | `157.0` | `98.0` | `6.0` | `1439 – 1445` | `4× Ø6.5 mm` axial tie-rod holes (`Ø128 mm` BCD); forms forward mechanical stop for all 4 Aluminum TTW fin tabs (`1445 mm`, `+0.00 mm` gap) | `44.7 g` |
| **Aft Thrust/Shear Ring** | Birch Plywood (`630 kg/m³`) | `157.0` | `98.0` | **`18.0`** | `1632 – 1650` | Flush with aft PVC end (`1650 mm`); `4× Ø6.5 mm` tie-rod holes (`r = 64 mm`, `11.25 mm` solid plywood outside hole) + **`8×` radial M6 anchor blocks** at `1640 mm` (`22.5°` increments) + **direct M5 insert (`8 mm` deep, `3.25 mm` clear of tie-rod) backing Aft Rail Button (`1639.5 mm, 45°`)**; forms aft stop for `187 mm` fin tabs | `134.0 g` |
| **Aft Aluminum Thrust Lip Flange** | 6061-T6 Aluminum (`2700 kg/m³`) | **`165.0`** (flush w/ PVC OD) | **`94.0`** pass-through bore (`90.0` w/ cap) | **`6.0`** | `1650 – 1656` | **`4.0 mm` wide outer stepped PVC-bearing lip (`157 → 165 mm` OD, `2,023 mm²` rim area)** bearing flat against squared PVC aft face; `4× Ø6.5 mm` tie-rod holes (`Ø128 mm` BCD at `45°/135°/225°/315°`); `4× M5` tapped holes (`Ø104 mm` BCD at `0°/90°/180°/270°`) for retention cap | `243.3 g` *(ring `234 g` + `31 g` cap = `265 g`; `+22 g` margin inside hardware)* |
| **Removable Motor Retention Cap (Inner Lip)** | 6061-T6 Aluminum | **`114.0`** (`r = 57 mm`, clears `r = 58–70 mm` tie-rod washers) | **`90.0`** (`2.0 mm` radial inner lip) | `3.0` | Aft face of flange (`1656 mm`) | Bolts to `6 mm` Aft Flange via `4× M5` SS SHCS on `Ø104 mm` BCD (`0°/90°/180°/270°`) after loading motor from rear; retains motor against coast/ejection drag & catches aft motor casing flanges | *(31 g; in flange & hardware)* |
| **Axial Tie-Rods (4×)** | A2-70 Stainless Steel | `M6` (`6.0 mm` nominal) | — | `334.0` | `1322 – 1656` | `r = 64.0 mm` (`Ø128 mm` BCD) at `45°, 135°, 225°, 315°` (midway between fins); nyloc nuts + thick SS washers + blue Loctite preloading Forward Bulkhead to Aft Lip Flange | `232 g` *(part of 380 g)* |
| **Radial Shear Bolts & Anchor Hardware** | A2-70 Stainless Steel + Al/Steel blocks | `16× M6` flathead (`90°` countersunk) | — | `20 mm` shank | `8×` at `1345 mm`, `8×` at `1640 mm` | Flush countersunk in `4 mm` PVC wall (`Ø6.2 mm` hole, `0` external protrusion); spaced at `22.5° + 45°k` to clear both fins (`0°/90°`) and tie-rods (`45°`) | `148 g` *(part of 380 g)* |

### 5.6 Why Each Thrust-Transfer Decision Was Taken & How It Affects the Rocket

1. **Why add a `6 mm` Aluminum Outer Thrust Lip Flange on top of the `16× M6` radial shear bolts?**
   - *Reason:* Even though `16× M6` radial bolts already cleared PVC bearing stress with an `8.5× – 17×` margin (`3.06 – 6.11 MPa`), radial bolts still concentrate axial loads around 16 drilled holes in thermoplastic uPVC, which can creep or ovalize under repeated thermal/ignition shock cycles. Adding a **`6 mm` thick `165 mm OD` 6061-T6 Aluminum outer thrust lip** transfers 100% of forward boost thrust directly into the full **`2,023 mm²` squared aft rim** of the `4 mm` PVC wall in uniform 360° end-compression.
   - *Effect on Stress & Performance (Stage 4 → Stage 5):* Cuts PVC peak boost bearing stress by **`5.5× – 11×`** (from `3.06–6.11 MPa` at bolt holes down to **`0.553 MPa`**, OpenRocket-verified **`44.2×` margin above `2×` SF**), adds **zero pressure drag** (`Cd` at `M 0.3` changes by only `+0.0004`), and adds only `+151 g` net mass over the Stage 4 bolted cage (Stage 5 apogee `961.7 m`; final Rev 2.1 apogee after optimized fins, `500 g` fin mounts & `850 mm` separation coupler is **`933.4 m`**).
2. **Why thicken the Aft Thrust/Shear Ring from `12 mm` (recessed) to `18 mm` (flush at `1632 – 1650 mm`)?**
   - *Reason:* Moving the Aft Ring flush with the aft end of the `1400 mm` PVC tube (`1650 mm`) lets the `6 mm` Aft Aluminum Thrust Lip Flange seat simultaneously and gap-free against BOTH the PVC rim (`157 → 165 mm`) and the plywood ring (`98 → 157 mm`). Thickening it to `18 mm` gives solid threading/anchor depth for the 8 aft M6 shear bolts AND lets the **Aft Delrin Rail Button (`1639.5 mm, 45°`)** screw directly into an `8 mm` deep M5 insert in solid plywood (`3.25 mm` clear of the `r = 64 mm` tie-rod hole) rather than thin PVC wall alone.
   - *Effect:* Eliminates an extra backing block for the aft rail button, traps the optimized **`187 mm` TTW fin tabs (`1445 – 1632 mm`, `tabOffset = −9 mm`)** with exact `+0.00 mm` axial fit, and eliminates any axial slop in the aft thrust stack.
3. **Why include BOTH a Forward Thrust Bulkhead (`12 mm Ply + 3 mm Al`) AND an Aft Thrust Lip Flange (`6 mm Al`)?**
   - *Reason:* Competition `94 × 313 mm` solid motors may transmit thrust either through a rear casing thrust ring/flange OR via a flat forward closure bearing against an internal forward stop. Clamping both ends together with **4× M6 axial tie-rods** guarantees that whichever end of the motor bears axial thrust, the load immediately distributes into the full thrust cage and onto the `6 mm` outer PVC bearing lip — while the closed forward bulkhead also serves as a rigid heat/gas shield for the `2400 mm` parachute bay.
4. **Why rebalance nose trim ballast (`600 g → 1.00 kg` in Stage 4/5, then refined to `950 g` at `35 – 85 mm` in Rev 2.1)?**
   - *Reason:* Adding the bolted aft thrust cage, `6 mm` Al lip, and `500 g` fin mounts moved launch CG aft, while the Rev 2.1 geometry audit revealed that potting `950 g` of lead shot + epoxy inside the actual nose-tip cavity (`x = 30 – 77 mm`, exact volumetric CG `60 mm`) eliminated a `2 mm` inner-wall protrusion and increased the lever arm — achieving **`1.657 cal` pad / `1.886 cal` burnout / `1.505 cal` >100 ft/s (PASS)** while keeping BOTH nominal (`933.4 m`) and windy (`906.3 m`) apogees squarely inside **`1,000 ± 100 m`**.

### 5.7 How the Airframe Split, Thrust Cage & Lip Were Modeled in OpenRocket

Every structural element was faithfully modeled in `IN-SPACe_2027_UVCE_Marvel.ork` without distorting the mandatory reference airframe geometry:

1. **Exact `1400 mm` Split PVC Airframe & `850 mm` Separation Coupler (`Upper 600 mm + Lower 800 mm`):**
   - `Upper Body Tube - Payload & Avionics (PVC)` (`250 – 850 mm`, `600 mm` L) + `Lower Body Tube - Recovery & Booster (PVC)` (`850 – 1650 mm`, `800 mm` L) total **exact `1400.0 mm`** (`165 mm OD / 157 mm ID`, `3.937 kg` PVC).
   - `Avionics Separation Coupler (Fiberglass)` (`TubeCoupler`, `760 – 960 mm`, `200 mm` L, `157 mm OD / 153.8 mm ID`, `1.6 mm` wall, `289 g`) bridges `90 mm` into the upper tube and `110 mm` (`0.67 D`) slip-fit into the lower tube, providing a true physical parachute deployment seam verified automatically by OpenRocket's `structural_loads` (`18.54 N·m` gust bending → `252.7 kPa` PVC wall / `1.13 MPa` coupler stress).
2. **External Flush `6 mm` Lip (`BodyTube` child of `Sustainer`):**
   - Component name: `Aft Aluminum Thrust Lip Flange (6mm Al)` (`top = 1650 mm`, `length = 6 mm`, `outerDiameter = 165 mm`, `thickness = 37.5 mm` → `innerDiameter = 90 mm`, `material = Aluminum`).
   - *Why modeled this way:* Keeping the PVC tubes at **exact `1400.0 mm`** (`250 – 1650 mm`) and attaching the `6 mm` lip immediately aft as a `165 mm OD` aluminum tube preserves 100% compliance with the problem-statement PVC length, accurately models its exact mass (`243.3 g`) and wetted skin, AND causes OpenRocket's `structural_loads` solver to automatically create and verify the exact **`Lower Body Tube (PVC) / Aft Aluminum Thrust Lip Flange` compression joint at `1650 mm`** (`1,147 N` axial load → `553.3 kPa` wall bearing stress).
3. **Symmetric 4-Quadrant Tie-Rod & Bolt Representation (`4× MassComponent`):**
   - Components: `Tie-Rod & Shear Bolts (NE 45 deg / NW 135 deg / SW 225 deg / SE 315 deg)` — four identical `95 g` rods (`380 g` total), `radius = 5 mm`, `length = 334 mm`, `axialOffset = 472 mm` from `Lower Body Tube` top (`1322 – 1656 mm`), placed at `radialPosition = 64 mm` and azimuths `45°, 135°, -135°, -45°`.
4. **Stacked Bulkheads, Rings & Synchronized Flush Fin Tabs (`tabOffset = −9 mm`):**
   - `Forward Thrust Bulkhead (12mm Ply)` (`1322 – 1334 mm`, `OD 157 mm`) and `Forward Thrust Plate (3mm Al)` (`1334 – 1337 mm`, `OD 148 mm`) seat directly on the forward face of the `313 mm` fiberglass `Motor Mount Tube (94 mm)` (`1337 – 1650 mm`, `94 mm ID / 98 mm OD`, `2.0 mm` wall).
   - `Forward Thrust/Shear Ring (15mm Ply)` (`1337 – 1352 mm`), `Middle Centering Ring` (`1439 – 1445 mm`), and `Aft Thrust/Shear Ring (18mm Ply)` (`1632 – 1650 mm`) are modeled as `CenteringRing` components auto-matched to the `157 mm` PVC ID and `98 mm` motor-tube OD.
   - `Fins (4x Trapezoidal)` TTW tabs are explicitly shifted forward with **`tabOffset = −9 mm`** (`187 mm` length × `29.5 mm` height → exact **`1445.0 – 1632.0 mm`**), verified to `+0.00 mm` clearance against both the Middle and Aft rings.

---

## 6. Recovery, Rail Guidance & Airframe Verification

- **Main Parachute Sizing & Mid-Airframe Separation (`850 mm` Coupler):** **`2400 mm` diameter** hemispherical/elliptical ripstop nylon canopy (`Cd = 0.97`, nominal area `4.524 m²`, 12× `2400 mm` braided nylon shroud lines, `331.9 g`), deployed electronically at apogee via the **`850 mm` mid-airframe separation joint** (`1.6 mm` G10 fiberglass coupler spanning `760 – 960 mm` with `4× M3` nylon shear pins at `850 mm`, `SF = 2.1×` vs max-q gust).
  - **Steady Vertical Descent Rate:** **`7.06 m/s`** worst-case (`13.42 kg`, payload retained; `7.50 m/s` total ground-hit vector speed in `3 m/s` wind), dropping to **`~6.79 m/s`** vertical after the `1 kg` CAN-7-USAT separates.
  - **Opening Loads (Knacke calculations):** At `16.16 m/s` deployment true airspeed (`12.59 m/s` horizontal ground speed + wind), finite-mass inflation load is **`242.1 N`** (`0.59 s` fill time); conservative infinite-mass design load is **`897.3 N`**.
  - **Harness & Hardware Rating:** All recovery load-path components (`5 m` of `14 mm` tubular nylon shock cord, quick links, swivels, and Avionics Aft Bulkhead U-bolt at `960 mm`) shall be rated for **`≥ 1,800 N` (`~185 kgf`)** working load (`2×` conservative design load).
- **Launch Rail Buttons (`45°` Fin-Clear Azimuth):** Two **Delrin (POM)** rail buttons mounted inline at **`45°` azimuth** (dead-center between `0°` and `90°` fins, `±22.5°` clear of radial M6 shear bolts) at stations **`1016.5 mm`** (`55 mm` forward of launch CG, `56.5 mm` clear aft of the `760 – 960 mm` sliding coupler, backed by an internal hardwood/Al block) and **`1639.5 mm`** (**screwed into an `8 mm` deep M5 insert inside the `18 mm` Aft Thrust/Shear Ring**, `3.25 mm` radially clear of the `45°` M6 tie-rod), giving **`623 mm`** spacing, **`3,584 mm`** guided travel on a `3.6 m` rail, and only **`0.136°`** total pointing error.
- **Fin Flutter Margin (NACA TN 4197 Screening Calculation):** Sea-level flutter velocity **`352.1 m/s`** (`354.8 m/s` at burnout altitude `160 m`) vs. maximum airspeed **`142.5 m/s`** → **`2.49×` safety margin** (exceeds `1.50×` requirement — **PASS**).
- **Airframe Joint Loads (OpenRocket Quasi-Static Rigidity Check — All 3 Structural Joints Verified):**
  - **Nose Cone / Upper PVC Joint (`250 mm`):** At `q_max = 12.26 kPa` (`Mach 0.420`) + `8.33 m/s` gust, max axial compression `138.3 N` and bending moment `4.77 N·m` produce **`67.2 kPa`** wall stress vs. `50 MPa` PVC allowable (**`372×` margin above `2×` SF — PASS**).
  - **Upper PVC / Lower PVC Separation Coupler Joint (`850 mm`):** Max axial compression `403.2 N` and max-q gust bending moment `18.54 N·m` produce **`252.7 kPa`** PVC wall stress (**`99×` margin above `2×` SF**) and **`1.13 MPa`** combined bending+axial stress in the `1.6 mm` G10 fiberglass coupler (**`212×` below `240 MPa` G10 strength — PASS**).
  - **Lower PVC Tube / Aft Thrust Lip Joint (`1650 mm`):** At `t = 1.0 s` peak thrust (`1,147 N` net axial compression on the rim), wall bearing stress is only **`553.3 kPa`** (**`44.2×` margin above `2×` SF — PASS**).

---

## 7. Verified 6-DOF Flight Simulation Results (Final Revision 2.1 Audited)

Simulations were run in OpenRocket (`RK4Simulator`, Barrowman aerodynamics, sea-level ISA atmosphere, `3.6 m` rail, `2°` tilt from vertical) for both nominal (`3 m/s`) and breezy crosswind (`6 m/s` / `21.6 km/h`) launch conditions:

![Flight Altitude Profile](plots/flight_profile.svg)

| Flight Metric | Nominal (`3 m/s` wind) | Crosswind (`6 m/s` wind) | Status / Target |
|---|---|---|---|
| **Launch / Burnout Mass** | `14.62 kg` / `13.42 kg` | `14.62 kg` / `13.42 kg` | Includes bolted cage, lip, `500 g` fin mounts & `850 mm` coupler |
| **Static Stability (Mach 0.3)** | **`1.657 cal`** pad → **`1.886 cal`** burnout | Same | Target `1.5 – 2.5 cal` (PASS) |
| **In-Flight Ascent Stability** | `1.337 cal` exit → **`1.505 cal`** (>100 ft/s) → **`1.906 cal`** | `1.102 cal` exit → `1.292 cal` (>100 ft/s) → `1.903 cal` | **≥ 1.50 cal >100 ft/s nominal (PASS)** |
| **Rail Exit Velocity** | **`21.43 m/s`** (`20.86 m/s` aft button) | `21.43 m/s` | `> 18–20 m/s` safe (PASS) |
| **Average T/W on Rail (Motor Avg)** | **`6.67:1`** (`7.35:1`) | `6.67:1` (`7.35:1`) | Target `≥ 5:1` (PASS) |
| **Max Velocity / Max Mach** | **`142.1 m/s`** (`Mach 0.420`) | `141.6 m/s` (`Mach 0.421`) | Cleanly subsonic |
| **Max Acceleration** | **`7.39 G`** (`72.44 m/s²`) | `7.43 G` (`72.83 m/s²`) | `< 10 G` gentle on CanSat |
| **Burnout Time / Altitude** | `2.28 s` / `166.0 m` | `2.28 s` / `164.1 m` | — |
| **Apogee Altitude / Time** | **`933.4 m`** at `14.35 s` | **`906.3 m`** at `14.09 s` | **Both cleanly inside `1,000 ± 100 m`!** |
| **Deployment True Airspeed / Ground Speed** | `16.16 m/s` (`12.59 m/s` horiz.) | `25.66 m/s` (`19.87 m/s` horiz.) | Clean deployment |
| **Steady Vertical Descent / Touchdown Speed** | **`7.06 m/s`** vert. (`7.50 m/s` total; `6.79 m/s` post-payload) | `7.05 m/s` vert. (`9.32 m/s` total) | Safe recovery speed |
| **Landing Distance / Flight Time** | `196.3 m` / `145.5 s` | `464.3 m` / `141.8 s` | Compact recovery zone |
| **OpenRocket Flight Warnings** | **0 (None)** | **0 (None)** | Clean flight |

*Note: Aerodynamic and trajectory values are OpenRocket 6-DOF Barrowman simulation estimates; flutter speed is a NACA TN 4197 screening calculation; parachute opening loads are Knacke finite- and infinite-mass estimates; thrust-cage stresses are first-principles structural hand calculations cross-checked by OpenRocket's `structural_loads` joint solver. All margins must be verified through physical ground and retention pull tests prior to flight.*

---

## 8. Design Evolution & Master Engineering Decision Log

### 8.1 Quantified Impact Across All Design Iterations (Verified OpenRocket 6-DOF Runs)

Every major design modification was re-simulated in OpenRocket under identical launch conditions (`3.6 m` rail, `2°` launch tilt, `3 m/s` nominal & `6 m/s` crosswind, sea-level ISA) to quantify its exact mass, stability, apogee, structural, and flutter impact:

| Design Stage | Configuration Summary | Total Length (mm) | Dry / Pad / Burnout Mass (kg) | Pad CG → Burnout CG / CP (mm) | Static Stab. Pad → Burnout (cal) | Nominal Apogee (`3 m/s`) / Windy (`6 m/s`) | Rail Exit (m/s) / Rail T/W | Max Mach / Peak Accel (G) | Fin Flutter Margin | Thrust-to-PVC Load Path & Margin |
|---|---|---|---|---|---|---|---|---|---|---|
| **Stage 1** *(Initial Baseline)* | Reference PVC frame + synthetic `INSPACE-K880` (`94×313`, `3 kg`, `2,504 Ns`) + `6 mm` glued CRs + `570 g` ballast | `1650` | `9.78` / `12.78` / `11.48` | `1061 → 1012` / `1331` | `1.638 → 1.934` | `1,184 m` / — | `22.68` / `7.18:1` | `0.491` / `7.50 G` | `2.13×` | Epoxy-only CRs on PVC *(unsafe)*; synthetic motor curve |
| **Stage 2** *(COTS Motor + Adapter)* | Native COTS `CTI Pro75-2G 2412K1085-P` (`75×350`, `2.43 kg`, `2,379 Ns`) inside `94→75 mm` fiberglass adapter (`+329 g`) + `570 g` ballast | `1650` | `10.11` / `12.54` / `11.34` | `1049 → 1004` / `1331` | `1.713 → 1.986` | `1,130 m` / `1,099 m` | `23.33` / `7.69:1` | `0.495` / `8.76 G` | `2.10×` | Real certified curve, but non-spec `75 mm` adapter & `2.43 kg` motor |
| **Stage 3** *(Hybrid Ref. Motor)* | Exact `CTI 2412K1085-P` curve & `1.199 kg` prop fitted into spec `94×313 mm, 3.000 kg` body (`2412K1085-94x313.rse`), direct `94 mm` mount + `600 g` ballast | `1650` | `9.81` / `12.81` / `11.61` | `1059 → 1014` / `1331` | `1.652 → 1.924` | `1,103 m` / `1,072 m` | `22.77` / `7.53:1` | `0.484` / `8.55 G` | `2.15×` | Exact PDF motor dims/mass + certified curve; still glued `6 mm` CRs |
| **Stage 4** *(Bolted Thrust Cage)* | Added `12mm Ply + 3mm Al` Fwd Thrust Bulkhead, `15mm`/`12mm` Shear Rings, internal `4mm` Al aft plate, `4× M6` SS tie-rods, `16× M6` radial bolts + `1.00 kg` ballast | `1650` | `11.12` / `14.12` / `12.92` | `1056 → 1016` / `1331` | `1.666 → 1.912` | **`976.1 m`** / **`948.0 m`** | `21.67` / `6.88:1` | `0.436` / `7.68 G` | `2.39×` | 100% bolted (`3.06–6.11 MPa` PVC bolt bearing → `8.5×–17×` to yield); apogee inside `1,000±100 m` |
| **Stage 5 (Rev 1.3)** *(Cage + `6 mm` Al Outer Lip)* | Replaced internal `4 mm` Al plate with **flush `6 mm` 6061-T6 Al Outer Thrust Lip Flange (`165 mm OD / 90 mm ID`, `1650–1656 mm`)**, flush `18 mm` Aft Ring, `222 mm` fin tabs, `334 mm` tie-rods | `1656` (`1400` PVC exact) | `11.27` / `14.27` / `13.07` | `1063 → 1023` / `1331` | `1.626 → 1.865` | `961.7 m` / `934.1 m` | `21.40` / `6.81:1` | `0.431` / `7.59 G` | `2.42×` | 360° PVC rim bearing `0.553 MPa` (`44.2×` over `2×` SF); fins not yet optimized & L-angle hardware not yet modeled |
| **Stage 6 (Rev 2.0)** *(Optimized Fins + Bolted PVC Fin Mounts)* | Optimized fins to `205 / 95 / 220 / 110 mm` (`4 mm` Al, Airfoil, `−217 g`), moved Middle Ring to `1439–1445 mm`, modeled real `500 g` PVC fin mounts | `1656` (`1400` PVC exact) | `11.55` / `14.55` / `13.35` | `1073 → 1036` / `1345` | `1.644 → 1.873` | `939.9 m` / `913.0 m` | `21.56` / `6.70:1` | `0.422` / `7.43 G` | `2.48×` | Pre-audit: fin tab had `9 mm` Aft Ring overlap, rail buttons at `180°` fin azimuth, nose ballast clipped ogive wall, parachute lacked separation seam |
| **Stage 7 (Final Rev 2.1 Audited)** *(Full Collision Audit & `850 mm` Separation Coupler)* | Fixed all 4 audit errors: split `1400 mm` PVC into `600 + 800 mm` with `1.6 mm` G10 fiberglass `850 mm` separation coupler + redundant dual altimeters/batteries, shifted TTW fin tabs (`tabOffset = −9 mm` → exact `1445–1632 mm`), rotated rail buttons to `45°` fin-clear azimuth, resized MMT to `2.0 mm` FG (`SF 103×`), moved `950 g` nose ballast to ogive-clear `35–85 mm` (`r = 18 mm`) | **`1656`** (`1400` PVC exact) | **`11.62`** / **`14.62`** / **`13.42`** | **`1071 → 1034`** / **`1345`** | **`1.657 → 1.886`** (**`1.505`** >100 ft/s) | **`933.4 m`** / **`906.3 m`** | **`21.43`** / **`6.67:1`** | **`0.420`** / **`7.39 G`** | **`2.49×`** | **ZERO geometric collisions; all 3 airframe joints verified (`372×` nose / `99×` coupler / `44.2×` Al lip); both nominal & windy apogee inside `1,000±100 m`!** |

### 8.2 Master Summary of Engineering Decisions & Trade-Offs

| Subsystem | Final Decision | Why Chosen (Engineering Rationale) | How It Was Modeled in OpenRocket |
|---|---|---|---|
| **Main Airframe & `850 mm` Separation Joint** | Split **`1400.0 mm` PVC tube** (`600 mm` Upper `250–850 mm` + `800 mm` Lower `850–1650 mm`, `165 OD / 157 ID`, `4 mm` wall, `3.937 kg`) joined by a `200 mm` × `1.6 mm` G10 fiberglass **Avionics Separation Coupler** (`760–960 mm`, `289 g`) | Strictly satisfies exact `1400 mm` PVC spec while creating a true physical parachute deployment seam (`4× M3` nylon shear pins at `850 mm`) and an RF-transparent `190 mm` Avionics Bay (`SF = 212×` under `18.54 N·m` gust) | Two flush PVC `BodyTube`s (`600 + 800 = 1400 mm`) + `TubeCoupler` (`Fiberglass`, `760–960 mm`, `157/153.8 mm`) + `Payload Aft` (`750 mm`) & `Avionics Aft` (`950 mm`) bulkheads |
| **Propulsion Model** | Hybrid `2412K1085-94x313.rse`: `CTI Pro75-2G 2412K1085-P` curve (`2,379 Ns`, `1,199 g` prop) inside `94×313 mm, 3.000 kg` envelope | No COTS vendor makes `94 mm` casings; `CTI K1085-P` beat AeroTech/Loki/AMW candidates on balanced T/W (`6.7–7.4:1`), gentle G-load (`<7.5 G`), and `~1 km` apogee while keeping exact PDF motor size & mass | Custom `.rse` generated via `create_custom_motor` using all 39 certified CTI knot points extracted from OpenRocket DB (`1.801 kg` dry casing + `1.199 kg` prop = `3.000 kg`) |
| **Nose Cone** | `250 mm` Tangent Ogive (`165 OD`, `4 mm` PVC, `50 mm` capped shoulder, `721.6 g`) | Low subsonic `Mach 0.42` favors low-friction smooth profiles (`compare_shapes`); provides exact `131 cm³` tip cavity (`30–77 mm`) for trim ballast and cleanly caps the `450 mm` payload bay | `NoseCone` (`OGIVE`, `shapeParameter = 1`, `L = 250 mm`, `shoulderL = 50 mm`, `shoulderOD = 157 mm`, capped) |
| **Four-Fin Set & PVC Mounting** | 4× Optimized Swept Trapezoidal `4 mm` **6061-T6 Al**, Airfoil (`205` root / `95` tip / `220` span / `110` sweep, `187×29.5 mm` TTW tabs at **`tabOffset = −9 mm`**) + **`8×` `20×15×2 mm` Al L-angles + `16× M5` SS bolts (`r = 61 mm`) + `360°` 2-ply E-glass hoop overwrap** (`500 g`) | Won 7-planform, 4-sweep & 16-material studies: `205 mm` root shifts CP aft (`1345 mm`), `tabOffset = −9 mm` gives `+0.00 mm` flush ring fit, `4 mm` 6061-T6 delivers **`2.49×`** flutter & ductile landing survival, and bolted L-angles + hoop wrap eliminate PVC fillet peel failure | `TrapezoidFinSet` (`finCount = 4`, `Aluminum`, `AIRFOIL`, `187×29.5 mm` tabs, `tabOffset = −9 mm`) + `4× 125 g` symmetric fin-axis `MassComponent` assemblies (`0°/90°/180°/270°`, `r = 58 mm`, `1451–1626 mm`) |
| **Nose Trim Ballast** | `950 g` lead shot + epoxy potted at `30 – 77 mm` (exact CG `60 mm`) | Counteracts aft PVC, motor, thrust cage & fin mounts with zero ogive-wall interference; locks stability at `1.657 cal` pad / **`1.505 cal` >100 ft/s** and centers apogee at `933 m` (`906 m` windy) | `MassComponent` inside `Nose Cone` (`35 – 85 mm`, `36 mm OD × 50 mm L`, strictly inside `37.3 mm` ogive ID at `x = 35 mm`) |
| **Thrust Transfer Cage & Outer Lip** | Flush **`6 mm` 6061-T6 Al Aft Thrust Lip Flange** (`165 OD / 90 ID`, `114 mm OD` removable cap on `Ø104 mm` BCD) + `2.0 mm` FG MMT (`98/94 mm`) + `12mm Ply + 3mm Al` Fwd Bulkhead + `15mm`/`18mm` Shear Rings + `4× M6` Tie-Rods + `16× M6` Radial Bolts | Eliminates PVC epoxy debonding risk completely; drops boost PVC bearing stress to `0.553 MPa` (`90×` to yield), supports both aft-flanged & flat-front motors, seals recovery bay, and backs `45°` Aft Rail Button | External `6 mm` `BodyTube` (`Aluminum`, `165 OD / 90 ID`) at `1650–1656 mm` + `2 mm` FG `InnerTube` + stacked `Bulkhead`/`CenteringRing` parts + 4 symmetric quadrant `MassComponent` tie-rods at `r = 64 mm` (`±45°/±135°`) |
| **Rail Guidance** | 2× Delrin rail buttons at **`45°` azimuth**, `1016.5 mm` & `1639.5 mm` (`623 mm` spacing) | `45°` clears all 4 fins (`±45°`) and all 8 radial shear bolts (`±22.5°`); forward button sits `56.5 mm` clear aft of sliding coupler; aft button uses `8 mm` M5 insert in `18 mm` Aft Ring (`3.25 mm` clear of tie-rod); `0.136°` pointing error | `RailButton` pair on `Lower Body Tube` (`angleOffset = 45°`, `3,584 mm` guided travel on `3.6 m` rail) |
| **Recovery & Redundant Avionics** | `2400 mm` Ripstop Nylon Main Chute (`Cd = 0.97`, apogee deploy via `850 mm` coupler) + `5 m` `14 mm` shock cord + dual independent altimeters & batteries (`300 g`) | Sized via `size_parachute` for safe `7.06 m/s` vertical descent (`6.79 m/s` post-payload) with `≥ 1.80 kN` rated harness (`2×` Knacke infinite-mass load); full dual-redundant recovery electronics | `Parachute` (`2400 mm`, packed `130 × 200 mm` at `975–1175 mm`) + `ShockCord` (`1200–1300 mm`) + 2 altimeters (`70/60 g`) & 2 LiPo batteries (`2× 85 g`) inside `760–960 mm` coupler |

---

## 9. Step-by-Step Rocket Build & Assembly Process

### Phase 1 — Material Procurement & Component Fabrication
1. **Main Airframe Tube (`PVC`, `165 mm OD / 157 mm ID`, `1400 mm` total = `600 mm` Upper + `800 mm` Lower):**
   - Source rigid uPVC pipe matching `165 mm OD × 4 mm` wall thickness; cut accurately into **`600.0 ± 0.5 mm` (Upper Payload/Avionics Tube, `250 – 850 mm`)** and **`800.0 ± 0.5 mm` (Lower Recovery/Booster Tube, `850 – 1650 mm`)** (`1400.0 mm` combined exact!), and square all ends on a miter fixture or lathe.
   - Wrap a printed `165 mm` marking guide around the aft end of the Lower PVC tube and mark:
     - **4× axial fin slots** at exact `90.0°` intervals (`0°, 90°, 180°, 270°`), spanning **`187 mm`** forward from `18 mm` above the aft edge (rocket stations `1445 – 1632 mm`). Drill **`Ø6.0 mm` circular end-relief holes** at both ends of every slot to prevent stress-concentration cracking in uPVC, then cut clean **`4.2 mm` wide** slots for the `4 mm` Aluminum fin tabs.
     - **2× radial shear-bolt hole rings** (8 holes each, spaced symmetrically at `22.5°, 67.5°, 112.5°, 157.5°, 202.5°, 247.5°, 292.5°, 337.5°` so they clear the 4 fins, 4 tie-rods, and `45°` rail buttons!) at stations **`1345 mm`** (Forward Thrust/Shear Ring centerline) and **`1640 mm`** (Aft Thrust/Shear Ring centerline, `10 mm` above aft end). Drill `6.2 mm` and countersink (`90°`) flush on the outer PVC wall for M6 flathead stainless bolts.
     - **Crucial for Outer Thrust Lip:** Face-sand or lathe-square the aft end of the Lower PVC tube (`1650 mm`) dead flat (`±0.2 mm` runout) so the `6 mm` Aluminum Aft Thrust Lip Flange bears evenly around all 360°.
   - Scuff internal PVC bonding zones with 80-grit sandpaper and degrease with isopropyl alcohol.
2. **Motor Thrust Cage Plates, Rings, Coupler & Aft Thrust Lip Flange:**
   - Prepare the **`94 mm ID / 98 mm OD × 313 mm` (`2.0 mm` wall)** fiberglass motor mount tube and the **`157 mm OD / 153.8 mm ID × 200 mm` (`1.6 mm` wall)** G10 fiberglass **Avionics Separation Coupler**.
   - CNC-route from birch plywood:
     - `1×` **Forward Thrust Bulkhead** (`157 mm OD × 12 mm` thick)
     - `1×` **Forward Thrust/Shear Ring** (`157 mm OD / 98 mm ID × 15 mm` thick)
     - `1×` **Middle Centering Ring** (`157 mm OD / 98 mm ID × 6 mm` thick)
     - `1×` **Aft Thrust/Shear Ring** (`157 mm OD / 98 mm ID × 18 mm` thick)
     - `1×` **Payload Aft Bulkhead** (`157 mm OD × 10 mm` thick) and `1×` **Avionics Aft Bulkhead** (`153.8 mm OD × 10 mm` thick, fits flush inside coupler aft end)
   - Waterjet/CNC-cut from **6061-T6 Aluminum**:
     - `1×` **Forward Thrust Plate** (`148 mm OD × 3 mm` thick)
     - `1×` **Aft Aluminum Thrust Lip Flange** (`165 mm OD / 94 mm` central bore × `6 mm` thick — its outer `4 mm` radial rim `157 → 165 mm` forms the 360° PVC thrust-bearing lip!) plus a matching **removable bolted `114 mm OD / 90 mm ID × 3 mm` Aluminum Motor Retention Cap** (`4× M5` SS SHCS on `Ø104 mm` BCD at `0°/90°/180°/270°`, clearing the `4× M6` tie-rod washers).
   - Match-drill **4× `6.5 mm` axial tie-rod through-holes** at exact **`r = 64 mm`** (`128 mm` bolt circle) at `45°, 135°, 225°, 315°` through ALL thrust-cage plates, rings, and the `6 mm` Aft Aluminum Thrust Lip Flange simultaneously so concentric alignment is guaranteed.
   - Fit internal threaded steel/aluminum barrel nuts or radial aluminum anchor blocks at the 8× radial M6 bolt positions on the **Forward Thrust/Shear Ring (`15 mm`)** and **Aft Thrust/Shear Ring (`18 mm`)**, plus an **`8 mm` deep M5 brass threaded insert** at `45°, 1639.5 mm` in the `18 mm` Aft Ring (`3.25 mm` radially clear of the `45°` tie-rod hole).
3. **Four Optimized Swept Trapezoidal Fins (`6061-T6 Aluminum`, `4 mm`) & Clamping L-Angles:**
   - Waterjet/CNC-mill 4 identical fins (`205 mm` root, `95 mm` tip, `220 mm` span, `110 mm` sweep) with **`29.5 mm` deep × `187 mm` long** TTW tabs starting **flush with the root leading edge** (`1445 – 1632 mm`, leaving `18 mm` clear aft for the `18 mm` Aft Thrust Ring!).
   - Machine/sand symmetric **airfoil bevels** on leading and trailing edges. Trim `8×` **`20 × 15 × 2.0 mm` 6061-T6 Aluminum L-angles (`175 mm` long)** (`2` per fin), lightly bend/contour the `15 mm` horizontal flange (`~12°`) to mate closely to the `R = 49 mm` MMT, and match-drill **`4× Ø5.2 mm` bolt holes** along each fin tab (`44 mm` pitch, **`r = 61 mm`** — `12 mm` above MMT surface). Drill `3–4` small (`Ø4 mm`) epoxy-rivet holes in each horizontal leg.
4. **Nose Cone & Stability Ballast:**
   - Fabricate/turn the **`250 mm` Tangent Ogive PVC nose cone** (`165 mm` base OD, `4 mm` wall, `50 mm` capped shoulder at `157 mm` OD).
   - Pot **`950 g`** of lead shot + structural epoxy (`~131 cm³`, filling inverted tip `x = 30 – 77 mm`, exact volumetric CG `60 mm`) anchored on a cross-pinned threaded rod in staged pours to prevent heat distortion.

### Phase 2 — Bolted Motor Thrust Cage & Fin Can Assembly
1. **Assemble Forward Thrust Stack & Tie-Rods:**
   - Bond and bolt the `3 mm` **Forward Aluminum Thrust Plate** onto the aft face of the `12 mm` **Forward Plywood Thrust Bulkhead**.
   - Slide the **Forward Thrust/Shear Ring (`15 mm`)** and **Middle Centering Ring (`6 mm`)** onto the `94 mm` fiberglass motor tube at `0 mm` and `102 mm` from the tube's forward end (rocket stations `1337 mm` and `1439 mm`), seated squarely against the Forward Thrust Plate (`1337 mm`).
   - Thread **4× M6 A2-70 Stainless Steel Tie-Rods (`334 mm` long)** through the Forward Thrust Bulkhead, Forward Thrust/Shear Ring, and Middle Centering Ring with nyloc nuts/washers on the forward face (apply blue Loctite).
2. **Insert Thrust Cage into Slotted PVC Tube & Install Forward Shear Bolts:**
   - Slide the assembled Thrust Cage forward-first into the aft end of the PVC tube until the motor tube sits flush at `1650 mm` and the radial holes in the **Forward Thrust/Shear Ring (`1345 mm`)** align with the 8 countersunk PVC holes.
   - Install and torque all **8× M6 countersunk stainless steel radial shear bolts** into the Forward Thrust/Shear Ring anchor blocks (with blue Loctite).
3. **Through-the-Wall Fin Alignment, Bolted L-Angle Clamping & Internal Bonding:**
   - Insert all 4 Aluminum fins through the `187 mm` PVC slots (`1445 – 1632 mm`) until the `29.5 mm` tabs seat solidly against the abraded `98 mm OD` fiberglass motor tube and butt flush against the Middle Centering Ring (`1445 mm`).
   - Lock the rocket in a **laser-cut 4-fin slip-on alignment jig** holding `90.0° ± 0.3°` spacing and **`< 0.5°` cant** (`< 0.61 rev/s` roll rate).
   - Bed the horizontal legs of the **`8×` `20×15×2 mm` Aluminum L-angles** onto the abraded fiberglass MMT with milled-glass-fiber thickened structural epoxy + 1-ply fiberglass strip, clamp `2` L-angles flanking each fin tab inside the fin can, and install & torque all **`16× M5` A2-70 SS through-tab bolts (`r = 61 mm`) + flat washers + nyloc nuts** (verify zero bolt protrusion into the `94 mm` motor bore!). Cure 24 hrs in the jig.
4. **Close Aft Thrust Ring, Seat `6 mm` Aluminum Outer Thrust Lip Flange, Fillets & `360°` Hoop Overwrap:**
   - Slide the **Aft Thrust/Shear Ring (`18 mm` Ply)** over the 4× M6 tie-rods flush against the aft end of the 4 fin tabs (`1632 – 1650 mm`, flush with the aft end of the Lower PVC tube).
   - Install and torque all **8× M6 countersunk stainless steel radial shear bolts** through the PVC wall (`1640 mm`) into the Aft Thrust/Shear Ring anchor blocks.
   - Seat the flush **`6 mm` 6061-T6 Aluminum Aft Thrust Lip Flange (`165 mm OD`, `1650 – 1656 mm`)** over the 4× M6 tie-rods so its **`4 mm` outer radial lip (`157 → 165 mm`) bears solidly and evenly against the entire 360° squared aft end-face of the PVC body tube** as well as the `18 mm` Aft Thrust/Shear Ring.
   - Torque nyloc nuts and thick stainless washers onto the aft ends of all **4× M6 axial tie-rods** against the `6 mm` Aft Aluminum Thrust Lip Flange, preloading the entire `334 mm` Thrust Cage into one rigid structural unit.
   - Bolt the removable **`114 mm OD / 90 mm ID × 3 mm` Aluminum Motor Retention Cap** onto the `6 mm` Aft Flange (`4× M5` SS SHCS on `Ø104 mm` BCD) after loading the motor (positive mechanical retention — zero friction fit).
   - Prep the external PVC fin-can surface (detergent wash → IPA wipe → 80-grit abrasion → IPA wipe → PVC primer); pull smooth **`6 mm` radius external fillets** using **MMA adhesive (Plexus MA300 / Devcon Plastic Welder)** or toughened epoxy.
   - Lay **2 plies of continuous `360°` `200 gsm` E-glass twill hoop overwrap** around the fin can (`1425 – 1650 mm`), wrapping **`40 – 50 mm` up both flanks of each fin root** to mechanically hoop-lock the fin roots to the PVC cylinder. Feather smooth once cured.

### Phase 3 — Avionics Separation Coupler, Bulkheads & Recovery Integration
1. **Avionics Separation Coupler (`760 – 960 mm`) & Bulkheads:**
   - Bond and radially pin (`6× M5` countersunk SS screws) the forward `90 mm` (`760 – 850 mm`) of the `200 mm` × `1.6 mm` G10 fiberglass **Avionics Separation Coupler** permanently inside the aft end of the `600 mm` Upper PVC Tube, with the **`157 mm OD × 10 mm` Payload Aft Bulkhead** seated at `750 – 760 mm` (incorporating sealed pass-through wiring/mounts for the Task 2 Payload Release Mechanism).
   - Install a forged stainless steel U-bolt / closed eyebolt (**`≥ 1,850 N`** working load) through the center of the **`153.8 mm OD × 10 mm` Avionics Aft Bulkhead** and mount it flush inside the aft end of the fiberglass coupler (`950 – 960 mm`, pinned radially with `6× M4` bolts or threaded-rod avionics sled tie-rods spanning `750 – 960 mm`).
2. **Redundant Avionics Bay (`760 – 950 mm`, `190 mm` internal length):**
   - Mount the **Primary Flight Computer & Altimeter (`70 g`)**, **Backup Redundant Altimeter (`60 g`)**, **2× independent LiPo batteries (`2× 85 g`)**, external physical arming switches, and Task 2 payload controller on a removable sled spanning the `190 mm` RF-transparent bay; drill 4 symmetric deburred static vent ports (`~3–4 mm`) around station `805 mm`.
3. **Mid-Airframe Separation Seam (`850 mm`) & Recovery Bay (`960 – 1322 mm`):**
   - Slip-fit the aft `110 mm` (`850 – 960 mm`, `0.67 D`) of the fiberglass coupler smoothly into the `800 mm` Lower PVC Tube (sand for smooth zero-bind slip); drill and tap **`4× M3` nylon shear pins** symmetrically at `875 mm` (`SF = 2.1×` vs. max-q gust).
   - Rig the `5.0 m` (`14 mm`) tubular nylon shock cord (`1200 – 1300 mm`) and **`2400 mm` ripstop nylon parachute** (wrapped in Nomex protector, packed `130 × 200 mm` at `975 – 1175 mm`) with `≥ 1,850 N` rated quick links and swivel between the Avionics Aft Bulkhead U-bolt (`960 mm`) and Lower Booster harness anchor, verifying clean clearance ahead of the Forward Thrust Bulkhead (`1322 mm`).

### Phase 4 — Payload Bay Fit, Rail Buttons & Pre-Flight Verification
1. **Payload Compartment Fit Check (`300 – 750 mm`):**
   - Verify exact `450 mm` clear bay length inside the `600 mm` Upper PVC Tube and smooth, binding-free travel of a `150 mm OD × 400 mm`, `1.000 kg` CAN-7-USAT mass dummy across the `3.5 mm` radial clearance.
2. **Rail Button Installation (`45°` Azimuth, `1016.5 mm` & `1639.5 mm`):**
   - Mount the **Aft Delrin Rail Button** at `1639.5 mm, 45°` (midway between the `0°` and `90°` fins, `±22.5°` clear of radial M6 shear bolts) threading into the `8 mm` deep M5 brass insert in the **`18 mm` Aft Thrust/Shear Ring** (`3.25 mm` clear of the `45°` tie-rod).
   - Epoxy an internal hardwood/aluminum backing block inside the Lower PVC wall at `1016.5 mm, 45°` (`166.5 mm` aft of the `850 mm` separation seam — `56.5 mm` clear aft of the sliding coupler!) and mount the **Forward Delrin Rail Button** inline (`623 mm` spacing). Slide-test on a real `3.6 m` rail.
3. **Finishing, As-Built Balance & Ground Tests:**
   - Prime and paint smooth (mask `250 mm` nose-shoulder and `850 mm` coupler slip joints).
   - **Weigh & CG Check:** Verify as-built dry mass (`~11.62 kg`) and pad CG (`1071 mm` with `3.000 kg` motor dummy & `1.000 kg` payload dummy); trim nose ballast if measured CG deviates by `> ±10 mm`.
   - **Static Proof Load & Ground Tests:** Perform a static axial proof-load push test (`≥ 1,800 N`, `1.5×` peak thrust) on the Motor Thrust Cage using a dummy `94 × 313 mm` cylinder, plus full ground pop-tests of the `850 mm` shear-pin separation seam and Task 2 payload-release mechanism before flight.

---

## 10. OpenRocket Reproduction & File Guide

To open and inspect the exact model in the **OpenRocket Desktop GUI**:
1. Copy `motors/2412K1085-94x313.rse` into OpenRocket's user thrust curve directory:
   - **macOS:** `~/Library/Application Support/OpenRocket/ThrustCurves/`
   - **Or inside OpenRocket:** *Preferences → General → User-defined thrust curves* → select the `motors/` folder and restart OpenRocket.
2. Open `IN-SPACe_2027_UVCE_Marvel.ork`.
3. Select the active flight configuration **`CTI K1085-P Curve (94x313 mm, 3 kg)`** and run simulation **`CTI K1085-P Curve (94x313mm, 3kg) - 3.6m rail, 3 m/s wind`**.

---

## 11. Upcoming Section (Task 2 — Next Phase)

- **Section 11 — Task 2 Payload Release Mechanism & ShapeForge CAD:** Mechanical retention and release concept for the `1.0 kg` CAN-7-USAT inside the `3.5 mm` radial / `50 mm` axial clearance envelope, altitude detection & actuation electronics, component selection, structural/ejection force calculations, and modular 3D CAD assembly.


---

## 11. Rev 2.2 Locked Baseline — 100% Pyroless 3-Phase Deployment Architecture & Master CAD Plan

> **Status:** Locked in [IN-SPACe_2027_UVCE_Marvel.ork](file:///Users/jagathsrujan/Documents/internal%20model%20rocketry%20comepetetion%202027%20uvce/IN-SPACe_2027_UVCE_Marvel.ork) (**Rev 2.2**) on 2026-12-19. Zero pyrotechnics (`0.00 g` Black Powder), one-piece tethered rocket recovery, forward axial deployment (`250 mm`), `~1,000 m` apogee target.

### 11.1 Rev 2.2 Airframe & Flight Performance Verification (`3.6 m` Rail, `2°` Tilt)

| Parameter | Rev 2.1 (PVC Nose) | **Rev 2.2 (Locked Pyroless 1,000 m)** | Status |
|---|---:|---:|---|
| Nose Cone (`250 mm`, `165 mm` OD) | `4 mm` PVC closed (`721.6 g` + `950 g` ballast) | **`2.0 mm` Fiberglass open-shoulder (`423.5 g` + `380 g` ballast + `110 g` P1 mech + `45.2 g` 800 mm drag chute = `959 g`)** | PASS |
| 4-Fin Set (`4.0 mm` 6061-T6 Al, Airfoil) | `205 / 95 / 220 / 110 mm` (`187 mm` tab) | **`190 / 85 / 260 / 105 mm` (`172 mm` tab, `0 mm` overhang, Middle Ring @ `1454–1460 mm`)** | PASS |
| Launch / Burnout / Post-CanSat Mass | `14.62 / 13.42 / 12.42 kg` | **`14.07 / 12.88 / 11.88 kg`** | PASS |
| CG (Pad → Burnout) / CP | `1071 → 1034 mm` / `1345 mm` | **`1128 → 1094 mm` / `1382 mm`** | PASS |
| Static Stability (Pad → Burnout) | `1.657 → 1.886 cal` | **`1.540 → 1.746 cal`** (`1.012 cal` min @ rail exit in `6 m/s` gust) | PASS |
| Apogee (`0 / 3 / 6 m/s` wind) | `947.3 / 933.4 / 906.3 m` | **`993.8 / 978.5 / 949.1 m`** | PASS |
| Max Velocity / Mach / Flutter Margin | `143.6 m/s` / `0.42` / `2.49×` | **`148.5 m/s` / `0.437` / `1.95×` (`289.5 m/s` flutter)** | PASS |
| Max Airframe Wall Stress (`structural_loads`) | `550 kPa` | **`552.7 kPa` (`0.55 MPa` vs `52 MPa` uPVC → `SF = 94×`)** | PASS |
| Main Parachute Deployment (`+1.5 s`) | `15.6 m/s` | **`15.74 m/s` (`848 N` opening load, `6.56 m/s` landing)** | PASS |

### 11.2 Locked 3-Phase Pyroless Deployment Subsystems

1. **Phase 1 — Nose Cone Ejection (`Sta 250 mm`, `t = apogee + 0.00 s`, `110 g`):**
   - `3×` ASTM A228 Music-Wire helical springs (`d = 1.5 mm`, `OD = 18 mm`, `Na = 14`, `L_free = 85 mm → L_comp = 35 mm`, `50 mm` stroke, `119.7 N`, `2.99 J`, `SF_shear = 1.67×`) mounted **inside the nose base** pressing against the `4.0 mm` PVC rim (leaving a 100% unobstructed `157.0 mm` exit bore).
   - Dual `Ø4 mm` SS304 shear pins retracted via central `DS3218MG` (`20 kg·cm`) servo bellcrank (`3.7 kg·cm` req → `SF = 5.4×`).
   - `800 mm` ripstop Nose Drag Chute + `2.0 m` `6 mm` Kevlar tether (`3,000 N` rating vs `225 N` snatch → `SF = 13.3×`), `18°` rim-spring bias (`470 mm` off-axis by `+0.50 s` even in `0 m/s` calm air), and mandatory **`4× Ø3.0 mm` static barometric vents at `Sta 305 mm`** (eliminating `219 N` altitude ΔP).
2. **Phase 2 — CAN-7-USAT Payload Release (`Sta 716–750 mm`, `t = apogee + 0.50 s`, `155 g`):**
   - Zero-intrusion `3×` ASTM A228 Music-Wire helical springs (`d = 1.6 mm`, `OD = 24 mm`, `Na = 14`, `L_free = 95 mm → L_comp = 28 mm`, `67 mm` stroke, `53 g` total, `83.0 N` / `8.5 G` peak, `2.78 J`, `SF_shear = 2.19×`), `Ø146 × 6 mm` Delrin/Al pusher plate (`28 + 6 = 34 mm` inside exact `35 mm` aft zone).
   - `3×` solid 6061-T6 aluminum boost hard-stops carrying 100% of the `11.5 G` (`113 N`) boost load (`0 N` on latch during boost).
   - Central 3-lug rotating bayonet cam-ring driven by `1× DS3218MG` (`2.3 kg·cm` req → `SF = 8.7×`) + `3× 1.0 mm` PTFE bay glide strips (`μ = 0.08`), launching `1.0 kg` CanSat at **`2.30 m/s`** (`223 ms` exit, **`1.79 m` clear ahead** before Main Parachute triggers).
3. **Phase 3 — Main Parachute Separation (`Sta 850 mm` / `960–1065 mm`, `t = apogee + 1.50 s`, `185 g`):**
   - `12 g` COTS CO₂ cartridge (`Ø18.6 × 83 mm`) in CNC 6061-T6 sleeve on aft face of `960 mm` Avionics Bulkhead, sealed with Viton neck & shaft O-rings.
   - Pre-cocked `270 N` spring-driven hardened hollow-bevel striker (`9.5 m/s`, `> 400 N` dynamic puncture impact, RBF safety lock-pin) released by `1× MG996R` sear servo (`4.1 kg·cm` req → `SF = 2.7×`).
   - `60 g` perforated Al + SS-wool thermal diffuser absorbs `2.40 kJ` dry-ice sublimation load (warming gas from `−78 °C` to `−18 °C`, PVC wall stays `> +18 °C`), pressurizing the `4.2 L` Recovery Bay to **`124–138 kPa` (`2,403–2,664 N`)** to cleanly shear `4× M3` Nylon 6/6 pins (`SF = 1.62–1.80×`, PVC Hoop `SF = 19.3×`, `v_sep = 10.0 m/s`).

*(All mechanism performance values above are analytical/numerical engineering estimates and must be validated with physical ground ejection tests before flight.)*

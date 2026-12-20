# UVCE Marvel — IN-SPACe Model Rocketry 2027 (`Rev 2.2`)

**100% Pyroless `1,000 m` Payload-First Model Rocket for CAN-7-USAT Deployment**  
Full 28-Part Parametric FreeCAD CAD Assembly (`0` Clashes across `378` Pairs), OpenRocket 6-DOF Flight Model, and Automated ANSYS Student FEM / CFD Verification Pipeline.

---

## Vehicle Overview & Visual Gallery

| Stowed Boost (`0–1656 mm`) | Full Longitudinal Cutaway | Phase 1 + 2 Deployed | Phase 3 Separated |
|:---:|:---:|:---:|:---:|
| ![Stowed Boost](cad/freecad/renders/UVCE_Marvel_01_Stowed_Isometric_HD.png) | ![Full Cutaway](cad/freecad/renders/UVCE_Marvel_02_Full_Cutaway_HD.png) | ![Phase 1+2 Deployed](cad/freecad/renders/UVCE_Marvel_03_Phase1_2_Deployed_HD.png) | ![Phase 3 Separated](cad/freecad/renders/UVCE_Marvel_04_Phase3_Separated_HD.png) |

---

## Key Vehicle Specifications (`Rev 2.2`)

| Parameter | Value | Notes |
|---|---|---|
| **Total Vehicle Length** | **`1,656.0 mm`** (`L/D = 10.04`) | `250 mm` FG Tangent Ogive Nose + `1,400 mm` uPVC Body (`600 + 800 mm`) + `6 mm` Al Aft Thrust Lip |
| **Airframe Diameter** | **`165.0 mm OD / 157.0 mm ID`** | `4.0 mm` uPVC wall, split at `Z = 850.0 mm` with `200 mm` G10 Fiberglass Separation Coupler |
| **Payload** | **`CAN-7-USAT` (`1.000 kg`)** | `Ø150.0 × 400.0 mm` inside `450 mm` clear bore (`3× 1.0 mm` PTFE glide strips → `+2.50 mm` radial gap) |
| **Propulsion** | **`2412K1085-94×313` (Hybrid COTS Ref)** | `94 × 313 mm`, `3.000 kg` loaded, `2,379 Ns`, `1,054 N` avg / `1,174 N` peak thrust, `2.26 s` burn |
| **Fins** | **`4×` Swept Trapezoidal Airfoil** | `4.0 mm` 6061-T6 Al (`190 / 85 / 260 / 105 mm`), flush vertical TE, `172 mm` bolted TTW tabs (`8×` Al L-angles) |
| **Target Apogee** | **`~979 – 994 m`** (`1,000 m ± 100 m`) | Peak speed `~143 m/s` (`Mach 0.42`), `Max-Q ≈ 12.9 kPa`, Rail Exit `> 21 m/s` |
| **100% Pyroless Sequence** | **3 Independent Mechanical Phases** | **P1 (+0.0 s):** Nose Rim-Spring Pop (`18°` pitch kick) → **P2 (+0.5 s):** Helical+Bayonet CanSat Ejection → **P3 (+1.5 s):** `12 g` CO₂ Spring-Striker + Thermal Diffuser (`2400 mm` Main Chute) |
| **CAD Verification** | **`28` Parts / `80` Solids / `0` Clashes** | Full `378`-pair OCCT `common().Volume` interference matrix (`> 0.50 mm³` threshold) = **`0` clashes** |
| **As-Built CAD Mass / CG** | **`15.602 kg` / `CG = 1065.1 mm`** | vs. OpenRocket Rev 2.2 (`14.07 kg`, `CG = 1128 mm`) → `+0.38 cal` additional static stability margin |

---

## 28-Part Parametric CAD Inventory (`Phase I — FreeCAD`)

All 28 parts are modeled in a unified master coordinate system (**`Z = 0.00 mm` at Nose Tip, `+Z` running aft to `1656.00 mm`**) with reproducible Python scripts (`cad/freecad/scripts/P01..P28.py`), native `.FCStd` files (`cad/freecad/parts/`), and AP214 `.step` exports (`cad/freecad/step/`).

| Stage | Parts | Subsystem |
|---|---|---|
| **Stage A** | `P01 – P04` | Lower & Upper uPVC Body Tubes (`800 + 600 mm`), G10 Avionics Separation Coupler (`200 mm`), Tangent Ogive FG Nose Cone |
| **Stage B** | `P05 – P13` | `94 mm` FG MMT, `6 mm` 6061-T6 Aft Thrust Lip Flange, Retention Cap, `3×` Birch Thrust/Centering Rings, Fwd Thrust Bulkhead & `4× M6` Tie-Rods, `4×` Airfoil Al Fins, `8×` L-Angles & `2×` 1010 Rail Buttons |
| **Stage C** | `P14 – P16` | Payload Aft Bulkhead `750`, Avionics Aft Bulkhead `960` (with Viton shaft O-ring & DIN 580 `M8` Eye-Bolt), Dual-Redundant G10 Avionics Sled (Primary FC, Backup Altimeter, `2× 2S` LiPo, 5A UBEC, Arming Switch) |
| **Stage D** | `P17 – P20` | `CAN-7-USAT` Envelope, `3×` PTFE Glide Strips, Phase 2 Pusher Plate + `3×` Helical Springs + `3×` Al Boost Hard-Stops, 3-Lug Bayonet Cam-Ring & `DS3218MG` Servo |
| **Stage E** | `P21 – P23` | Conformal `380 g` Nose Tip Ballast + `800 mm` Drag Chute, Phase 1 Rim-Spring Pack + Delrin L-Feet, `DS3218MG` Servo Bellcrank & Dual `Ø4 mm` SS304 Latch Pins |
| **Stage F** | `P24 – P28` | Phase 3 `12 g` CO₂ Sleeve + Viton Neck O-Ring, `270 N` Die-Spring Hollow-Bevel Striker + `MG996R` Sear + `135°` RBF Pin, `68.6 g` Al+SS Thermal Diffuser Can, `2400 mm` Main Chute + `5 m` Shock Cord + `4× M3` Shear Pins, Master 28-Part Assembly & Verifier (`UVCE_Marvel_Master_Rev2.2.step`) |

---

## Repository Structure

```text
.
├── README.md                                 # Project overview & gallery
├── ANSYS_WINDOWS_EXECUTION_PROMPT.md         # Complete ANSYS Student FEM & CFD execution playbook for Windows + ANSYS MCP
├── CAD_Master_Playbook_FreeCAD_and_Onshape.md# Master 28-part CAD dimensions, azimuth map & ShapeForge migration guide
├── Rocket_Build_and_Design_Document.md       # Full engineering report, propulsion selection, trade studies & build guide
├── IN-SPACe_2027_UVCE_Marvel.ork             # OpenRocket Rev 2.2 flight simulation baseline
├── IN-SPACe_2027_UVCE_Marvel-view.html       # Interactive 3D OpenRocket web viewer
├── Rocketry_Internal.pdf                     # Competition problem statement
├── motors/                                   # Hybrid 2412K1085-94x313.rse & INSPACE-K880.rse thrust curves
├── plots/                                    # OpenRocket flight profile & 2D cutaway SVGs
├── cad/
│   ├── freecad/
│   │   ├── assemblies/                       # UVCE_Marvel_Master.FCStd + UVCE_Marvel_Master_Rev2.2.step (4.49 MB)
│   │   ├── parts/                            # P01..P27 native FreeCAD .FCStd solids
│   │   ├── step/                             # P01..P27 individual AP214 .step solids (ready for ANSYS import!)
│   │   ├── scripts/                          # Reproducible parametric Python scripts P01..P28
│   │   └── renders/                          # High-res 1400x2200 color-coded nose-up CDR renders
│   └── references/                           # Verified COTS hardware reference photos
└── ansys/                                    # Populated by Windows ANSYS Student MCP pipeline (results/, images/, scripts/)
```

---

## Automated ANSYS Student FEM & CFD Pipeline (Windows PC)

To run structural FEA and aerodynamic CFD on this CAD assembly using **ANSYS Student Edition** connected to **Antigravity + ANSYS MCP** on Windows, see [`ANSYS_WINDOWS_EXECUTION_PROMPT.md`](ANSYS_WINDOWS_EXECUTION_PROMPT.md). Results are committed back under `ansys/results/` for direct inclusion in the UVCE Marvel IN-SPACe 2027 presentation.

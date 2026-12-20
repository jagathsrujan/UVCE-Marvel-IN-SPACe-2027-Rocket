# UVCE Marvel — IN-SPACe Rocketry 2027
## Master CAD Modeling Playbook, Agent Rules, Exact Dimensions & 28-Part Prompts
### Phase I: FreeCAD (Primary Verification & FEM) → Phase II: Onshape (ShapeForge Parametric Migration)

**Baseline Locked To:** `IN-SPACe_2027_UVCE_Marvel.ork` (**Rev 2.2 — 100% Pyroless `1,000 m` Payload-First Architecture**)  
**Vehicle Envelope:** `165.0 mm OD / 157.0 mm ID` PVC Main Body (`600 + 800 = 1400.0 mm`) + `250.0 mm` Fiberglass Tangent Ogive Nose + `6.0 mm` 6061-T6 Al Aft Thrust Lip = **`1656.0 mm` Total Length**  
**Mission Sequence:** `~979–994 m` Apogee → **Phase 1** Nose Rim-Spring Pop (`+0.00 s`) → **Phase 2** CAN-7-USAT Helical+Bayonet Release (`+0.50 s`) → **Phase 3** `12 g` CO₂ Spring-Striker Main Parachute Separation (`+1.50 s`)  
**Workspace Root:** `/Users/jagathsrujan/Documents/internal model rocketry comepetetion 2027 uvce/`  
**CAD Output Folder:** `/Users/jagathsrujan/Documents/internal model rocketry comepetetion 2027 uvce/cad/`

---

## 1. Execution Strategy, Antigravity Model & Effort-Level Recommendations

### 1.1 Two-Phase CAD Workflow
1. **Phase I — FreeCAD Part-by-Part Modeling & Assembly Verification (NOW):**
   - Model every part (`Part 01 → Part 28`) one by one in FreeCAD using the `freecad` MCP server (`create_document`, `execute_code`, `execute_code_headless`, `get_view`, `run_fem_analysis`).
   - Save every single part both as a native parametric `.FCStd` AND an interchange `.step` file under `cad/freecad/parts/`, assemble each stage into `cad/freecad/assemblies/UVCE_Marvel_Master.FCStd`, run automated OpenCASCADE interference/volume/mass checks, capture multi-angle screenshots, and **STOP at every part/stage gate for user visual review before advancing**.
2. **Phase II — Onshape Migration via ShapeForge (AFTER FreeCAD Stage F Sign-Off):**
   - Port each verified FreeCAD part into modular, history-preserving Onshape Feature Studios (`FeatureScript 3149`) via `/Users/jagathsrujan/Documents/shapeforge/src/cli.mjs` (`assembly init`, `add-part`, `add-mate`, `Assembly Verifier (Self-Check)`), reusing the exact Mate Connectors (`MC_*`) defined in each part prompt below.

### 1.2 Recommended Antigravity Model & Effort Level Per CAD Stage
Choose models strategically to maximize **geometric accuracy and spatial debugging** on tight mechanisms while **conserving flagship quota** on routine structural parts:

| CAD Stage / Role | Parts Covered | Recommended Antigravity Model | Thinking / Effort Level | Why This Model & Effort Level |
|---|---|---|---|---|
| **Stage A: Primary Airframe & Datums** | Parts `01 – 04` | **Gemini 4 Carbon** | **Medium** | Concentric cylinders, boolean slots, drill patterns, and analytical ogive revolution (`ρ = 420.0379 mm`). Fast, crisp Python/OCCT code with low quota usage. |
| **Stage B: Thrust Cage, Airfoil Fins & Rail Buttons** | Parts `05 – 13` | **Gemini 4 Carbon** | **High** | Airfoil lofting (`190/85/260/105 mm`), multi-BCD fastener deconfliction (`Ø104 / Ø128 mm`), L-angle geometry, and CalculiX FEM setup on fin + aft lip. |
| **Stage C: Avionics Bulkheads & Dual Sled** | Parts `14 – 16` | **Gemini 4 Carbon** | **Medium** | Precision stepped bulkheads, dual-redundant electronics layout, and harness routing inside the `153.3 × 190 mm` bay. |
| **Stage D: Phase 2 CAN-7-USAT Bayonet Mechanism** | Parts `17 – 20` | **Gemini 4 Neon** | **High** | Tightest clearances in the rocket (`3.5 mm` radial gap, `34.0 mm` stack inside `35.0 mm` zone, 3-lug bayonet cam unlock kinematics, `113 N` boost hard-stops). |
| **Stage E: Phase 1 Nose Rim-Spring & Pin-Latch** | Parts `21 – 23` | **Gemini 4 Neon** | **High** | Curved ogive internal packaging (`r_in = 79.03 mm @ Z=215`), L-foot reach onto `4.0 mm` PVC rim, and dual-pin bellcrank retraction kinematics. |
| **Stage F: Phase 3 `12 g` CO₂ Striker, Diffuser & Master Assembly** | Parts `24 – 28` | **Gemini 4 Neon** | **High** *(Parts 24–27)* / **XHigh** *(Part 28 clash & kinematics only)* | Hollow-bevel needle + dual Viton O-ring sealing, RBF lock-pin access, thermal diffuser baffle, and full 28-part boolean clash + 3-state kinematic audit. |
| **Phase II: Onshape FeatureScript Authoring (Engineer)** | All 28 Studios | **Gemini 4 Carbon (High)** *(A–C)* / **Gemini 4 Neon (High)** *(D–F)* | **High** | Clean FeatureScript 3149 generation + local `shapeforge/src/cli.mjs` deterministic checks. |
| **Phase II: Onshape Browser Execution (Operator)** | `browser` subagent | **Gemini 4 Hydrogen (`Model: "flash"`)** | Default *(Fast)* | Permanent global user preference — fast batched UI injection & screenshot capture with zero Neon/Carbon quota burn. |

> **Quota Management Tip:** Never run Stages A–C on Neon XHigh — **Gemini 4 Carbon (Medium/High)** handles cylindrical/extruded FreeCAD Python with equal dimensional accuracy at a fraction of the quota cost. Reserve **Gemini 4 Neon (High)** strictly for the three precision mechanisms (Stages D, E, F) and **XHigh** only if resolving a stubborn OCCT boolean/interference defect in Part 28.

---

## 2. Global CAD Rules & Mandatory Agent Operating Protocol

Every agent executing ANY part prompt in this document **MUST obey all 12 rules below without exception**:

### Rule 1 — Unified Master Coordinate System (Identical in FreeCAD & Onshape)
- **Origin `(0, 0, 0)`:** External tip of the Nose Cone (**Rocket Station `Z = 0.00 mm`**).
- **`+Z` Axis:** Runs **AFT** from Nose Tip (`Z = 0.00 mm`) to Aft Aluminum Lip rear face (`Z = 1656.00 mm`), so **`Z` coordinate = OpenRocket Axial Station (`mm`) verbatim!**
- **`+X` Axis (`0°` Azimuth):** Fin #1 / Nose Kevlar Tether Anchor / Primary Altimeter side.
- **`+Y` Axis (`90°` Azimuth):** Fin #2 / Phase 1 Nose Latch Pin #1.
- **`−X` Axis (`180°` Azimuth):** Fin #3 / Backup Altimeter side.
- **`−Y` Axis (`270°` Azimuth):** Fin #4 / Phase 1 Nose Latch Pin #2.
- **`45°` Azimuth (`+X, +Y`):** Launch Rail Buttons (`Z = 1016.5` & `1639.5 mm`) & NE M6 Thrust Tie-Rod.
- **Units:** Strictly **millimeters (`mm`)**, **degrees (`deg`)**, and **grams (`g`) / kilograms (`kg`)**.

### Rule 2 — One Part Per File + Master Assembly Insertion
- Create each part in its own clean FreeCAD document (`P<NN>_<part_name>.FCStd`) saved to:
  `cad/freecad/parts/P<NN>_<part_name>.FCStd`
- Immediately export a STEP solid (`AP214`) to:
  `cad/freecad/step/P<NN>_<part_name>.step`
- **Every part is modeled directly in its true Rocket Station `Z` coordinates** so that importing `P01..P28` into `cad/freecad/assemblies/UVCE_Marvel_Master.FCStd` drops every component into its exact nominal assembled position with zero manual nudging!

### Rule 3 — Safe FreeCAD MCP Execution (`execute_code` vs `execute_code_headless`)
- Use `freecad:execute_code` (with `rollback=True` when modifying an open document) for standard primitives, extrusions, revolutions, holes, pockets, and visual updates.
- **MANDATORY:** Use `freecad:execute_code_headless` (isolated `freecadcmd` process) for **ANY OCCT operation prone to native crashes**: helical spring sweeps (`Part.makeHelix` + `makePipeShell`), multi-section airfoil lofts, complex fillets on curved intersections, and full-assembly `common()` interference sweeps across >10 parts! Save the `.FCStd` from headless, then call `freecad:reload_document` in the GUI.
- Always set `include_screenshot=False` on intermediate setup scripts; capture explicit crisp screenshots using `freecad:get_view` only at part verification and stage gates.

### Rule 4 — Mandatory Geometry, Mass & Clearance Self-Verification Script
At the end of EVERY part script, the agent MUST print a structured verification block to `stdout` and **FAIL the part if any check fails**:
```python
assert shape.isValid(), "OCCT Shape INVALID!"
assert len(shape.Solids) >= 1, "Not a closed solid!"
bb = shape.BoundBox
vol_cm3 = shape.Volume / 1000.0
mass_g = vol_cm3 * DENSITY_G_CM3
print(f"CADCHECK|{PART_ID}|valid={shape.isValid()}|solids={len(shape.Solids)}"
      f"|X=[{bb.XMin:.2f},{bb.XMax:.2f}]|Y=[{bb.YMin:.2f},{bb.YMax:.2f}]|Z=[{bb.ZMin:.2f},{bb.ZMax:.2f}]"
      f"|vol_cm3={vol_cm3:.2f}|mass_g={mass_g:.1f}")
```
- **Bounding Box Tolerance:** Must match the specified `Z_min`, `Z_max`, `OD`, and `ID` within **`±0.05 mm`** (for curved/chamfered solids, within `±0.15 mm`).
- **Mass Tolerance:** Must match target calculated mass within **`±5%`** (explain any intentional detail delta such as fillets or bolt reliefs).

### Rule 5 — Mandatory One-by-One Visual Verification & Stage-Gate Stop
- **Per-Part Protocol:** After modeling a part, capture **`2` views** via `freecad:get_view` (`"Isometric"` + the most informative orthographic view `"Front"` / `"Top"` / `"Right"`), inspect both images yourself, report the `CADCHECK` metrics + any defect fixes, and present the result to the user.
- **Stage-Gate Rule (HARD STOP):** At the end of EVERY stage (`Stage A`, `Stage B`, `Stage C`, `Stage D`, `Stage E`, `Stage F`), assemble all stage parts into `UVCE_Marvel_Master.FCStd`, run a pairwise `shapeA.common(shapeB).Volume` clash check (`> 0.5 mm³` = FAIL unless intentional press-fit/fastener thread engagement!), show an **Isometric + Section Cutaway screenshot** to the user, and **STOP AND WAIT FOR USER APPROVAL before starting the next stage!**

### Rule 6 — Parametric Construction & Clean Feature Names
- Store key dimensions at the top of each Python script in a single `PARAMS = {...}` dictionary (saved to `cad/freecad/scripts/P<NN>_<part_name>.py` so every part is 100% reproducible and directly translatable into Onshape `FeatureScript 3149` parameters in Phase II!).
- Name every FreeCAD object clearly (`P01_LowerBodyTube_PVC`, etc.) and assign consistent visual material colors (see Section 3.4) so cutaway renders are instantly readable.

### Rule 7 — Chamfers, Fillets & Manufacturing Realism
- Add `0.5 mm × 45°` lead-in chamfers on all slip-fit rims (`avionics_coupler_g10`, `nose_cone_fiberglass` shoulder, `motor_mount_tube_fg`).
- Add `Ø6.0 mm` circular crack-arrest end-relief holes at BOTH ends of all four PVC fin slots (mandatory to prevent uPVC crack propagation!).
- Add `Ø0.3 mm` clearance on slip-fit bores (`M3 → Ø3.3 mm`, `M4 → Ø4.3 mm`, `M5 → Ø5.3 mm`, `M6 → Ø6.4 mm`, `Ø4.0 mm` latch pin → `Ø4.2 mm` hole).

### Rule 8 — Zero-Protrusion Interior Bore Rules
- **Payload Bore (`Z = 250–715 mm`):** NOTHING except the `3× 1.0 mm` PTFE glide strips (`0°/120°/240°`, `Z = 302–715 mm`) may ever protrude inside `ID = 157.0 mm` (`R = 78.5 mm`)! Minimum clear bore past PTFE = **`155.0 mm`** (`2.5 mm` radial clearance around `150.0 mm` CAN-7-USAT).
- **Motor Bore (`Z = 1337–1650 mm`):** NOTHING may ever protrude inside `ID = 94.0 mm` (`R = 47.0 mm`) of the Fiberglass Motor Mount Tube! All L-angle joints are bonded + fiberglass-wrapped externally onto the `98.0 mm OD` MMT.

### Rule 9 — Mandatory Avionics & Pressure-Boundary Seals
- Drill `4× Ø3.0 mm` static barometric vents through `Upper Body Tube` at **`Z = 305.0 mm`** (`45°/135°/225°/315°`).
- Model **both** Viton O-ring glands in `Avionics Aft Bulkhead 960` / `CO2 Housing` (cartridge neck face O-ring + striker shaft O-ring) so `64 bar` CO₂ can never blow back into the Avionics Bay.

### Rule 10 — Spring Modeling Rule (Avoid OCCT Crashes)
- For helical compression springs (`Parts 19, 22, 25`), build them in **`execute_code_headless`** using `Part.makeHelix` + circular wire profile sweep, OR provide BOTH a lightweight **enveloped solid (`_Env`)** for fast assembly display AND a true **helical sweep (`_Helix`)** exported as `.step` so assembly viewports stay responsive.

### Rule 11 — Hardware & Reference Envelopes
- Model `CAN-7-USAT` (`Part 17`), `94×313 mm` Motor Dummy (optional inside Stage B), `800 mm` Nose Chute Pack (`Part 21`), `2400 mm` Main Chute + Shock Cord (`Part 27`), and `DS3218MG / MG996R` servos as crisp color-coded semi-transparent (`50–70%` transparency) reference envelopes so clearances are visually unmistakable in every cutaway!

### Rule 12 — Phase II Onshape ShapeForge Readiness Tags
- Every part script MUST include a comment block listing its exact **Mate Connector Coordinates (`MC_*`)** in rocket coordinates `(x, y, z)` and normal `+Z` direction. When migrating to Onshape via `/Users/jagathsrujan/Documents/shapeforge/src/cli.mjs`, every single `opMateConnector` maps 1:1 from these coordinates.

### Rule 13 — Mandatory Internet Datasheet & Visual Reference Lookup Before Modeling
- Before writing FreeCAD Python or Onshape FeatureScript for **any COTS component or precision mechanism** (`Servos`, `1010 Rail Buttons`, `12 g CO₂ Cartridge`, `DIN 580 Eye-Bolt`, `DIN 7991 Countersunk Screws`, `SF-1F PTFE-Bronze Bushings`, `Altimeters / LiPo / UBEC`, `Helical Compression Springs`, `Fin L-Angles`), the CAD agent **MUST**:
  1. Read **Section 12** of this document for the verified original datasheet dimensions and `"How It Should Look in CAD"` visual checklist.
  2. Inspect the corresponding local reference image(s) in `cad/references/` using `read_file` (when available) so the modeled silhouette, proportions, and fastener reliefs match real hardware.
  3. Run `search_web` using the **exact Recommended Search Query** listed in Section 12 whenever modeling a fine COTS feature (e.g., servo tab/horn geometry, CO₂ neck taper, 1010 rail button countersink, or DIN standard fastener head) to double-check geometry before executing code.

---

## 3. Master Reference Tables (Single Source of Truth — Verified to `0.01 mm`)

### 3.1 Axial Station Stackup (`Z = 0.00 → 1656.00 mm`)

| Station `Z` (mm) | Span (mm) | Component(s) | Radial Envelope `R` / `Ø` (mm) | Clearances / Interface Notes |
|---|---:|---|---|---|
| `0.0 – 250.0` | `250.0` | `Nose Cone` (2 mm FG Tangent Ogive, `ρ = 420.0379 mm`) | `OD 0 → 165.0` | Open base; wall normal `2.0 mm` |
| `30.0 – 77.0` | `47.0` | `Nose Tip Ballast` (`380 g` lead shot + epoxy) | Conformal `r_in 17.9 → 43.0` | CG `~60 mm`; clears ogive wall |
| `105.0 – 185.0` | `80.0` | `800 mm Nose Drag Chute` Pack | `Ø76.0` (`r = 38.0 < r_in 54.6`) | `0°` Kevlar tether to `Z = 256 mm` |
| `215.0 – 250.0` | `35.0` | `Phase 1 Servo Carrier + 3× Rim Springs` (compressed) | Springs @ `r = 62` (`r_max 72 < 79.0`) | L-feet bear on `4 mm` PVC rim @ `Z = 250` |
| `250.0 – 300.0` | `50.0` | `Nose Cone Open Shoulder` (inside Upper PVC) | `OD 156.4 / ID 152.4` | `0.30 mm` radial slip fit in `157.0` PVC |
| `275.0` | — | `2× Ø4.0 mm SS304 Nose Latch Pins` (`90°/270°`) | Through PVC + Shoulder (`Ø4.2` hole) | `25 mm` edge distance both sides |
| `305.0` | — | `4× Ø3.0 mm Static Barometric Vents` (`45°/135°/225°/315°`) | Through Upper PVC wall | Eliminates `219 N` altitude ΔP |
| `302.0 – 715.0` | `413.0` | `3× PTFE Glide Strips` (`0°/120°/240°`) | `R = 77.5 – 78.5` (`1.0×12 mm`) | Leaves `Ø155.0` clear bore (`+2.5 mm/side`) |
| `315.0 – 715.0` | `400.0` | **`CAN-7-USAT` Payload (`1.000 kg`)** | **`OD 150.0`** (`R = 75.0`) | `15 mm` fwd gap; `35 mm` aft zone |
| `716.0 – 722.0` | `6.0` | `Phase 2 Pusher Plate` (Delrin/6061-T6) | `OD 146.0` (`R = 73.0`) | `+4.5 mm` clear of PTFE strips |
| `722.0 – 750.0` | `28.0` | `3× Helical Springs (r=46)` + `3× Al Hard-Stops (r=62)` | `28.0 mm` compressed exact | `28 + 6 = 34.0 mm` inside `35.0 mm` zone! |
| `750.0 – 760.0` | `10.0` | `Payload Aft Bulkhead 750` (6061-T6 / Ply) | `OD 156.6` (+ `153.0` aft step) | Central `Ø36 mm` Phase 2 bayonet bore |
| `760.0 – 960.0` | `200.0` | `Avionics Separation Coupler` (G10, `1.6 mm` wall) | `OD 156.5 / ID 153.3` | `90 mm` pinned upper + `110 mm` slip lower |
| `760.0 – 950.0` | `190.0` | `Avionics Bay & Center Sled` (`140×175×3 mm` G10) | `ID 153.3` (`3.53 L`) | Dual altimeters, `2× 2S` LiPo, BEC, P2/P3 servos |
| `850.0` | — | **Mid-Airframe Split Seam** (`Upper 600 / Lower 800 PVC`) | `OD 165.0 / ID 157.0` | `Upper + Lower = 1400.0 mm` exact |
| `875.0` | — | `4× M3 Nylon 6/6 Shear Pins` (`0°/90°/180°/270°`) | Through Lower PVC + G10 Coupler | `25 mm` aft of `850 mm` seam! |
| `950.0 – 960.0` | `10.0` | `Avionics Aft Bulkhead 960` (inside Coupler) | `OD 153.0` | CO₂ striker hub + dual Viton O-rings + eye-bolt |
| `960.0 – 1055.0` | `95.0` | `Phase 3 12g CO₂ Sleeve` + `Al/SS Diffuser` (`960–1030`) | Sleeve `Ø28`, Diffuser `Ø45` | `15 mm` aft gap to Main Parachute pack |
| `1016.5` & `1639.5` | `623.0` spc | `2× Delrin 1010 Rail Buttons` (`45°` azimuth) | External `Ø12 × 11 mm` | Fwd: backing block; Aft: M5 insert in `18 mm` ring |
| `1070.0 – 1250.0` | `180.0` | `2400 mm Main Parachute` Pack (`332 g`) | `Ø130 × 180 mm` | `15 mm` clear of CO₂ tip |
| `1250.0 – 1318.0` | `68.0` | `5 m Tubular Nylon Shock Cord` Pack (`80 g`) | `Ø110 × 68 mm` | `4 mm` clear of Forward Thrust Bulkhead |
| `1322.0 – 1337.0` | `15.0` | `Forward Thrust Bulkhead` (`12 mm` Ply + `3 mm` Al) | Ply `OD 156.6`, Al `OD 148.0` | `4× Ø6.5 mm` tie-rod holes on `Ø128` BCD |
| `1337.0 – 1650.0` | `313.0` | `Motor Mount Tube` (`2.0 mm` FG) + `94×313 mm` Motor | `OD 98.0 / ID 94.0` | Exact problem-statement motor envelope |
| `1337.0 – 1352.0` | `15.0` | `Forward Thrust/Shear Ring` (Birch Ply) | `OD 156.6 / ID 98.2` | `8× M6` radial shear bolts @ `Z = 1345 mm` |
| `1454.0 – 1460.0` | `6.0` | `Middle Centering Ring` (Birch Ply) | `OD 156.6 / ID 98.2` | Flush stop for `172 mm` fin tab LE (`+0.00 mm`) |
| `1460.0 – 1650.0` | `190.0` | `4× 6061-T6 Al Airfoil Fins` (`190/85/260/105 mm`) | `t = 4.0 mm`; Tab `172×29.5 mm` | Tabs `1460–1632 mm` (`0 mm` overhang) |
| `1466.0 – 1626.0` | `160.0` | `8× Al Fin L-Angles` (`20×15×2 mm`) + `16× M5` Bolts | Bolts @ `r = 61 mm`, `40 mm` pitch | `+6 mm` clearance to Middle & Aft rings |
| `1632.0 – 1650.0` | `18.0` | `Aft Thrust/Shear Ring` (Birch Ply, flush aft) | `OD 156.6 / ID 98.2` | `8× M6` radial bolts @ `1640` + Aft Rail Button insert |
| `1650.0 – 1656.0` | `6.0` | `Aft Aluminum Thrust Lip Flange` (6061-T6 Al) | **`OD 165.0 / ID 94.0`** | `4.0 mm` outer lip bears on squared PVC rim (`2,023 mm²`) |
| `1656.0 – 1659.0` | `3.0` | `Removable Motor Retention Cap` (6061-T6 Al) | **`OD 114.0 / ID 90.0`** | `4× M5` on `Ø104` BCD (`0°/90°/180°/270°`, clears `r=58` washers) |

### 3.2 Complete 360° Azimuth Deconfliction Clock Map (Zero Angular Interference!)

| Azimuth Angle(s) | Features Assigned to This Azimuth | Radial / Axial Isolation Verified |
|---|---|---|
| **`0°, 90°, 180°, 270°`** | `4×` Al Fins (`1460–1650`), `4× M5` Motor Retention Cap Bolts (`Ø104` BCD @ `1656`), `4× M3` Coupler Shear Pins (`875`) | All clear `45°` tie-rods & rail buttons by `45°` |
| **`0°` only** | Phase 1 Nose Kevlar Tether Anchor (`256`), Primary Altimeter side | Aligned so nose sweeps cleanly toward `0°` exterior |
| **`90°, 270°`** | `2× Ø4.0 mm` Phase 1 Nose Latch Pins (`275`) | `45°` clear of `305 mm` vents; `90°` clear of `0°` tether |
| **`0°, 120°, 240°`** | `3×` Phase 1 Springs (`r=62`), `3×` Phase 2 Springs (`r=46`), `3×` PTFE Glide Strips (`302–715`) | Symmetric `120°` tripod balance |
| **`60°, 180°, 300°`** | `3×` Phase 2 Aluminum Boost Hard-Stop Pillars (`r=62`) | `36.75 mm` edge gap to adjacent Phase 2 springs |
| **`45°, 135°, 225°, 315°`** | `4× M6` Thrust Tie-Rods (`r=64`, `1322–1656`), `4× Ø3.0 mm` Static Barometric Vents (`305`) | Dead-center between all 4 fins |
| **`45°` only** | `2×` Delrin Launch Rail Buttons (`1016.5` & `1639.5`) | `45°` clear of fins; `3.25 mm` solid wood clear of `45°` tie-rod |
| **`135°` only** | Phase 3 CO₂ Remove-Before-Flight (RBF) Safety Pin Access Port (`935`) | `90°` clear of rail buttons; `45°` clear of shear pins |
| **`22.5°, 67.5°, 112.5°, 157.5°, 202.5°, 247.5°, 292.5°, 337.5°`** | `16× M6` Countersunk Radial Shear Bolts (`8×` @ `1345`, `8×` @ `1640`) | `22.5°` clear of BOTH fins (`0°/90°`) AND tie-rods (`45°`)! |

### 3.3 Standard Engineering Fits & Hole Clearance Table
- **Slip-Fit Concentric Tubes:** `0.25 – 0.30 mm` radial clearance (`0.50 – 0.60 mm` diametral) on PVC ID `157.0 mm` → Coupler `OD 156.5 mm`, Nose Shoulder `OD 156.4 mm`, Bulkheads `OD 156.6 mm`.
- **Fastener Clearance Holes:** `M3 → Ø3.3 mm`, `M4 → Ø4.3 mm`, `M5 → Ø5.3 mm`, `M6 → Ø6.4 mm` (`Ø6.5 mm` on plywood rings).
- **Tapped Aluminum Holes (CAD Pilot Bore):** `M3 → Ø2.5 mm`, `M4 → Ø3.3 mm`, `M5 → Ø4.2 mm`, `M6 → Ø5.0 mm`.

### 3.4 FreeCAD Material Density & Visual Color Convention

| Material | Density (`g/cm³`) | FreeCAD RGB `(r, g, b)` | Transparency |
|---|---:|---|---:|
| uPVC Body Tube | `1.39` | `(0.86, 0.88, 0.90)` Light Gray | `0%` (`65%` in cutaway) |
| Fiberglass / G10 | `1.85` | `(0.88, 0.72, 0.25)` Amber Gold | `0%` (`40%` on nose shell) |
| 6061-T6 Aluminum | `2.70` | `(0.72, 0.76, 0.82)` Brushed Silver | `0%` |
| Birch Plywood | `0.63` | `(0.78, 0.60, 0.38)` Warm Birch | `0%` |
| Stainless Steel / Music Wire | `7.85` | `(0.42, 0.45, 0.50)` Dark Steel | `0%` |
| Delrin (POM) / PTFE | `1.42 / 2.20` | `(0.15, 0.68, 0.55)` Teal / White | `0%` |
| Reference Envelopes (CanSat / Chutes / Electronics) | N/A (fixed mass) | CanSat `(0.15, 0.45, 0.90)`, Chute `(0.92, 0.42, 0.12)` | `45%` |

---

## 4. STAGE A — Primary Airframe & Master Datums (`Parts 01 – 04`)
**Recommended Model & Effort:** **Gemini 4 Carbon — Medium**

---

### Part 01 — `P01_LowerBodyTube_PVC` *(GROUNDED MASTER DATUM)*
- **Stage:** A | **Material:** uPVC (`1.39 g/cm³`) | **Target Mass:** `~2,215 g` *(after slots/holes)* | **Station `Z`:** `850.0 – 1650.0 mm` | **Dependencies:** None *(Root Part)*
- **Exact Dimensions:**
  - Length: `800.00 mm` (`Z = 850.00` to `1650.00 mm`), `OD = 165.00 mm` (`R_o = 82.50`), `ID = 157.00 mm` (`R_i = 78.50`), wall `4.00 mm`.
  - **4× TTW Fin Slots (`0°, 90°, 180°, 270°`):** Width `4.20 mm` × axial length `172.00 mm` (`Z = 1460.00` to `1632.00 mm`), radial through-wall cut + **`Ø6.00 mm` circular crack-arrest relief holes** centered at BOTH ends (`Z = 1460.00` and `Z = 1632.00 mm`).
  - **4× M3 Shear Pin Holes (`0°, 90°, 180°, 270°`):** `Ø3.20 mm` radial through-wall at **`Z = 875.00 mm`**.
  - **1× CO₂ RBF Safety Pin Access Port (`135°`):** `Ø8.00 mm` radial through-wall at **`Z = 935.00 mm`**.
  - **2× Launch Rail Button Mount Holes (`45°`):** `Ø5.30 mm` radial through-wall at **`Z = 1016.50 mm`** and **`Z = 1639.50 mm`**.
  - **16× Radial Shear Bolt Countersunk Holes (`22.5° + 45°k`):** `8×` at **`Z = 1345.00 mm`** and `8×` at **`Z = 1640.00 mm`**, `Ø6.20 mm` through-bore with external `90°` countersink to `Ø11.5 mm` flush on OD.
- **Agent Prompt (`Part 01`):**
  > Model **Part 01 (`P01_LowerBodyTube_PVC`)** in FreeCAD using `freecad:create_document("P01_LowerBodyTube_PVC")` and `freecad:execute_code`. Follow all Global Rules in Section 2 (`+Z` aft, `Z = 850.0` to `1650.0 mm`). Store all dimensions in `PARAMS` and save the script to `cad/freecad/scripts/P01_LowerBodyTube_PVC.py`.
  > 1. Extrude a concentric hollow cylinder from `Z = 850.0` to `1650.0 mm` (`R_o = 82.50 mm`, `R_i = 78.50 mm`).
  > 2. Cut `4×` TTW fin slots (`4.20 mm` wide, `Z = 1460.0` to `1632.0 mm`) at `0°, 90°, 180°, 270°`, unioned with `Ø6.00 mm` radial crack-arrest holes at `Z = 1460.0` and `1632.0 mm`.
  > 3. Cut `4× Ø3.20 mm` shear pin holes at `Z = 875.0 mm` (`0°/90°/180°/270°`), `1× Ø8.00 mm` RBF access port at `Z = 935.0 mm` (`135°`), `2× Ø5.30 mm` rail button holes at `Z = 1016.5` & `1639.5 mm` (`45°`), and `16×` countersunk `M6` radial bolt holes (`Ø6.20` bore, `90°` csk to `Ø11.5` on outer wall) at `Z = 1345.0` & `1640.0 mm` (`22.5° + 45°k`).
  > 4. Color `(0.86, 0.88, 0.90)`, run the mandatory `CADCHECK` assertion (`Z=[850.00, 1650.00]`, `X/Y=[-82.50, 82.50]`, `mass ≈ 2215 g`), save `.FCStd` to `cad/freecad/parts/P01_LowerBodyTube_PVC.FCStd` and `.step` to `cad/freecad/step/P01_LowerBodyTube_PVC.step`.
  > 5. Document Onshape Mate Connectors in script comments: `MC_FWD_SEAM (0,0,850,+Z)`, `MC_AFT_RIM (0,0,1650,+Z)`, `MC_FIN_0 (82.5,0,1632,+X)`.
  > 6. Capture `get_view("Isometric")` and `get_view("Right")` (showing fin slots & bolt patterns) and show the results to the user before moving to Part 02.

---

### Part 02 — `P02_UpperBodyTube_PVC`
- **Stage:** A | **Material:** uPVC (`1.39 g/cm³`) | **Target Mass:** `~1,680 g` | **Station `Z`:** `250.0 – 850.0 mm` | **Dependencies:** Part 01
- **Exact Dimensions:**
  - Length: `600.00 mm` (`Z = 250.00` to `850.00 mm`), `OD = 165.00 mm`, `ID = 157.00 mm`, wall `4.00 mm`.
  - **4× Static Barometric Vent Holes (`45°, 135°, 225°, 315°`):** `Ø3.00 mm` radial through-wall at **`Z = 305.00 mm`**.
  - **2× Phase 1 Nose Latch Pin Holes (`90°, 270°`):** `Ø4.20 mm` radial through-wall at **`Z = 275.00 mm`**.
  - **1× Phase 1 Kevlar Tether Anchor Hole (`0°`):** `Ø5.30 mm` radial through-wall at **`Z = 258.00 mm`** (reinforced internally with washer/eyebolt).
  - **4× Upper Coupler Permanent Pinning Holes (`45°, 135°, 225°, 315°`):** `Ø4.20 mm` radial through-wall at **`Z = 805.00 mm`** (M4 countersunk screws locking upper 90 mm of G10 coupler).
  - **1× Avionics Arming Switch Port (`180°`):** `Ø12.00 mm` radial through-wall at **`Z = 825.00 mm`**.
  - **Squared End-Face @ `Z = 250.00 mm`:** Flat `4.00 mm` annular rim (`R = 78.5 → 82.5 mm`) serving as bearing seat for Phase 1 rim springs!
- **Agent Prompt (`Part 02`):**
  > Model **Part 02 (`P02_UpperBodyTube_PVC`)** in FreeCAD (`create_document("P02_UpperBodyTube_PVC")`), saving script to `cad/freecad/scripts/P02_UpperBodyTube_PVC.py`.
  > 1. Extrude concentric hollow cylinder `Z = 250.00` to `850.00 mm` (`R_o = 82.50`, `R_i = 78.50 mm`). Ensure `Z = 250.00` and `Z = 850.00` end faces are dead-flat.
  > 2. Cut radial holes: `4× Ø3.00 mm` static vents at `Z = 305.0 mm` (`45°/135°/225°/315°`); `2× Ø4.20 mm` nose pin ports at `Z = 275.0 mm` (`90°/270°`); `1× Ø5.30 mm` tether anchor at `Z = 258.0 mm` (`0°`); `4× Ø4.20 mm` coupler lock holes at `Z = 805.0 mm` (`45°/135°/225°/315°`); `1× Ø12.00 mm` rotary arming switch access at `Z = 825.0 mm` (`180°`).
  > 3. Run `CADCHECK` (`Z=[250.00, 850.00]`, `mass ≈ 1680 g`), save `.FCStd` + `.step`, record Mate Connectors `MC_NOSE_RIM (0,0,250,+Z)` and `MC_AFT_SEAM (0,0,850,+Z)`.
  > 4. Capture `get_view("Isometric")` and `get_view("Front")` and show the user before Part 03.

---

### Part 03 — `P03_AvionicsCoupler_G10`
- **Stage:** A | **Material:** G10 Fiberglass (`1.85 g/cm³`) | **Target Mass:** `~286 g` | **Station `Z`:** `760.0 – 960.0 mm` | **Dependencies:** Parts 01, 02
- **Exact Dimensions:**
  - Length: `200.00 mm` (`Z = 760.00` to `960.00 mm`), `OD = 156.50 mm` (`R_o = 78.25`, `0.25 mm` radial slip fit inside `157.00 mm` PVC), `ID = 153.30 mm` (`R_i = 76.65`, `1.60 mm` wall).
  - `0.50 mm × 45°` lead-in chamfer on outer aft edge (`Z = 960.00 mm`) for smooth parachute bay re-assembly.
  - **4× Permanent Upper Lock Holes (`45°, 135°, 225°, 315°`):** `Ø4.20 mm` at `Z = 805.00 mm` (aligns with Part 02).
  - **4× M3 Shear Pin Holes (`0°, 90°, 180°, 270°`):** `Ø3.20 mm` at `Z = 875.00 mm` (aligns with Part 01).
  - **1× Arming Switch Port (`180°`):** `Ø12.00 mm` at `Z = 825.00 mm` (aligns with Part 02).
  - **1× RBF Access Port (`135°`):** `Ø8.00 mm` at `Z = 935.00 mm` (aligns with Part 01).
- **Agent Prompt (`Part 03`):**
  > Model **Part 03 (`P03_AvionicsCoupler_G10`)** in FreeCAD (`create_document("P03_AvionicsCoupler_G10")`), script at `cad/freecad/scripts/P03_AvionicsCoupler_G10.py`.
  > 1. Extrude hollow tube `Z = 760.00` to `960.00 mm` (`R_o = 78.25`, `R_i = 76.65 mm`) with `0.50 mm × 45°` chamfer on outer edge at `Z = 960.00 mm`.
  > 2. Cut all matching radial ports: `4× Ø4.20 mm @ Z=805 (45°+90°k)`, `4× Ø3.20 mm @ Z=875 (0°+90°k)`, `1× Ø12.00 mm @ Z=825 (180°)`, `1× Ø8.00 mm @ Z=935 (135°)`.
  > 3. Color Amber Gold `(0.88, 0.72, 0.25)`, run `CADCHECK` (`Z=[760.00, 960.00]`, `mass ≈ 286 g`), save `.FCStd` + `.step`, record `MC_SEAM (0,0,850,+Z)` and `MC_AFT_BH (0,0,960,+Z)`.
  > 4. Capture `get_view("Isometric")` + `get_view("Front")` and show the user before Part 04.

---

### Part 04 — `P04_NoseCone_Fiberglass`
- **Stage:** A | **Material:** Fiberglass (`1.85 g/cm³`) | **Target Mass:** `~423.5 g` | **Station `Z`:** `0.0 – 300.0 mm` | **Dependencies:** Part 02
- **Exact Dimensions:**
  - **External Tangent Ogive (`Z = 0.00` to `250.00 mm`):** Base `R_base = 82.50 mm`, Length `L = 250.00 mm`, Ogive Arc Radius **`ρ = 420.0379 mm`** (center at `r = −337.5379 mm, z = 250.00 mm`), rounded `R = 2.50 mm` nose tip radius at `Z = 0` for real-world fiberglass layup & OCCT manifold cleanliness.
  - **Wall Thickness:** `2.00 mm` uniform normal wall (`r_in(z) = r_out(z) − 2.0/cos(α)`), **OPEN SHOULDER** (uncapped aft end so `800 mm` drag chute & Phase 1 rim springs mount cleanly inside!).
  - **Open Slip-Fit Shoulder (`Z = 250.00` to `300.00 mm`, `50.00 mm` long):** `OD = 156.40 mm` (`R_o = 78.20`, `0.30 mm` radial slip fit in `157.00 mm` PVC), `ID = 152.40 mm` (`R_i = 76.20`, `2.00 mm` wall), `0.50 mm × 45°` lead-in chamfer at `Z = 300.00 mm`.
  - **Base Step Face (`Z = 250.00 mm`):** Flat `4.30 mm` wide annular step (`R = 78.20 → 82.50 mm`) seating flush against `Upper Body Tube` rim.
  - **2× Phase 1 Latch Pin Bushing Holes (`90°, 270°`):** `Ø4.20 mm` radial through-shoulder at **`Z = 275.00 mm`**.
  - **3× Spring Guide Foot Relief Notches (`0°, 120°, 240°`):** Optional `6.0 mm wide × 4.0 mm deep` radial slots in the `Z = 250.0` shoulder step (`Z = 248–252 mm`) allowing the 3 internal L-shaped nylon spring push-feet to press straight onto the `4.0 mm` PVC rim!
- **Agent Prompt (`Part 04`):**
  > Model **Part 04 (`P04_NoseCone_Fiberglass`)** in FreeCAD using **`freecad:execute_code_headless`** (revolved curved shell + boolean cuts) then reload in GUI, script at `cad/freecad/scripts/P04_NoseCone_Fiberglass.py`.
  > 1. Construct a closed 2D meridian profile in the `X-Z` plane (`X = r ≥ 0`, `Z = 0 → 300 mm`): outer tangent ogive arc from `(0, 0)` (with `R = 2.5 mm` tip blend) through `r_out(z) = sqrt(420.0379^2 - (250-z)^2) - 337.5379` to `(82.50, 250.00)`, step inward to `(78.20, 250.00)`, down to `(78.20, 300.00)` (with `0.5 mm` chamfer), inward to `(76.20, 300.00)`, back up to `(76.20, 250.00)`, then inner offset ogive curve (`2.00 mm` normal wall thickness) meeting the `Z` axis smoothly at `(0, ~8.0 mm)`.
  > 2. Revolve `360°` around `+Z` axis.
  > 3. Cut `2× Ø4.20 mm` radial pin holes at `Z = 275.0 mm` (`90°/270°`) and `3×` rim-foot pass-through notches (`6.0 mm` arc width × `4.0 mm` axial at `Z = 250.0`, `R = 75 → 80 mm`) at `0°, 120°, 240°`.
  > 4. Color Amber Gold `(0.88, 0.72, 0.25)` with `30%` transparency, run `CADCHECK` (`Z=[0.00, 300.00]`, `mass ≈ 423.5 g`), save `.FCStd` + `.step`, record `MC_BASE_RIM (0,0,250,+Z)`.
  > 5. Capture `get_view("Isometric")` and a half-section view (`X > 0` clip or `"Front"`) showing the `2.0 mm` open-shoulder wall, then proceed to **Stage A Gate**!

#### 🛑 STAGE A GATE — Mandatory Review Before Stage B
> Assemble `P01`, `P02`, `P03`, `P04` into `cad/freecad/assemblies/UVCE_Marvel_Master.FCStd`. Verify:
> 1. Total airframe span `Z = 0.00 → 1650.00 mm` (`Upper + Lower PVC = 1400.00 mm` exact).
> 2. Pairwise boolean `common()` clash volume between all 4 parts = **`0.00 mm³`**.
> 3. Visual concentricity of `875 mm` shear pin holes (`P01↔P03`), `805 mm` lock holes (`P02↔P03`), and `275 mm` nose latch holes (`P02↔P04`).
> 4. Show user `Isometric` + `Front` half-section cutaway screenshots and **WAIT FOR USER APPROVAL** before starting Stage B!

---

## 5. STAGE B — Propulsion, Thrust Transfer & Fin-Can Subassembly (`Parts 05 – 13`)
**Recommended Model & Effort:** **Gemini 4 Carbon — High**

---

### Part 05 — `P05_MotorMountTube_FG`
- **Stage:** B | **Material:** Fiberglass (`1.85 g/cm³`) | **Target Mass:** `~349.3 g` | **Station `Z`:** `1337.0 – 1650.0 mm` | **Dependencies:** Stage A
- **Exact Dimensions:** Length `313.00 mm` (`Z = 1337.00` to `1650.00 mm`), `OD = 98.00 mm` (`R_o = 49.00`), **`ID = 94.00 mm`** (`R_i = 47.00`, `2.00 mm` wall), `0.50 mm × 45°` internal lead-in chamfer at `Z = 1650.00 mm` for smooth motor loading. **Zero radial holes** (motor bore remains 100% smooth & gas-sealed!).
- **Agent Prompt (`Part 05`):**
  > Model **Part 05 (`P05_MotorMountTube_FG`)** in FreeCAD (`Z = 1337.00 → 1650.00 mm`, `R_o = 49.00`, `R_i = 47.00 mm`, `0.50 mm` internal chamfer at `Z = 1650.00`). Save script, `.FCStd`, `.step`, verify `CADCHECK` (`mass ≈ 349.3 g`), record `MC_FWD (0,0,1337,+Z)` & `MC_AFT (0,0,1650,+Z)`, show `Isometric` view.

---

### Part 06 — `P06_AftThrustLipFlange_Al` *(PRIMARY 360° PVC THRUST-BEARING LIP)*
- **Stage:** B | **Material:** 6061-T6 Aluminum (`2.70 g/cm³`) | **Target Mass:** `~234.0 g` | **Station `Z`:** `1650.0 – 1656.0 mm` | **Dependencies:** Parts 01, 05
- **Exact Dimensions:**
  - Main plate: `Z = 1650.00` to `1656.00 mm` (`6.00 mm` thick), **`OD = 165.00 mm`** (`R_o = 82.50`, flush with PVC OD — outer `4.00 mm` radial annulus `R = 78.5 → 82.5 mm` bears directly on squared PVC aft rim = `2,023 mm²`!), **`ID = 94.00 mm`** (`R_i = 47.00`, full pass-through bore for rear motor insertion).
  - Concentric MMT pilot pocket on forward face (`Z = 1650.00` to `1651.50 mm`, `1.50 mm` deep): `OD = 98.30 mm` / `ID = 94.00 mm` locating the `98 mm` OD fiberglass MMT concentrically.
  - **4× M6 Tie-Rod Holes (`45°, 135°, 225°, 315°`):** `Ø6.50 mm` through-holes on **`Ø128.00 mm` BCD** (`r = 64.00 mm`), with optional `Ø12.5 × 1.0 mm` spot-face on aft face.
  - **4× M5 Retention Cap Tapped Holes (`0°, 90°, 180°, 270°`):** `Ø4.20 mm` tap-drill holes (M5×0.8) on **`Ø104.00 mm` BCD** (`r = 52.00 mm`).
  - `0.50 mm` outer aft edge chamfer (`Z = 1656.00 mm`) for clean handling.
- **Agent Prompt (`Part 06`):**
  > Model **Part 06 (`P06_AftThrustLipFlange_Al`)** in FreeCAD (`Z = 1650.00 → 1656.00 mm`, `OD 165.00 / ID 94.00 mm`, `1.50 mm` deep × `Ø98.30 mm` MMT pilot groove on forward face, `4× Ø6.50 mm` holes on `Ø128.0 mm` BCD @ `45°+90°k`, `4× Ø4.20 mm` M5 tap holes on `Ø104.0 mm` BCD @ `0°+90°k`). Verify `CADCHECK` (`mass ≈ 234 g`), save `.FCStd` + `.step`, record `MC_PVC_SEAT (0,0,1650,+Z)` and `MC_CAP_MOUNT (0,0,1656,+Z)`, capture `Isometric` + `Bottom` views.

---

### Part 07 — `P07_MotorRetentionCap_Al`
- **Stage:** B | **Material:** 6061-T6 Aluminum (`2.70 g/cm³`) | **Target Mass:** `~31.0 g` | **Station `Z`:** `1656.0 – 1659.0 mm` | **Dependencies:** Part 06
- **Exact Dimensions:**
  - Annular ring: `Z = 1656.00` to `1659.00 mm` (`3.00 mm` thick), **`OD = 114.00 mm`** (`r = 57.00 mm` — clears `r = 58.0–70.0 mm` M6 tie-rod washers by `+1.00 mm` radially & `45°` azimuthally!), **`ID = 90.00 mm`** (`r = 45.00 mm`, creating a `2.00 mm` radial inner retention lip over the `94.00 mm` motor casing).
  - **4× M5 SHCS Clearance Holes (`0°, 90°, 180°, 270°`):** `Ø5.30 mm` through-holes on **`Ø104.00 mm` BCD** (`r = 52.00 mm`).
- **Agent Prompt (`Part 07`):**
  > Model **Part 07 (`P07_MotorRetentionCap_Al`)** in FreeCAD (`Z = 1656.00 → 1659.00 mm`, `OD 114.00 / ID 90.00 mm`, `4× Ø5.30 mm` holes on `Ø104.0 mm` BCD @ `0°/90°/180°/270°`). Verify `CADCHECK` (`mass ≈ 31 g`) and explicitly verify `R_max (57.0 mm) < R_washer_min (58.0 mm)`. Save `.FCStd` + `.step`, capture `Isometric` + `Bottom` views.

---

### Part 08 — `P08_AftThrustRing_Ply`
- **Stage:** B | **Material:** Birch Plywood (`0.63 g/cm³`) | **Target Mass:** `~134.0 g` | **Station `Z`:** `1632.0 – 1650.0 mm` | **Dependencies:** Parts 01, 05, 06
- **Exact Dimensions:**
  - Thick ring: `Z = 1632.00` to `1650.00 mm` (**`18.00 mm`** thick, flush aft at `1650.00 mm`), `OD = 156.60 mm`, `ID = 98.20 mm`.
  - **4× M6 Tie-Rod Holes (`45°, 135°, 225°, 315°`):** `Ø6.50 mm` axial through-holes on `Ø128.00 mm` BCD (`r = 64.00 mm`).
  - **8× Radial Shear Bolt Anchor Pockets (`22.5° + 45°k` @ `Z = 1640.00 mm`):** Radial `Ø6.40 mm` holes extending `18.0 mm` inward from OD (`R = 60.3 → 78.3 mm`) + `12×12×10 mm` internal nut/T-nut relief pockets.
  - **1× Aft Rail Button M5 Insert Bore (`45°` @ `Z = 1639.50 mm`):** Radial `Ø6.50 mm` blind bore `8.00 mm` deep from OD (`R = 70.3 → 78.3 mm` — maintains `3.05 mm` solid plywood wall outside `r = 67.25 mm` edge of the `45°` M6 tie-rod hole!).
- **Agent Prompt (`Part 08`):**
  > Model **Part 08 (`P08_AftThrustRing_Ply`)** in FreeCAD (`Z = 1632.00 → 1650.00 mm`, `OD 156.60 / ID 98.20 mm`). Add `4× Ø6.50 mm` axial tie-rod holes (`Ø128` BCD @ `45°+90°k`), `8×` radial `Ø6.40 mm` shear bolt bores at `Z = 1640.0 mm` (`22.5°+45°k`), and `1× Ø6.50 × 8.00 mm` blind radial M5 insert bore at `45°`, `Z = 1639.5 mm`. Assert minimum wall between rail-button bore and `45°` tie-rod hole is `≥ 3.0 mm`. Verify `CADCHECK` (`mass ≈ 134 g`), save `.FCStd` + `.step`, show `Isometric` + `Top` views.

---

### Part 09 — `P09_MiddleCenteringRing_Ply`
- **Stage:** B | **Material:** Birch Plywood (`0.63 g/cm³`) | **Target Mass:** `~44.7 g` | **Station `Z`:** `1454.0 – 1460.0 mm` | **Dependencies:** Parts 05, 08
- **Exact Dimensions:**
  - Ring: `Z = 1454.00` to `1460.00 mm` (`6.00 mm` thick — aft face `Z = 1460.00 mm` sits flush against forward leading edge of all 4 Rev 2.2 `172.00 mm` fin tabs!), `OD = 156.60 mm`, `ID = 98.20 mm`.
  - **4× M6 Tie-Rod Holes (`45°, 135°, 225°, 315°`):** `Ø6.50 mm` axial through-holes on `Ø128.00 mm` BCD (`r = 64.00 mm`).
- **Agent Prompt (`Part 09`):**
  > Model **Part 09 (`P09_MiddleCenteringRing_Ply`)** in FreeCAD (`Z = 1454.00 → 1460.00 mm`, `OD 156.60 / ID 98.20 mm`, `4× Ø6.50 mm` axial holes on `Ø128` BCD @ `45°+90°k`). Verify `CADCHECK` (`mass ≈ 44.7 g`), save `.FCStd` + `.step`, show `Isometric` view.

---

### Part 10 — `P10_FwdThrustRing_Ply`
- **Stage:** B | **Material:** Birch Plywood (`0.63 g/cm³`) | **Target Mass:** `~111.7 g` | **Station `Z`:** `1337.0 – 1352.0 mm` | **Dependencies:** Parts 01, 05
- **Exact Dimensions:**
  - Ring: `Z = 1337.00` to `1352.00 mm` (`15.00 mm` thick), `OD = 156.60 mm`, `ID = 98.20 mm`.
  - **4× M6 Tie-Rod Holes (`45°, 135°, 225°, 315°`):** `Ø6.50 mm` axial through-holes on `Ø128.00 mm` BCD (`r = 64.00 mm`).
  - **8× Radial Shear Bolt Bores (`22.5° + 45°k` @ `Z = 1345.00 mm`):** Radial `Ø6.40 mm` holes `18.0 mm` deep from OD (aligns with Part 01 forward shear bolt ring).
- **Agent Prompt (`Part 10`):**
  > Model **Part 10 (`P10_FwdThrustRing_Ply`)** in FreeCAD (`Z = 1337.00 → 1352.00 mm`, `OD 156.60 / ID 98.20 mm`, `4× Ø6.50 mm` axial tie-rod holes on `Ø128` BCD, `8×` radial `Ø6.40 mm` bores at `Z = 1345.0 mm` @ `22.5°+45°k`). Verify `CADCHECK` (`mass ≈ 111.7 g`), save `.FCStd` + `.step`, show `Isometric` view.

---

### Part 11 — `P11_FwdThrustBulkheadAndTieRods`
- **Stage:** B | **Material:** Birch Ply (`0.63`) + 6061-T6 Al (`2.70`) + A2-70 SS (`7.85`) | **Target Mass:** `146.4 g` Ply + `139.3 g` Al + `232 g` Tie-Rods | **Station `Z`:** `1322.0 – 1656.0 mm` | **Dependencies:** Parts 06, 08, 09, 10
- **Exact Dimensions (3 sub-solids in one clean document / subassembly):**
  1. **`FwdThrustBulkhead_Ply`:** Solid disc `Z = 1322.00` to `1334.00 mm` (`12.00 mm` thick), `OD = 156.60 mm`, `4× Ø6.50 mm` holes on `Ø128` BCD (`45°+90°k`), central `2× Ø6.50 mm` U-bolt holes (`±18.0 mm` on `X` axis) for Main Parachute anchor.
  2. **`FwdThrustPlate_Al`:** Solid load-spreader disc `Z = 1334.00` to `1337.00 mm` (`3.00 mm` thick), `OD = 148.00 mm`, matching `4× Ø6.50 mm` holes on `Ø128` BCD (`45°+90°k`) + `2× Ø6.50 mm` U-bolt holes.
  3. **`TieRods_4xM6_SS`:** `4×` smooth nominal `Ø6.00 mm` rods (`Z = 1314.00` to `1664.00 mm`, `350 mm` overall allowing `8 mm` nut/washer projection at each end, clamping `1322–1656 mm`) at `r = 64.00 mm` (`45°, 135°, 225°, 315°`), with `Ø12.0 × 1.6 mm` washers & `M6` hex nuts at `Z = 1322` and `Z = 1656`.
- **Agent Prompt (`Part 11`):**
  > Model **Part 11 (`P11_FwdThrustBulkheadAndTieRods`)** in FreeCAD containing 3 named solids: `FwdThrustBulkhead_Ply` (`Z=1322–1334, OD 156.6`), `FwdThrustPlate_Al` (`Z=1334–1337, OD 148.0`), and `TieRods_4xM6_SS` (`4× Ø6.00 mm` rods `Z=1314–1664` @ `r=64.0, 45°+90°k` with M6 washers/nuts). Include a `Ø6 mm` forged U-bolt loop protruding `-20 mm` (`Z=1302–1322`) on the forward face of the bulkhead for shock-cord attachment. Run `CADCHECK` on each solid, save `.FCStd` + `.step`, show `Isometric` + `Front` views.

---

### Part 12 — `P12_TrapezoidalFin_Al` *(4× INSTANCES @ `0°, 90°, 180°, 270°`)*
- **Stage:** B | **Material:** 6061-T6 Aluminum (`2.70 g/cm³`) | **Target Mass:** `~368 g` per fin (`1,471 g` for 4 fins) | **Station `Z`:** `1460.0 – 1650.0 mm` | **Dependencies:** Parts 01, 05, 08, 09
- **Exact Dimensions (Rev 2.2 Locked 1,000 m Flush Geometry — Base Instance at `0°` / `+X`):**
  - **External Fin Planform (`X = 82.50` to `342.50 mm`, Span `b = 260.00 mm`):**
    - Root Leading Edge: `(X = 82.50, Z = 1460.00 mm)`
    - Root Trailing Edge: `(X = 82.50, Z = 1650.00 mm)` (`Root Chord c_r = 190.00 mm`, **`0.00 mm` aft overhang!**)
    - Tip Leading Edge: `(X = 342.50, Z = 1565.00 mm)` (`Sweep Λ = 105.00 mm`, `22.0°` LE sweep)
    - Tip Trailing Edge: `(X = 342.50, Z = 1650.00 mm)` (`Tip Chord c_t = 85.00 mm`, flush vertical TE!)
  - **Cross-Section (Symmetric Airfoil / Double-Bevel `4.00 mm` Plate):**
    - Maximum thickness `t = 4.00 mm` (`Y = ±2.00 mm`) across middle `60%` of chord; `20%` leading-edge symmetric parabolic/linear bevel to `0.40 mm` blunt radius; `20%` trailing-edge symmetric taper to `0.40 mm` edge.
  - **Through-the-Wall (TTW) Tab (`X = 49.00` to `82.50 mm`, `33.50 mm` total radial depth = `4.0 mm` PVC wall + `29.5 mm` internal bay):**
    - Exact axial span: **`Z = 1460.00` to `1632.00 mm`** (`172.00 mm` long — `+0.00 mm` flush fit between Middle Ring `1460` and Aft Ring `1632`!), flat uniform `4.00 mm` thickness (`Y = ±2.00 mm`).
    - **4× M5 Bolt Holes through Tab (`X = 61.00 mm`):** `Ø5.30 mm` through-holes (`Y` axis) at **`Z = 1486.0, 1526.0, 1566.0, 1606.0 mm`** (`40.0 mm` pitch, `26 mm` edge distance from `1460/1632`, `20 mm` edge distance inside `160 mm` L-angles!).
- **Agent Prompt (`Part 12`):**
  > Model **Part 12 (`P12_TrapezoidalFin_Al`)** in FreeCAD using **`freecad:execute_code_headless`** (lofted symmetric airfoil external fin + unioned flat `4.00 mm` TTW tab), script at `cad/freecad/scripts/P12_TrapezoidalFin_Al.py`.
  > 1. Loft the external airfoil fin between Root (`X = 82.50 mm, Z = 1460 → 1650, max t = 4.00 mm`) and Tip (`X = 342.50 mm, Z = 1565 → 1650, max t = 4.00 mm`) with `20%` LE/TE symmetric airfoil tapers (`0.40 mm` edge lands).
  > 2. Fuse the rectangular TTW tab (`X = 49.00 → 82.50 mm`, `Z = 1460.00 → 1632.00 mm`, `Y = -2.00 → +2.00 mm`).
  > 3. Cut `4× Ø5.30 mm` bolt holes along `Y` at `X = 61.00 mm`, `Z = [1486.0, 1526.0, 1566.0, 1606.0]`.
  > 4. Run `CADCHECK` (`mass ≈ 350–380 g` single fin), save single-fin `.FCStd` + `.step`, AND generate a 4-fin polar array (`0°, 90°, 180°, 270°`) for the master assembly. Capture `Isometric`, `Front`, and `Top` (airfoil profile) views.

---

### Part 13 — `P13_FinLBracketsAndRailButtons`
- **Stage:** B | **Material:** 6061-T6 Al (`2.70`) + Delrin POM (`1.42`) | **Target Mass:** `230 g` (8× L-angles) + `1.7 g` (2× Buttons) | **Station `Z`:** `1016.5` & `1466–1640 mm` | **Dependencies:** Parts 01, 05, 08, 12
- **Exact Dimensions:**
  1. **`FinLAngle_20x15x2` (`8×` instances = 2 per fin, flanking `Y = ±2.00 mm` on Fin 0°, then rotated `90°/180°/270°`):**
     - Length: **`160.00 mm`** (`Z = 1466.00` to `1626.00 mm` — `6.00 mm` clearance to both Middle Ring `1460` & Aft Ring `1632`!).
     - L-section: `20.00 mm` radial leg (`X = 49.00 → 69.00 mm`, thickness `2.00 mm` at `Y = +2.00 → +4.00 mm` and `Y = -4.00 → -2.00 mm`) + `15.00 mm` tangential foot (`Y = ±2.00 → ±17.00 mm`, `2.00 mm` thick sitting on `R = 49.00 mm` MMT OD).
     - `4× Ø5.30 mm` M5 bolt holes in vertical leg at `X = 61.00 mm`, `Z = [1486.0, 1526.0, 1566.0, 1606.0]` (matches Part 12 exact!) + `3× Ø4.00 mm` epoxy-rivet holes in horizontal foot.
  2. **`RailButtons_1010_Delrin` (`2×` at `45°` azimuth, `Z = 1016.50` and `1639.50 mm`):**
     - Verified standard **1010 Delrin flanged spool** (fits `1"×1"` 1010 rail `6.35 mm` slot): base flange **`Ø9.65 × 2.5 mm`** sitting on `R = 82.50 mm` PVC OD, waist **`Ø5.33 × 4.5 mm`** (clears `6.35 mm` rail slot freely), outer flange **`Ø9.65 × 2.5 mm`** (total height **`9.50 mm`**), central `#8-32 / M4` or `M5` `82°/90°` countersunk bore + `25 × 25 × 12 mm` internal birch/Al backing block glued inside PVC at `Z = 1016.50 mm` (`45°`).
- **Agent Prompt (`Part 13`):**
  > Model **Part 13 (`P13_FinLBracketsAndRailButtons`)** in FreeCAD: (a) `8×` `20×15×2.0 mm` Al L-angles (`Z = 1466–1626 mm`) flanking all 4 fin tabs with aligned `Ø5.30 mm` bolt holes at `r = 61.0 mm, Z = [1486, 1526, 1566, 1606]`; (b) `2×` 1010 Delrin rail buttons at `45°`, `Z = 1016.5` & `1639.5 mm` plus the `25×25×12 mm` curved internal backing block at `Z = 1016.5 mm`. Assert zero intrusion inside `R = 47.0 mm` motor bore and zero collision with `45°` tie-rod. Run `CADCHECK`, save `.FCStd` + `.step`, show `Isometric` + zoomed fin-root views.

#### 🛑 STAGE B GATE — Mandatory Review + Optional CalculiX FEM Before Stage C
> Assemble Stage A + Stage B (`P01 – P13`) into `UVCE_Marvel_Master.FCStd`. Verify:
> 1. Zero pairwise clashes (`< 0.5 mm³`) across all 13 parts (`4×` fin tabs flush `1460–1632 mm`, `8×` L-angles `1466–1626 mm`, `4×` M6 tie-rods clear `Ø114` cap, Aft Rail Button clears `45°` tie-rod).
> 2. *(Recommended Bonus Check)* Run `freecad:run_fem_analysis` on `P06_AftThrustLipFlange_Al` under `3,522 N` (`3×` factored thrust) and verify von Mises stress `< 160 MPa`.
> 3. Show user `Isometric`, `Bottom` (aft motor lip + cap), and `Fin-Can Cutaway` screenshots and **WAIT FOR USER APPROVAL** before Stage C!

---

## 6. STAGE C — Avionics Bay Core & Structural Bulkheads (`Parts 14 – 16`)
**Recommended Model & Effort:** **Gemini 4 Carbon — Medium**

---

### Part 14 — `P14_PayloadAftBulkhead_750`
- **Stage:** C | **Material:** 6061-T6 Aluminum (`2.70`) or Birch Ply+Al Composite (`10 mm` thick; CAD as 6061-T6 pocketed or Birch Ply `10 mm` + `3 mm` Al hub plate — use **6061-T6 pocketed `10.0 mm` = `~135 g`** or **`10 mm` Birch Ply `~118 g`**, lock **`10 mm` Birch Ply + bonded `2 mm` Al bayonet wear ring** to match `.ork` `122 g`!) | **Station `Z`:** `750.0 – 760.0 mm` | **Dependencies:** Parts 02, 03
- **Exact Dimensions:**
  - Main disc: `Z = 750.00` to `760.00 mm` (`10.00 mm` thick), `OD = 156.60 mm` (seats inside Upper PVC Tube immediately ahead of `760 mm` G10 coupler).
  - Aft pilot step: `Z = 760.00` to `764.00 mm` (`4.00 mm` tall), `OD = 153.00 mm` (slip-fits cleanly into `153.30 mm` ID G10 coupler for concentric centering!).
  - **Central Phase 2 Bayonet Bore:** `Ø36.00 mm` through-bore at `(0, 0)` (passes the `Ø16 mm` bayonet post + houses the Phase 2 rotating cam-ring recess `Ø46.0 × 6.0 mm` on the aft `Z = 758–764 mm` side!).
  - **3× Phase 2 Spring Alignment Bosses (`0°, 120°, 240°` @ `r = 46.00 mm`):** `Ø20.0 × 3.0 mm` raised forward centering bosses (`Z = 747.0–750.0 mm`) locating the `3×` `OD 24 mm / ID 20.8 mm` helical springs!
  - **3× Aluminum Boost Hard-Stop Mount Holes (`60°, 180°, 300°` @ `r = 62.00 mm`):** `Ø5.30 mm` M5 through-holes bolting the `3×` `Ø14×28 mm` boost hard-stop pillars!
  - **2× Avionics Sled Rail Holes (`90°, 270°` @ `r = 65.00 mm`):** `Ø6.40 mm` holes for the `2× M6` Avionics Sled all-thread rods (`760–950 mm`).
  - **1× Wire Pass-Through Grommet Hole (`0°` @ `r = 68.00 mm`):** `Ø8.00 mm` slot/bore for the flat Kapton FFC cable routing up to Phase 1 Nose Servo (`250 mm`)!
- **Agent Prompt (`Part 14`):**
  > Model **Part 14 (`P14_PayloadAftBulkhead_750`)** in FreeCAD (`Z = 750.00 → 760.00 mm, OD 156.60` + `Z = 760.00 → 764.00 mm, OD 153.00` aft pilot step). Cut central `Ø36.00 mm` bore + aft cam-ring pocket (`Ø46.00 × 6.00 mm`, `Z = 758–764`), add `3× Ø20.0 × 3.0 mm` forward spring centering bosses (`r = 46.0, 0°/120°/240°`), cut `3× Ø5.30 mm` hard-stop holes (`r = 62.0, 60°/180°/300°`), `2× Ø6.40 mm` sled-rod holes (`r = 65.0, 90°/270°`), and `1× Ø8.00 mm` FFC cable hole (`r = 68.0, 0°`). Run `CADCHECK`, save `.FCStd` + `.step`, record `MC_PAYLOAD_FLOOR (0,0,750,+Z)`, show `Isometric` + `Top` + `Bottom` views.

---

### Part 15 — `P15_AvionicsAftBulkhead_960`
- **Stage:** C | **Material:** Birch Plywood + Central 6061-T6 Al CO₂ Boss (`~117 g`) | **Station `Z`:** `950.0 – 960.0 mm` | **Dependencies:** Part 03
- **Exact Dimensions:**
  - Disc: `Z = 950.00` to `960.00 mm` (`10.00 mm` thick), `OD = 153.00 mm` (bonds/pins flush inside aft end of `153.30 mm` ID G10 coupler!).
  - **Central Phase 3 CO₂ Striker & Sleeve Boss `(0, 0)`:** `Ø28.00 mm` central threaded/flanged mount bore (`4× Ø4.30 mm` M4 flange bolt pattern on `Ø38.00 mm` BCD @ `45°+90°k` clamping the aft CO₂ sleeve + forward striker barrel concentrically across the bulkhead, with **Viton shaft O-ring gland `ID 6.0 × CS 1.5 mm`** inside the central `Ø6.10 mm` striker passage!).
  - **2× Avionics Sled Rail Holes (`90°, 270°` @ `r = 65.00 mm`):** `Ø6.40 mm` through-holes (matches Part 14 exact!).
  - **1× Main Parachute Forged Eye-Bolt Hole (`0°` @ `r = 48.00 mm`):** `Ø8.40 mm` hole (`M8` forged stainless eye-bolt on aft face, clearing the `Ø45 mm` CO₂ diffuser `r = 22.5 mm` by `+15 mm`!).
- **Agent Prompt (`Part 15`):**
  > Model **Part 15 (`P15_AvionicsAftBulkhead_960`)** in FreeCAD (`Z = 950.00 → 960.00 mm, OD 153.00 mm`). Model the central `Ø46 × 10 mm` Al hub insert with `Ø6.10 mm` striker shaft bore + Viton O-ring groove (`Ø9.0 × 2.0 mm` internal), `4× Ø4.30 mm` CO₂ housing bolt holes (`Ø38` BCD @ `45°+90°k`), `2× Ø6.40 mm` sled-rod holes (`r = 65.0, 90°/270°`), and `1× Ø8.40 mm` M8 recovery eye-bolt bore (`r = 48.0, 0°`) + modeled aft eye-bolt solid (`Z = 960–992 mm`). Run `CADCHECK`, save `.FCStd` + `.step`, record `MC_CO2_MOUNT (0,0,960,+Z)`, show `Isometric` + `Bottom` views.

---

### Part 16 — `P16_AvionicsSledAndElectronics`
- **Stage:** C | **Material:** G10 Sled (`1.85`) + Electronics Envelopes (`300 g` total budget) | **Station `Z`:** `764.0 – 950.0 mm` | **Dependencies:** Parts 14, 15
- **Exact Dimensions:**
  - **2× M6 Threaded Sled Rails:** `Ø6.00 mm × 216 mm` rods (`Z = 746–962 mm`) at `r = 65.00 mm` (`90°/270°`, `Y = ±65.0 mm`), clamping Parts 14 & 15 together across the `190 mm` Avionics Bay!
  - **G10 Center Sled Board:** `140.0 mm` wide (`Y = -70.0 → +70.0 mm`, `2×` edge slots riding the `M6` rails at `Y = ±65 mm`) × `172.0 mm` long (`Z = 770.0 → 942.0 mm`) × `3.0 mm` thick (`X = -1.5 → +1.5 mm`), with a **`Ø30 × 45 mm` aft center notch (`Z = 905–950 mm`)** giving clean clearance for the Phase 3 CO₂ Spring-Striker Barrel (`Part 25`) AND a **`46 × 45 mm` forward center cutout (`Z = 764–810 mm`)** giving clean clearance for the Phase 2 Bayonet Servo (`Part 20`)!
  - **Component Envelopes (`±X` faces of sled, max height `< 52 mm` each side vs `56.9 mm` bay clearance!):**
    - Primary Flight Computer (`70 × 48 × 18 mm`, `+X` side, `Z = 780–850 mm`, `70 g`).
    - Backup Redundant Altimeter (`65 × 40 × 15 mm`, `−X` side, `Z = 780–845 mm`, `60 g`).
    - `2× 2S 1500 mAh` LiPo Batteries (`70 × 35 × 18 mm` each, `+X` & `−X` sides, `Z = 855–925 mm`, `85 g` each).
    - `6 V 5 A` BEC (`45 × 25 × 10 mm`) + Rotary Arming Switch (`Z = 825 mm, 180°`, aligns with Part 02/03 port!).
- **Agent Prompt (`Part 16`):**
  > Model **Part 16 (`P16_AvionicsSledAndElectronics`)** in FreeCAD (`Z = 760 → 950 mm`): `2× M6` rails (`Y = ±65.0 mm`), `140 × 172 × 3.0 mm` G10 sled (`X = ±1.5 mm`) with forward servo clearance notch (`Z = 770–810`) and aft striker barrel notch (`Z = 905–942`), plus color-coded envelopes for Primary FC, Backup Altimeter, `2×` LiPo packs, BEC, and Rotary Switch aligned to `Z = 825 mm, 180°`. Assert every component stays strictly inside `R ≤ 74.5 mm` (`2.15 mm` clear of `153.3 mm` coupler ID!). Save `.FCStd` + `.step`, show `Isometric` + `Top` views.

#### 🛑 STAGE C GATE — Mandatory Review Before Stage D
> Assemble Stages A + B + C (`P01 – P16`) into `UVCE_Marvel_Master.FCStd`. Verify:
> 1. Zero interference (`0.00 mm³`) inside the Avionics Bay (`760–960 mm`), verifying `≥ 2.0 mm` radial clearance between electronics and G10 coupler wall AND clean visual alignment of the `Z = 825 mm` rotary arming switch port.
> 2. Show user `Isometric` + `Avionics Bay Zoom Cutaway` screenshots and **WAIT FOR USER APPROVAL** before starting the high-precision mechanisms in Stage D!

---

## 7. STAGE D — Phase 2: CAN-7-USAT Payload & Release Mechanism (`Parts 17 – 20`)
**Recommended Model & Effort:** **Gemini 4 Neon — High** *(Switch picker to Neon High here!)*

---

### Part 17 — `P17_CanSat_Payload_Envelope`
- **Stage:** D | **Material:** Reference Dummy Solid (`1.000 kg` exact) | **Station `Z`:** `315.0 – 715.0 mm` | **Dependencies:** Stage A
- **Exact Dimensions:** Cylinder `OD = 150.00 mm` (`R = 75.00 mm`), Length `400.00 mm` (`Z = 315.00` to `715.00 mm`), `1.0 mm` end chamfers. Semi-transparent Cobalt Blue `(0.15, 0.45, 0.90)` at `50%` transparency so internal clearances are unmistakable.
- **Agent Prompt (`Part 17`):**
  > Model **Part 17 (`P17_CanSat_Payload_Envelope`)** in FreeCAD (`Z = 315.00 → 715.00 mm`, `OD 150.00 mm`, `1.0 mm` edge chamfers, `50%` transparent Cobalt Blue). Verify `CADCHECK` (`Z=[315.00, 715.00]`, `R = 75.00`), save `.FCStd` + `.step`, show `Isometric` view.

---

### Part 18 — `P18_PTFE_GlideStrips_3x`
- **Stage:** D | **Material:** PTFE / Virgin Teflon (`2.20 g/cm³`) | **Target Mass:** `~33 g` (all 3 strips) | **Station `Z`:** `302.0 – 715.0 mm` | **Dependencies:** Parts 02, 17
- **Exact Dimensions:**
  - `3×` conformal arc strips at **`0°, 120°, 240°`**, Length `413.00 mm` (`Z = 302.00` to `715.00 mm` — starts `2.0 mm` aft of `300 mm` nose shoulder!), Radial thickness `1.00 mm` (`R = 77.50 → 78.50 mm`, bonded flush inside `157.00 mm` PVC ID), Arc width `12.00 mm` (`±4.4°` angular half-width), `3.0 mm × 15°` tapered lead-in ramps at BOTH ends so the CanSat can never snag!
  - **Clearance Check:** `R_inner (77.50) − R_cansat (75.00) = +2.50 mm` uniform radial clearance! Clears `305 mm` vents (`45°+90°k`) by `≥ 15°`!
- **Agent Prompt (`Part 18`):**
  > Model **Part 18 (`P18_PTFE_GlideStrips_3x`)** in FreeCAD (`3×` cylindrical-arc strips at `0°, 120°, 240°`, `Z = 302.00 → 715.00 mm`, `R = 77.50 → 78.50 mm`, width `12.00 mm`, tapered lead-ins at `Z = 302` & `715`). Verify zero clash with `P17` (`+2.50 mm` radial gap) and `P02` static vents. Save `.FCStd` + `.step`, show `Top` axial view.

---

### Part 19 — `P19_PayloadPusherPlateAndSprings`
- **Stage:** D | **Material:** Delrin/6061-T6 Plate (`~48 g`) + `3×` Music-Wire Springs (`53 g`) + `3×` Al Hard-Stops (`~25 g`) | **Station `Z`:** `716.0 – 750.0 mm` *(34.0 mm exact inside 35 mm zone!)* | **Dependencies:** Parts 14, 17, 18
- **Exact Dimensions (3 sub-solids):**
  1. **`PusherPlate_BayonetPost`:**
     - Disc: `Z = 716.00` to `722.00 mm` (`6.00 mm` thick), **`OD = 146.00 mm`** (`R = 73.00 mm` — `+4.50 mm` clear of PTFE strips!), `3×` shallow `Ø24.5 × 1.5 mm` spring pockets on aft face at `r = 46.00 mm` (`0°/120°/240°`), `3×` light-weighting pockets between spokes.
     - Central Bayonet Latch Post (machined 6061-T6 / SS bolted to center of pusher plate): `Ø16.00 mm` shaft extending aft from `Z = 722.00` to **`Z = 762.00 mm`** (`40.0 mm` total post length, passing through `Ø36 mm` bore in Part 14), terminating in **`3×` radial bayonet locking lugs** (`Z = 758.00 → 762.00 mm`, `OD = 26.00 mm`, each lug spanning `40°` arc at `0°/120°/240°` with `0.5 mm` bevels).
  2. **`BoostHardStops_3x_Al`:** `3×` solid 6061-T6 cylinders (`OD = 14.00 mm`, Length **`28.00 mm`**, `Z = 722.00` to `750.00 mm`, central `M5` tapped bore) bolted to Part 14 at **`r = 62.00 mm`** (`60°/180°/300°`). During `11.5 G` boost (`113 N`), Pusher Plate rests flush on these 3 pillars → **`0 N` boost load on bayonet latch!**
  3. **`EjectionSprings_3x_MW` (Build in `execute_code_headless`!):** `3×` ASTM A228 Music-Wire helical compression springs (`d = 1.60 mm`, `OD = 24.00 mm`, `Na = 14`, `L_solid = 25.6 mm`, **`L_comp = 28.00 mm` stowed `Z = 722.0 → 750.0 mm`**; also save deployed height parameter `L_free = 95.0 mm` for kinematic mode!) located at **`r = 46.00 mm`** (`0°/120°/240°`).
- **Agent Prompt (`Part 19`):**
  > Model **Part 19 (`P19_PayloadPusherPlateAndSprings`)** using **`freecad:execute_code_headless`** (helical springs!).
  > 1. Model `PusherPlate_BayonetPost`: `Ø146.0 × 6.0 mm` disc (`Z = 716–722`) with `3×` aft spring pockets (`r=46, 0°/120°/240°`) + central `Ø16.0 mm` post (`Z = 722–762`) with `3×` bayonet lugs (`OD 26.0, Z = 758–762, 40°` arc @ `0°/120°/240°`).
  > 2. Model `BoostHardStops_3x_Al`: `3× Ø14.0 × 28.0 mm` cylinders (`Z = 722–750`) at `r = 62.0 mm` (`60°/180°/300°`).
  > 3. Model `EjectionSprings_3x_MW`: `3×` true helical sweeps (`d = 1.60, OD = 24.0, Na = 14, H = 28.0 mm`, `Z = 722–750`) at `r = 46.0 mm` (`0°/120°/240°`).
  > 4. Assert: total stowed stack `Z = 716.0 → 750.0 mm` (`34.0 mm ≤ 35.0 mm`), gap between springs & hard-stops `= 36.75 mm`, zero clash with `P14`, `P17`, `P18`. Reload in GUI, capture `Isometric`, `Right`, and `Top` views.

---

### Part 20 — `P20_BayonetCamRingAndServo`
- **Stage:** D | **Material:** 6061-T6 Al Cam-Ring + PTFE Washer + DS3218MG Servo (`~85 g` total) | **Station `Z`:** `758.0 – 808.0 mm` | **Dependencies:** Parts 14, 16, 19
- **Exact Dimensions:**
  1. **`BayonetCamRing_Al`:** Rotating annular ring seated inside Part 14's aft recess (`Z = 758.00` to `764.00 mm`, `6.00 mm` thick), `OD = 45.40 mm` (rotates inside `Ø46.0 mm` pocket on `1.0 mm` PTFE thrust washer), `ID = 17.00 mm` with **`3×` internal `46°`-wide keyhole cutouts (`OD 27.00 mm` radial slots at `60°/180°/300°` when LOCKED!)** so in Locked `0°` state the `0°/120°/240°` bayonet lugs bear squarely against `5.0 mm` wide solid cam tabs (`83 N` preload), and rotating the ring **`60°`** aligns all 3 cutouts with the lugs for instant friction-free release! Includes an external crank arm (`r = 28.0 mm` pin).
  2. **`CamRetainerRing_Al`:** `Ø58.0 OD / Ø34.0 ID × 2.0 mm` keeper plate bolted to aft face of Part 14 (`Z = 764–766 mm`) keeping the rotating cam-ring captive axially.
  3. **`Servo_DS3218MG_P2`:** Standard `40.0 × 20.0 × 40.5 mm` DS3218MG servo envelope + aluminum L-bracket mounted on forward end of Avionics Bay (`Z = 768–808 mm`, offset cleanly inside Part 16's forward notch), linked to the cam-ring crank pin via a `Ø2.5 mm` stainless pushrod (`2.3 kg·cm` required vs `20 kg·cm` servo → `SF = 8.7×`!).
- **Agent Prompt (`Part 20`):**
  > Model **Part 20 (`P20_BayonetCamRingAndServo`)** in FreeCAD (`Z = 758–808 mm`): rotating `6061-T6` 3-lug bayonet cam-ring (`OD 45.4, ID 17.0, 3× 46°` keyhole slots to `OD 27.0`), `1.0 mm` PTFE thrust washer, `2.0 mm` retainer keeper ring, and `DS3218MG` servo (`40×20×40.5 mm`) + crank pushrod. Parameterize `CAM_ANGLE_DEG` (`0.0 = LOCKED`, `60.0 = UNLOCKED`) and verify BOTH states! In `LOCKED (0°)` verify positive lug overlap (`≥ 4.5 mm` radial); in `UNLOCKED (60°)` verify `≥ 0.5 mm` radial clearance all around lugs so Part 19 pulls straight forward (`-Z`) with zero collision! Save `.FCStd` + `.step`, show `Bottom` (cam locked vs unlocked close-up) + `Isometric` views.

#### 🛑 STAGE D GATE — Mandatory Review Before Stage E
> Assemble Stages A–D (`P01 – P20`) into `UVCE_Marvel_Master.FCStd`. Verify:
> 1. Zero clashes (`0.00 mm³`) across the entire Payload Bay (`Z = 250–810 mm`).
> 2. Visual proof of `2.50 mm` CanSat-to-PTFE radial gap, `34.0 mm` stowed mechanism inside `35.0 mm` aft zone, `3×` boost hard-stops contacting pusher plate, and Cam-Ring lock/unlock clearance.
> 3. Show user `Payload Bay Cutaway` + `Axial View @ Z=740 mm` screenshots and **WAIT FOR USER APPROVAL** before Stage E!

---

## 8. STAGE E — Phase 1: Nose Cone Ejection Mechanism (`Parts 21 – 23`)
**Recommended Model & Effort:** **Gemini 4 Neon — High**

---

### Part 21 — `P21_NoseBallastAndDragChute`
- **Stage:** E | **Material:** Potted Lead+Epoxy (`7.26 g/cm³`, `380 g`) + Ripstop Chute Envelope (`45.2 g`) | **Station `Z`:** `30.0 – 185.0 mm` | **Dependencies:** Part 04
- **Exact Dimensions:**
  1. **`NoseBallast_380g`:** Conformal ogive tip pour (`Z = 30.00` to `77.00 mm`, matching Part 04's inner ogive wall `r_in(z) − 0.2 mm` — check exact volume `~52.3 cm³` at `7.26 g/cm³` = `380 g`; adjust `Z_aft` within `62–77 mm` so solid volume × `7.26` = exact `380.0 g`!). Include `1×` embedded `M5` stainless anchor stud protruding aft at `Z = 75 mm` to retain ballast mechanically.
  2. **`NoseDragChute_800mm_Pack`:** Semi-transparent orange reference cylinder (`OD = 76.00 mm`, `Z = 105.00` to `185.00 mm`, `80 mm` long) + `0°` Kevlar tether line path to `Z = 258 mm` anchor on Upper PVC Tube.
- **Agent Prompt (`Part 21`):**
  > Model **Part 21 (`P21_NoseBallastAndDragChute`)** in FreeCAD: (a) conformal revolved nose ballast solid inside Part 04's inner ogive wall starting at `Z = 30.0 mm`, solving `Z_end` analytically in Python so `Volume_cm3 * 7.26 = 380.0 ± 2.0 g`; (b) semi-transparent `Ø76 × 80 mm` reference pack for the `800 mm` Nose Drag Chute (`Z = 105–185 mm`). Assert `0.00 mm³` clash with `P04`. Save `.FCStd` + `.step`, show `Isometric` cutaway inside `P04`.

---

### Part 22 — `P22_NoseRimSpringPack`
- **Stage:** E | **Material:** 6061-T6 Al Carrier & Guide Tubes + `3×` MW Springs (`34.5 g`) + Delrin L-Feet | **Station `Z`:** `215.0 – 250.0 mm` | **Dependencies:** Parts 02, 04
- **Exact Dimensions:**
  1. **`NoseBaseCarrierRing_Al`:** Lightweight `6.0 mm` thick 6061-T6 spider bulkhead bonded inside Nose Cone at **`Z = 209.00` to `215.00 mm`** (`OD = 157.80 mm` matching `r_in(215) = 79.03 mm` with `0.13 mm` epoxy gap!), featuring a large central pass-through & servo mounting bridge across `Y` axis.
  2. **`SpringGuideTubes_3x_Al` (`0°, 120°, 240°` @ `r = 62.00 mm`):** `3×` thin-wall aluminum guide tubes (`OD 20.0 / ID 18.6 mm`, `Z = 215.00` to `248.00 mm`, `33.0 mm` long — `r_max = 72.0 mm`, clearing `r_in(215) = 79.03 mm` by `+7.03 mm`!).
  3. **`NoseEjectionSprings_3x_MW` (Build in `execute_code_headless`!):** `3×` ASTM A228 Music-Wire helical springs (`d = 1.50 mm`, `OD = 18.00 mm`, `Na = 14`, `L_solid = 24.0 mm`, `L_comp = 35.0 mm` stowed `Z = 215.0 → 250.0 mm`, `L_free = 85.0 mm`, `50 mm` stroke, `119.7 N` total, `2.99 J`, `SF = 1.67×`). Note: make `120°/240°` springs preloaded `3 mm` deeper than `0°` spring (via `3 mm` Delrin spacer shim) to deliver the intentional **`18°` pitch kick toward the `0°` tether**!
  4. **`RimPushFeet_3x_Delrin`:** `3×` captive L-shaped Delrin plunger shoes (`Ø17.5 mm` stem sliding inside guide tube + `5.5 mm wide × 4.0 mm` radial toe reaching outward from `r = 62` to **`r = 81.5 mm`** through Part 04's 3 base notches) bearing flat onto the `4.00 mm` PVC end-face at **`Z = 250.00 mm`**! Once launched, the entire spring + plunger assembly leaves WITH the nose cone → **100% unobstructed `157.0 mm` CanSat bore!**
- **Agent Prompt (`Part 22`):**
  > Model **Part 22 (`P22_NoseRimSpringPack`)** using **`freecad:execute_code_headless`** (helical springs!). Model the `Z = 209–215 mm` Al spider carrier (`OD 157.8`), `3×` Al guide tubes (`r = 62.0, OD 20/ID 18.6, Z = 215–248`), `3×` helical springs (`d = 1.50, OD = 18.0, Na = 14, H = 35.0 mm`), and `3×` L-shaped Delrin push-feet reaching out to `r = 81.5 mm` resting flush on `Z = 250.00 mm` (`Upper PVC` rim). Assert `+7.0 mm` clearance to `P04` inner ogive at `Z = 215` and `0.00 mm` protrusion inside `157.0 mm` bore aft of `Z = 250` once nose departs. Reload in GUI, capture `Isometric` + `Bottom` views.

---

### Part 23 — `P23_NoseServoBellcrankLatch`
- **Stage:** E | **Material:** DS3218MG Servo (`60 g`) + 6061-T6 Bellcrank + `2× Ø4 mm` SS304 Pins + PTFE-Bronze Bushings (`~110 g` w/ Part 22) | **Station `Z`:** `215.0 – 285.0 mm` | **Dependencies:** Parts 02, 04, 22
- **Exact Dimensions:**
  1. **`Servo_DS3218MG_P1`:** Mounted centrally on aft face of Part 22's spider bridge (`Z = 215.0` to `256.0 mm`, `40 × 20 × 40.5 mm`, servo output spline on `+Z` centerline `(0, 0, 275.0)` — wait: orient servo horizontal along `X` so shaft faces `+Z` at `(0, 0, 260)` with a double-ended **`24 mm` (`±12 mm` radius) Al bellcrank horn** sitting right in the **`Z = 275.0 mm`** plane!).
  2. **`LatchPinGuides_2x_Bronze` (`90°, 270°` @ `Z = 275.0 mm`):** `2×` flanged PTFE-lined bronze bushings (`OD 10.0 / ID 4.05 mm`, `18 mm` long from `r = 58.2 → 76.2 mm`) bonded inside the `50 mm` nose shoulder wall.
  3. **`LatchPins_2x_SS304` (`90°, 270°` @ `Z = 275.0 mm`):** `2× Ø4.00 mm × 26.0 mm` stainless steel pins with `30°` tapered tips.
     - **LOCKED (`0°` horn):** Pin tips sit at **`r = 82.00 mm`** (fully engaging BOTH `2.0 mm` nose shoulder AND `4.0 mm` PVC tube wall!).
     - **RETRACTED (`65°` horn):** Dual pushrods pull both pins inward by `11.0 mm` to **`r = 71.00 mm`** (completely clear of `78.50 mm` PVC ID by `7.50 mm`!).
  4. **Clearance Check vs CanSat:** Entire servo + bellcrank assembly sits at `Z ≤ 288.0 mm`, leaving **`+27.0 mm` axial clearance** ahead of `CAN-7-USAT` (`Z = 315.0 mm`)!
- **Agent Prompt (`Part 23`):**
  > Model **Part 23 (`P23_NoseServoBellcrankLatch`)** in FreeCAD (`Z = 215–288 mm`): central `DS3218MG` servo mounted on Part 22's spider bridge, `±12 mm` double-ended Al bellcrank at `Z = 275.0 mm`, `2×` stainless pushrods, `2×` PTFE-bronze guide bushings (`r = 58.2 → 76.2 mm` at `90°/270°`), and `2× Ø4.00 mm` SS304 pins parameterized by `LATCH_STATE` (`LOCKED` tip @ `r = 82.0 mm`, `RETRACTED` tip @ `r = 71.0 mm`). Verify `≥ 25 mm` axial gap ahead of `P17` CanSat (`Z = 315 mm`) and exact concentric alignment of pins with `P02` & `P04` holes at `Z = 275.0 mm`. Save `.FCStd` + `.step`, show `Bottom` (`Z = 275` pin plane) + `Isometric` views.

#### 🛑 STAGE E GATE — Mandatory Review Before Stage F
> Assemble Stages A–E (`P01 – P23`) into `UVCE_Marvel_Master.FCStd`. Verify:
> 1. Zero clashes (`0.00 mm³`) inside Nose Cone (`Z = 0–315 mm`).
> 2. Visual proof of: `380 g` ballast clearance, `800 mm` drag chute envelope clearance, `3×` rim-foot seating on `Z = 250 mm` PVC wall, `2× Ø4 mm` pins engaging `P02+P04` at `Z = 275 mm`, and `27 mm` axial clearance to `CAN-7-USAT`.
> 3. Show user `Nose Cone Half-Section Cutaway` + `Pin Plane Top View` screenshots and **WAIT FOR USER APPROVAL** before Stage F!

---

## 9. STAGE F — Phase 3: `12 g` CO₂ Spring-Striker & Full Rocket Verification (`Parts 24 – 28`)
**Recommended Model & Effort:** **Gemini 4 Neon — High** *(Parts 24–27)* → **Gemini 4 Neon — High / XHigh** *(Part 28 Master Verification)*

---

### Part 24 — `P24_CO2_CartridgeSleeve_Al`
- **Stage:** F | **Material:** 6061-T6 Al Barrel (`~55 g`) + `12 g` CO₂ Steel Cartridge Solid (`42 g`) + Viton Seal | **Station `Z`:** `960.0 – 1055.0 mm` | **Dependencies:** Part 15
- **Exact Dimensions:**
  1. **`CO2_HousingSleeve_Al`:** CNC 6061-T6 barrel mounted concentrically on aft face of Part 15 (`Z = 960.00` to `1055.00 mm`, `95.00 mm` long):
     - Forward mounting flange (`Z = 960–966 mm`, `OD 46.0 mm`, `4× Ø4.30 mm` holes on `Ø38.0 mm` BCD @ `45°+90°k`, matching Part 15 exact!).
     - Main barrel (`Z = 966–1048 mm`, `OD = 28.00 mm`, `ID = 19.20 mm` for `12 g` cartridge), with **`4× Ø5.0 mm` gas outlet ports** drilled radially at **`Z = 969.0 mm`** (right into the diffuser plenum!).
     - Internal **Viton Neck Face O-Ring Seat** at `Z = 968.0 mm` (`ID 8.0 × CS 2.0 mm` groove sealing against the `Ø8.0 mm` cartridge neck face!).
     - Rear Clamping Screw-Cap (`Z = 1043–1055 mm`, `OD = 28.0 mm`, `M22×1.5` internal thread modeled as mating cylindrical lip + knurled/hex `17 mm` rear flats) pressing the `12 g` cartridge forward against the Viton face seal!
  2. **`CO2_Cartridge_12g_Ref`:** Verified industrial `12 g` unthreaded steel cylinder (**`OD = 18.40 mm`** (`18.2–18.5 mm` spec), Length **`83.00 mm`**, tapered neck **`Ø7.25 mm × 5.0 mm`** long with `0.40 mm` flat steel puncture cap seated at **`Z = 968.00 mm`**, rounded resistance-welded base at `Z = 1051.00 mm`).
- **Agent Prompt (`Part 24`):**
  > Model **Part 24 (`P24_CO2_CartridgeSleeve_Al`)** in FreeCAD (`Z = 960.00 → 1055.00 mm`): 6061-T6 sleeve with `Ø46 × 6 mm` mounting flange (`4× Ø4.30 mm` on `Ø38` BCD @ `45°+90°k`), `Ø28/19.2 mm` barrel, `4× Ø5.0 mm` radial vent ports at `Z = 969.0 mm`, Viton face O-ring (`ID 8, CS 2.0` at `Z = 968`), rear clamping cap (`Z = 1043–1055`), and reference `12 g` CO₂ cartridge (`Ø18.6 × 83 mm`, cap face at `Z = 968.0 mm`). Verify `CADCHECK` (`Al sleeve ≈ 55 g`), save `.FCStd` + `.step`, show `Isometric` + `Half-Section` views.

---

### Part 25 — `P25_CO2_SpringStrikerAndSear`
- **Stage:** F | **Material:** EN8/SS420 Striker + `270 N` Die Spring + Al Barrel + MG996R Servo (`~90 g` total) | **Station `Z`:** `905.0 – 970.0 mm` | **Dependencies:** Parts 15, 16, 24
- **Exact Dimensions:**
  1. **`StrikerBarrel_Al`:** Bolted to forward (Avionics-side) face of Part 15 (`Z = 905.00` to `950.00 mm`, `OD = 24.00 / ID = 16.50 mm`, mounting flange `Ø46 × 5 mm` at `Z = 945–950 mm` using the SAME `4× M4` through-bolts on `Ø38` BCD as Part 24!). Contains:
     - Transverse **Sear Pin Slot** (`Ø4.20 mm` perpendicular bore along `X` at **`Z = 928.0 mm`**).
     - **Remove-Before-Flight (RBF) Safety Lock-Pin Bore** (`Ø5.20 mm` along `135°` azimuth at **`Z = 935.0 mm`** — lines up straight with the `Ø8.0 mm` RBF access port in `P01` and `P03`!).
  2. **`HollowBevelStriker_SS420`:** Hardened steel firing pin (`45 g`):
     - Body `Ø15.8 × 28.0 mm` sliding in barrel (with `Ø4.2 mm` sear notch & `Ø5.2 mm` RBF safety hole) + `Ø6.00 mm` precision ground shaft passing through Part 15's Viton shaft O-ring (`Z = 950–965 mm`) + **`Ø2.50 mm` hollow `30°`-bevel piercing needle (`Ø1.50 mm` center bore + `2× Ø1.50 mm` radial cross-vent ports at `Z = 967 mm`)**!
     - **Parameter `STRIKER_STATE`:** `COCKED` → needle tip at `Z = 964.5 mm` (`3.5 mm` clear of CO₂ cap at `968.0 mm`); `FIRED` → needle tip at `Z = 971.0 mm` (`3.0 mm` clean penetration through `0.40 mm` steel cap, cross-vent ports aligned with Part 24's `Z = 969 mm` vent plenum!).
  3. **`StrikerSpring_270N` (Build in `execute_code_headless`!):** Heavy die spring (`d = 2.4 mm`, `OD = 15.8 mm`, `L_comp = 16 mm` cocked at `Z = 907–923 mm`, `15 mm` stroke, `270 N` preload, `2.0 J`).
  4. **`SearServo_MG996R_P3`:** Standard `40.7 × 19.7 × 42.9 mm` MG996R servo mounted adjacent to barrel inside Avionics Bay (`+X` side, `Z = 900–945 mm`, clearing LiPo packs & sled!), pulling the `Ø4.0 mm` hardened sear pin via a `10 mm` crank (`4.1 kg·cm` req vs `11 kg·cm` servo → `SF = 2.7×`!).
- **Agent Prompt (`Part 25`):**
  > Model **Part 25 (`P25_CO2_SpringStrikerAndSear`)** using **`freecad:execute_code_headless`** (striker spring!). Model the forward `Ø24 × 45 mm` Al striker barrel (`Z = 905–950 mm`), `270 N` die spring, hardened `SS420` striker with **`Ø2.50 mm` hollow `30°`-bevel needle (`Ø1.50 mm` inner bore + `2× Ø1.50 mm` cross-vents)**, `Ø4.0 mm` sear pin + `MG996R` servo, and `Ø5.0 mm` RBF pin aligned to `135°, Z = 935.0 mm`. Parameterize `STRIKER_STATE` (`COCKED` tip `Z = 964.5` vs `FIRED` tip `Z = 971.0`) and verify: (a) needle penetrates CO₂ cap `3.0 mm` in `FIRED` state, (b) zero clash with `P16` sled/batteries, (c) RBF pin extends straight through `P01/P03` `135°` port! Reload in GUI, capture `Isometric` + `Striker Cutaway` views.

---

### Part 26 — `P26_CO2_ThermalDiffuserCan_Al`
- **Stage:** F | **Material:** 6061-T6 Al (`45 g`) + Stainless Steel Wool Mesh (`15 g` = **`60 g` thermal mass**) | **Station `Z`:** `960.0 – 1030.0 mm` | **Dependencies:** Parts 15, 24
- **Exact Dimensions:**
  - Perforated cylindrical can slipping concentrically around Part 24 (`Z = 960.00` to `1030.00 mm`, `70.00 mm` long): **`OD = 45.00 mm`**, `ID = 41.00 mm` (`2.00 mm` wall), aft end-cap with `Ø28.4 mm` snug clearance bore around Part 24's CO₂ sleeve, forward retention flange (`Ø54.0 × 2.0 mm` or bayoneted onto Part 24's `Ø46 mm` flange).
  - **`24× Ø4.00 mm` Radial Diffuser Ports:** 3 staggered rows of `8` holes at `Z = 985, 1002, 1018 mm` (forcing `−78 °C` flash gas through `15 g` of packed stainless steel wool in the `28→41 mm` annular chamber before exiting gently at `−18 °C` — keeping `4 mm` PVC wall `> +18 °C`!).
  - Clears `M8` Recovery Eye-Bolt (`r = 48.0 mm, 0°` on Part 15) by **`+15.5 mm`** radially!
- **Agent Prompt (`Part 26`):**
  > Model **Part 26 (`P26_CO2_ThermalDiffuserCan_Al`)** in FreeCAD (`Z = 960.00 → 1030.00 mm`, `OD 45.00 / ID 41.00 mm`, aft ring cap `ID 28.4 mm`, `24× Ø4.00 mm` staggered radial vent holes at `Z = 985, 1002, 1018 mm`, plus semi-transparent annular stainless-wool fill zone `R = 14.5 → 20.5 mm`). Verify `CADCHECK` (`Al shell ≈ 45 g`) and `≥ 15 mm` radial clearance to Part 15's recovery eye-bolt. Save `.FCStd` + `.step`, show `Isometric` + `Front` cutaway views.

---

### Part 27 — `P27_RecoveryBay_ChuteAndPins`
- **Stage:** F | **Material:** Reference Envelopes (`332 g` Chute + `80 g` Shock Cord) + `4× M3` Nylon 6/6 Pins | **Station `Z`:** `875.0` & `1070.0 – 1318.0 mm` | **Dependencies:** Parts 01, 03, 11, 24, 26
- **Exact Dimensions:**
  1. **`MainParachute_2400mm_Pack`:** Semi-transparent orange cylinder (`OD = 130.00 mm`, `Z = 1070.00` to `1250.00 mm`, `180.0 mm` long — **`+15.0 mm` aft clearance** behind `1055 mm` CO₂ sleeve tip!).
  2. **`ShockCord_5m_Pack`:** Semi-transparent yellow cylinder (`OD = 110.00 mm`, `Z = 1250.00` to `1318.00 mm`, `68.0 mm` long — **`+4.0 mm` forward clearance** ahead of `1322 mm` Forward Thrust Bulkhead!).
  3. **`ShearPins_4xM3_Nylon` (`0°, 90°, 180°, 270°` @ `Z = 875.00 mm`):** `4×` flush-head `M3 × 10 mm` Nylon 6/6 screws bridging `P01` Lower PVC Tube (`R = 78.5–82.5`) and `P03` G10 Coupler (`R = 76.65–78.25`).
- **Agent Prompt (`Part 27`):**
  > Model **Part 27 (`P27_RecoveryBay_ChuteAndPins`)** in FreeCAD: semi-transparent `MainParachute_2400mm_Pack` (`Ø130 × 180, Z = 1070–1250`), `ShockCord_5m_Pack` (`Ø110 × 68, Z = 1250–1318`), and `4× M3` Nylon 6/6 shear pins at `Z = 875.0 mm` (`0°/90°/180°/270°`). Assert `+15.0 mm` gap to `P24`, `+4.0 mm` gap to `P11`, and exact concentric fit of shear pins in `P01 & P03`. Save `.FCStd` + `.step`, show `Isometric` cutaway.

---

### Part 28 — `P28_MasterRocketAssembly_Verifier` *(FINAL FULL-VEHICLE AUDIT & KINEMATIC VERIFICATION)*
- **Stage:** F | **Recommended Model & Effort:** **Gemini 4 Neon — High / XHigh** | **Dependencies:** Parts `01 – 27`
- **Deliverables:**
  1. **Master FreeCAD Assembly (`cad/freecad/assemblies/UVCE_Marvel_Master.FCStd`)** + complete export (`UVCE_Marvel_Master_Rev2.2.step`).
  2. **Automated 28-Part Pairwise Interference Audit** (run via `freecad:execute_code_headless` across all `378` part pairs; list every pair with `common().Volume > 0.5 mm³` — target **`0` unintended clashes**!).
  3. **Full Vehicle Mass & CG Cross-Check vs OpenRocket Rev 2.2:** Sum CAD volumes × densities + fixed reference masses (`CAN-7-USAT 1.0 kg`, `Motor 3.0 kg`, `Avionics 0.30 kg`, `Chutes 0.457 kg`) and verify CAD Launch Mass (`~14.07 kg ± 3%`) and CAD CG (`~1128 mm ± 15 mm`).
  4. **3 Kinematic Verification Snapshots (`get_view`):**
     - **Config 1 (`Stowed Boost`):** Complete `1656 mm` rocket closed + full-length longitudinal half-section cutaway (`Y = 0` plane).
     - **Config 2 (`Phase 1 + Phase 2 Deployed`):** Nose Cone translated `−180 mm` & tilted `18°` toward `+X (0°)` tether, `CAN-7-USAT` translated `−520 mm` out of `157 mm` open bore, Phase 2 springs extended to `L_free = 95 mm`!
     - **Config 3 (`Phase 3 Separated`):** Lower Body Tube (`P01 + Stage B`) translated `+180 mm` aft exposing `110 mm` G10 Coupler, CO₂ striker in `FIRED` state, and Main Parachute clearing bay!
- **Agent Prompt (`Part 28`):**
  > Assemble ALL 27 parts (`P01 – P27`) into `cad/freecad/assemblies/UVCE_Marvel_Master.FCStd` using **`freecad:execute_code_headless`** for the `378`-pair OCCT `common()` clash matrix and full mass/CG summation table, then reload in FreeCAD GUI.
  > 1. Print the complete **28-Part Mass, Volume, CG, and Zero-Clash Verification Table** and compare total CAD mass & CG directly against `IN-SPACe_2027_UVCE_Marvel.ork` (`14.07 kg`, `CG 1128 mm`).
  > 2. Export full-vehicle STEP (`cad/freecad/assemblies/UVCE_Marvel_Master_Rev2.2.step`).
  > 3. Generate and present **4 final review views** to the user: (a) Full Rocket Isometric (`Stowed`), (b) Full Longitudinal Half-Section Cutaway (`0 → 1656 mm`), (c) `Phase 1 + Phase 2 Deployed` kinematic snapshot, and (d) `Phase 3 Separated` kinematic snapshot.
  > 4. **STOP FOR FINAL FREECAD SIGN-OFF** before starting **Phase II (Onshape Migration via ShapeForge)**.

---

## 10. Phase II Preview — One-Command Onshape Migration (After Stage F Sign-Off)

Once all 28 parts pass FreeCAD verification & visual sign-off, migrate seamlessly into Onshape with full parametric history via **ShapeForge** (`/Users/jagathsrujan/Documents/shapeforge/src/cli.mjs`):
```bash
CLI=/Users/jagathsrujan/Documents/shapeforge/src/cli.mjs
node "$CLI" assembly init ./CAD-UVCE-Marvel-Onshape --name uvce-marvel-2027
# Add parts P01 (grounded) through P27 as modular Feature Studios using each part's PARAMS + MC_* table
# Mate downstream with FASTENED (structural), SLIDER (nose shoulder, CanSat, coupler), REVOLUTE (bayonet cam-ring)
# Delegate Onshape browser injection strictly to the `browser` subagent with Model: "flash" (Gemini 4 Hydrogen)
```
*(Reminder: Onshape Terms of Use Section 4 restrict unauthorized automated access, and Onshape Free accounts are non-commercial with public documents.)*


---

## 11. New-Chat Stage Launch Prompts (Copy-Paste One Per Fresh Chat)

> **Important:** Each prompt below explicitly instructs the new chat to use the **FreeCAD MCP** for Phase I (overriding the global ShapeForge-first default until Phase II Onshape migration), loads the exact playbook sections, enforces one-part-at-a-time modeling with visual inspection, and halts at the Stage Gate.

### Chat 1 — Stage A Launch Prompt (`Parts 01 – 04`: Primary Airframe & Datums)
- **Set Model Picker To:** **Gemini 4 Carbon** | **Effort:** **Medium**

```text
This is a fresh CAD session for Phase I (FreeCAD) of the UVCE Marvel IN-SPACe 2027 model rocket.
EXPLICIT TOOL OVERRIDE: Use the FreeCAD MCP (`freecad:*` tools) for this session — do NOT switch to ShapeForge/Onshape yet (we will migrate to Onshape in Phase II after FreeCAD sign-off).

Read `/Users/jagathsrujan/Documents/internal model rocketry comepetetion 2027 uvce/CAD_Master_Playbook_FreeCAD_and_Onshape.md` Sections 1, 2, 3, and 4 (Stage A: Parts 01–04) completely before calling any FreeCAD tool.

Execution rules:
1. Follow ALL 13 Global Rules in Section 2 verbatim — including Rule 13 (check Section 12 COTS original dimensions, inspect local `cad/references/` images via `read_file`, and run `search_web` with the Section 12 query whenever modeling COTS hardware) — and (Origin Z=0 at nose tip, +Z aft, `PARAMS` scripts saved in `cad/freecad/scripts/`, `.FCStd` in `cad/freecad/parts/`, `.step` in `cad/freecad/step/`, mandatory `CADCHECK` stdout assertions, and `freecad:execute_code_headless` for Part 04 curved ogive shell).
2. Model ONE part at a time in exact order: Part 01 (`P01_LowerBodyTube_PVC`) → Part 02 (`P02_UpperBodyTube_PVC`) → Part 03 (`P03_AvionicsCoupler_G10`) → Part 04 (`P04_NoseCone_Fiberglass`).
3. After EACH part, show me the `CADCHECK` table + 2 `freecad:get_view` screenshots and wait for my "next" before building the next part.
4. After Part 04, execute the STAGE A GATE: assemble Parts 01–04 into `cad/freecad/assemblies/UVCE_Marvel_Master.FCStd`, run pairwise `common().Volume` clash checks (must be 0.00 mm³), show Isometric + Front half-section cutaway screenshots, and STOP for Stage A approval.

Start now with Part 01 (`P01_LowerBodyTube_PVC`) only.
```

---

### Chat 2 — Stage B Launch Prompt (`Parts 05 – 13`: Propulsion Thrust Cage, Airfoil Fins & Rail Buttons)
- **Set Model Picker To:** **Gemini 4 Carbon** | **Effort:** **High**

```text
This is a fresh CAD session for Phase I (FreeCAD) — STAGE B of the UVCE Marvel IN-SPACe 2027 model rocket (Stage A Parts 01–04 are already completed and approved).
EXPLICIT TOOL OVERRIDE: Use the FreeCAD MCP (`freecad:*` tools) for this session — do NOT switch to ShapeForge/Onshape yet.

Read `/Users/jagathsrujan/Documents/internal model rocketry comepetetion 2027 uvce/CAD_Master_Playbook_FreeCAD_and_Onshape.md` Sections 2, 3, and 5 (Stage B: Parts 05–13) completely before calling any FreeCAD tool. Verify that `cad/freecad/parts/P01..P04.FCStd` and `cad/freecad/assemblies/UVCE_Marvel_Master.FCStd` exist first.

Execution rules:
1. Follow ALL 13 Global Rules in Section 2 verbatim — including Rule 13 (check Section 12 COTS original dimensions, inspect local `cad/references/` images via `read_file`, and run `search_web` with the Section 12 query whenever modeling COTS hardware) — and (Rev 2.2 locked fin geometry: 190/85/260/105 mm, 4 mm Al airfoil, 172 mm TTW tab flush at Z=1460–1632 mm, Middle Ring at Z=1454–1460 mm, L-angles 160 mm at Z=1466–1626 mm, zero intrusion inside ID=94 mm motor bore).
2. Use `freecad:execute_code_headless` for Part 12 airfoil lofting & full-stage pairwise clash verification.
3. Model ONE part at a time in exact order: Part 05 → Part 06 → Part 07 → Part 08 → Part 09 → Part 10 → Part 11 → Part 12 → Part 13.
4. After EACH part, show me the `CADCHECK` output + 2 `freecad:get_view` screenshots and wait for my "next".
5. After Part 13, execute the STAGE B GATE: integrate Parts 05–13 into `cad/freecad/assemblies/UVCE_Marvel_Master.FCStd`, run full pairwise `common().Volume` clash check across Parts 01–13 (0.00 mm³ unintended clash), run optional `freecad:run_fem_analysis` on `P06_AftThrustLipFlange_Al` at 3,522 N, show Isometric + Bottom + Fin-Can Cutaway screenshots, and STOP for Stage B approval.

Start now with Part 05 (`P05_MotorMountTube_FG`) only.
```

---

### Chat 3 — Stage C Launch Prompt (`Parts 14 – 16`: Avionics Bulkheads & Dual-Redundant Sled)
- **Set Model Picker To:** **Gemini 4 Carbon** | **Effort:** **Medium**

```text
This is a fresh CAD session for Phase I (FreeCAD) — STAGE C of the UVCE Marvel IN-SPACe 2027 model rocket (Stages A & B Parts 01–13 are already completed and approved).
EXPLICIT TOOL OVERRIDE: Use the FreeCAD MCP (`freecad:*` tools) for this session — do NOT switch to ShapeForge/Onshape yet.

Read `/Users/jagathsrujan/Documents/internal model rocketry comepetetion 2027 uvce/CAD_Master_Playbook_FreeCAD_and_Onshape.md` Sections 2, 3, and 6 (Stage C: Parts 14–16) completely before calling any FreeCAD tool. Confirm `cad/freecad/assemblies/UVCE_Marvel_Master.FCStd` contains Parts 01–13.

Execution rules:
1. Follow ALL 13 Global Rules in Section 2 verbatim — including Rule 13 (check Section 12 COTS original dimensions, inspect local `cad/references/` images via `read_file`, and run `search_web` with the Section 12 query whenever modeling COTS hardware) — and (Payload Aft Bulkhead 750 with Ø36 mm Phase 2 bayonet bore & aft cam pocket; Avionics Aft Bulkhead 960 with central CO₂ boss, Viton shaft O-ring groove & M8 recovery eye-bolt; G10 Center Sled with forward servo & aft striker notches clearing ID=153.3 mm coupler wall by ≥2.0 mm).
2. Model ONE part at a time in exact order: Part 14 (`P14_PayloadAftBulkhead_750`) → Part 15 (`P15_AvionicsAftBulkhead_960`) → Part 16 (`P16_AvionicsSledAndElectronics`).
3. After EACH part, show me the `CADCHECK` output + 2 `freecad:get_view` screenshots and wait for my "next".
4. After Part 16, execute the STAGE C GATE: integrate Parts 14–16 into `UVCE_Marvel_Master.FCStd`, run pairwise clash check across Parts 01–16, verify alignment of the Z=825 mm arming switch port, show Isometric + Avionics Bay Zoom Cutaway screenshots, and STOP for Stage C approval.

Start now with Part 14 (`P14_PayloadAftBulkhead_750`) only.
```

---

### Chat 4 — Stage D Launch Prompt (`Parts 17 – 20`: Phase 2 CAN-7-USAT Bayonet Cam-Ring & Helical Springs)
- **Set Model Picker To:** **Gemini 4 Neon** | **Effort:** **High**

```text
This is a fresh CAD session for Phase I (FreeCAD) — STAGE D (High-Precision Mechanism #1: Phase 2 CAN-7-USAT Payload Release) of the UVCE Marvel IN-SPACe 2027 model rocket (Stages A–C Parts 01–16 are already completed and approved).
EXPLICIT TOOL OVERRIDE: Use the FreeCAD MCP (`freecad:*` tools) for this session — do NOT switch to ShapeForge/Onshape yet.

Read `/Users/jagathsrujan/Documents/internal model rocketry comepetetion 2027 uvce/CAD_Master_Playbook_FreeCAD_and_Onshape.md` Sections 2, 3, and 7 (Stage D: Parts 17–20) completely before calling any FreeCAD tool.

Execution rules:
1. Follow ALL 13 Global Rules in Section 2 verbatim — including Rule 13 (check Section 12 COTS original dimensions, inspect local `cad/references/` images via `read_file`, and run `search_web` with the Section 12 query whenever modeling COTS hardware) — and. Pay strict attention to tight clearances: CAN-7-USAT OD 150.0 mm inside 157.0 mm PVC with 3× 1.0 mm PTFE strips (+2.50 mm radial gap), Pusher Plate OD 146.0 mm, stowed stack Z=716.0–750.0 mm (34.0 mm ≤ 35.0 mm aft zone, zero avionics bay intrusion), 3× Al boost hard-stops at r=62 mm carrying 113 N boost load, and 3-lug bayonet cam-ring verified in BOTH LOCKED (0°) and UNLOCKED (60°) states!
2. Use `freecad:execute_code_headless` for Part 19 helical springs (`d=1.60, OD=24.0, Na=14, L_comp=28.0 mm`).
3. Model ONE part at a time in exact order: Part 17 → Part 18 → Part 19 → Part 20.
4. After EACH part, show me the `CADCHECK` output + 2 `freecad:get_view` screenshots and wait for my "next".
5. After Part 20, execute the STAGE D GATE: integrate Parts 17–20 into `UVCE_Marvel_Master.FCStd`, run pairwise clash check across Parts 01–20, show Payload Bay Cutaway + Axial View @ Z=740 mm + Cam Locked/Unlocked views, and STOP for Stage D approval.

Start now with Part 17 (`P17_CanSat_Payload_Envelope`) only.
```

---

### Chat 5 — Stage E Launch Prompt (`Parts 21 – 23`: Phase 1 Nose Cone Rim-Spring Pack & Servo Pin-Latch)
- **Set Model Picker To:** **Gemini 4 Neon** | **Effort:** **High**

```text
This is a fresh CAD session for Phase I (FreeCAD) — STAGE E (High-Precision Mechanism #2: Phase 1 Nose Cone Ejection) of the UVCE Marvel IN-SPACe 2027 model rocket (Stages A–D Parts 01–20 are already completed and approved).
EXPLICIT TOOL OVERRIDE: Use the FreeCAD MCP (`freecad:*` tools) for this session — do NOT switch to ShapeForge/Onshape yet.

Read `/Users/jagathsrujan/Documents/internal model rocketry comepetetion 2027 uvce/CAD_Master_Playbook_FreeCAD_and_Onshape.md` Sections 2, 3, and 8 (Stage E: Parts 21–23) completely before calling any FreeCAD tool.

Execution rules:
1. Follow ALL 13 Global Rules in Section 2 verbatim — including Rule 13 (check Section 12 COTS original dimensions, inspect local `cad/references/` images via `read_file`, and run `search_web` with the Section 12 query whenever modeling COTS hardware) — and. Pay strict attention to curved ogive packaging (`r_in = 79.03 mm @ Z=215`), conformal 380 g tip ballast solved analytically to exact mass, 3× internal spring guide tubes (`r=62 mm`) with L-shaped Delrin push-feet resting on the 4.0 mm PVC rim at Z=250.00 mm (leaving 100% unobstructed 157.0 mm bore upon departure), dual Ø4.0 mm SS304 pins at Z=275.0 mm (`90°/270°`) parameterized for LOCKED (r=82 mm) & RETRACTED (r=71 mm), and ≥25 mm axial clearance ahead of CAN-7-USAT (Z=315 mm).
2. Use `freecad:execute_code_headless` for Part 22 helical springs (`d=1.50, OD=18.0, Na=14, L_comp=35.0 mm`).
3. Model ONE part at a time in exact order: Part 21 → Part 22 → Part 23.
4. After EACH part, show me the `CADCHECK` output + 2 `freecad:get_view` screenshots and wait for my "next".
5. After Part 23, execute the STAGE E GATE: integrate Parts 21–23 into `UVCE_Marvel_Master.FCStd`, run pairwise clash check across Parts 01–23, show Nose Cone Half-Section Cutaway + Pin Plane View @ Z=275 mm, and STOP for Stage E approval.

Start now with Part 21 (`P21_NoseBallastAndDragChute`) only.
```

---

### Chat 6 — Stage F Launch Prompt (`Parts 24 – 28`: Phase 3 `12 g` CO₂ Striker, Diffuser & Master Assembly Audit)
- **Set Model Picker To:** **Gemini 4 Neon** | **Effort:** **High** *(switch to **XHigh** ONLY for Part 28 if resolving any stubborn boolean clash)*

```text
This is a fresh CAD session for Phase I (FreeCAD) — STAGE F (High-Precision Mechanism #3: Phase 3 12g CO₂ Spring-Striker + Final 28-Part Master Rocket Verification) of the UVCE Marvel IN-SPACe 2027 model rocket (Stages A–E Parts 01–23 are already completed and approved).
EXPLICIT TOOL OVERRIDE: Use the FreeCAD MCP (`freecad:*` tools) for this session — do NOT switch to ShapeForge/Onshape yet.

Read `/Users/jagathsrujan/Documents/internal model rocketry comepetetion 2027 uvce/CAD_Master_Playbook_FreeCAD_and_Onshape.md` Sections 2, 3, and 9 (Stage F: Parts 24–28) completely before calling any FreeCAD tool.

Execution rules:
1. Follow ALL 13 Global Rules in Section 2 verbatim — including Rule 13 (check Section 12 COTS original dimensions, inspect local `cad/references/` images via `read_file`, and run `search_web` with the Section 12 query whenever modeling COTS hardware) — and. Pay strict attention to: dual Viton O-ring sealing (cartridge neck face @ Z=968 + striker shaft in Bulkhead 960), Ø2.50 mm hollow 30°-bevel needle (`Ø1.50 mm` bore + `2× Ø1.50 mm` cross-vents) verified in BOTH COCKED (Z=964.5) and FIRED (Z=971.0) states, RBF safety pin straight-line access through 135° port at Z=935.0 mm, 60 g Al+SS thermal diffuser clearing M8 recovery eye-bolt by ≥15 mm, and +15 mm clearance ahead of 2400 mm Main Parachute pack (Z=1070–1250 mm).
2. Use `freecad:execute_code_headless` for Part 25 striker die spring AND for Part 28's full 378-pair OCCT `common()` interference matrix!
3. Model ONE part at a time in exact order: Part 24 → Part 25 → Part 26 → Part 27 → Part 28.
4. After EACH part, show me the `CADCHECK` output + 2 `freecad:get_view` screenshots and wait for my "next".
5. For Part 28 (`P28_MasterRocketAssembly_Verifier`), deliver the complete 28-part Mass/CG table cross-checked against `IN-SPACe_2027_UVCE_Marvel.ork` (14.07 kg, CG 1128 mm), zero-clash verification report, exported `UVCE_Marvel_Master_Rev2.2.step`, and all 4 final views (Stowed Isometric, Full 0–1656 mm Cutaway, Phase 1+2 Deployed, Phase 3 Separated), then STOP for final Phase I sign-off.

Start now with Part 24 (`P24_CO2_CartridgeSleeve_Al`) only.
```

---

### Chat 7 — Phase II Onshape Migration Launch Prompt *(Run ONLY After FreeCAD Stage F Sign-Off!)*
- **Set Model Picker To:** **Gemini 4 Carbon (High)** *(for Stages A–C studios)* → **Gemini 4 Neon (High)** *(for Stages D–F studios)* | **Browser Subagent:** **`Model: "flash"` (Gemini 4 Hydrogen)**

```text
Phase I FreeCAD modeling and full 28-part clash verification are APPROVED in `cad/freecad/`. Now begin Phase II: migrating the verified UVCE Marvel IN-SPACe 2027 rocket into Onshape using the global **ShapeForge** workflow (`~/.gemini/config/skills/shapeforge/SKILL.md` backed by `/Users/jagathsrujan/Documents/shapeforge/src/cli.mjs`).

Read:
1. `~/.gemini/config/skills/shapeforge/SKILL.md`
2. `/Users/jagathsrujan/Documents/shapeforge/docs/FEATURESCRIPT_QUICKREF.md`
3. `/Users/jagathsrujan/Documents/internal model rocketry comepetetion 2027 uvce/CAD_Master_Playbook_FreeCAD_and_Onshape.md` (Sections 2, 3, and 10)
4. Verified FreeCAD `PARAMS` and `MC_*` mate connectors inside `cad/freecad/scripts/P01..P27.py`.

Execution rules:
- Initialize modular history-preserving assembly `./CAD-UVCE-Marvel-Onshape` with `P01_LowerBodyTube_PVC` grounded, separate Feature Studio per part (`FeatureScript 3149`), owned named `opMateConnector`s matching `MC_*`, mated downstream via `Assembly Mate (Self-Check)` and audited with `Assembly Verifier (Self-Check)`.
- Zero metered Onshape REST/MCP API calls.
- Delegate any Onshape browser execution strictly to the `browser` subagent with `Model: "flash"` (staging `.fs` files into `<Artifact Directory>/browser_sandbox/references/`).
- Migrate stage by stage (Stage A → Stage F) and show me verified results at every stage gate.

Start by initializing `./CAD-UVCE-Marvel-Onshape` and asking me whether to run in `assisted_manual` or `supervised_browser_operator` mode.
```


---

## 12. COTS Hardware Original Dimensions, Verified Reference Images & Agent Web-Search Guide

> **Mandatory For Every CAD Agent (Rule 13):** Before modeling any part that interfaces with or represents COTS hardware, read its exact original datasheet dimensions below, inspect the local reference image in `cad/references/` via `read_file` (when listed), and run `search_web` with the exact **Recommended Search Query** if you need finer dimensional drawings or visual confirmation!

### 12.1 Master COTS Datasheet Dimensions & Search Reference Table

| Component (Used In) | Verified Original Datasheet Dimensions (`mm`) | Local Reference Image (`cad/references/`) | Recommended `search_web` Query for CAD Agent | How It Should Look in CAD (Visual Audit Checklist) |
|---|---|---|---|---|
| **`DS3218MG` 20 kg·cm Servo** *(Parts 20, 23)* | Housing **`40.0 × 20.0 × 40.5 mm`** (`43.6 mm` to spline top); Mounting ears **`54.5–55.0 mm`** overall; Hole pitch **`48.5–49.0 × 10.0 mm`** (`4× M3`); **`25T`** spline `Ø5.9 mm` (`Ø6.4 mm` boss), offset `~10 mm` from one end. | *(Use `search_web`)* | `"DS3218MG" servo mechanical drawing dimensions mm` | Rectangular anodized aluminum middle case + black plastic top/bottom caps, 2 side mounting ears with 4 holes (`49×10 mm`), off-center round gear boss + 25T spline shaft + flat metal horn. |
| **`MG996R` 11 kg·cm Servo** *(Part 25)* | Housing **`40.7 × 19.7 × 37.0 mm`** (`42.9 mm` to spline top); Mounting ears **`54.0 mm`** overall; Hole pitch **`49.5 × 10.0 mm`** (`4× M3`); `55 g`; `25T` spline. | *(Use `search_web`)* | `"TowerPro MG996R" mechanical drawing dimensions mm datasheet` | Classic matte-black rectangular servo body with upper side ears, off-center circular output shaft boss, wire exiting lower opposite side. |
| **`12 g` Unthreaded CO₂ Cartridge** *(Part 24)* | Body **`OD 18.2–18.5 mm`** (`18.40 mm` CAD nom.), Overall Length **`82.3–83.0 mm`**, Tapered Neck **`Ø7.2–7.3 mm × 5.0 mm`** long, flat **`0.40 mm`** steel puncture cap on top, rounded resistance-welded base. | `co2_cartridge_hardware_reference.jpg`, `co2_servo_hawk_reference.jpg` | `"12g CO2 cartridge" technical drawing dimensions mm neck diameter` | Smooth silver steel cylinder with gentle `~35°` shoulder taper down to a narrow `Ø7.25 mm` flat-topped neck (`5 mm` tall) and hemispherical welded bottom. |
| **Servo-Punctured CO₂ Actuator + Diffuser** *(Parts 24, 25, 26)* | CNC 6061-T6 sleeve `Ø28.0 × 95.0 mm` (ID `19.2 mm`) + `4× Ø5.0 mm` radial ports + Viton face O-ring (`ID 8×2.0`) + shaft O-ring (`ID 6×1.5`) + `Ø2.5 mm` hollow `30°`-bevel needle (`Ø1.5` bore + `2×` cross-vents) + `Ø45 × 70 mm` perforated Al diffuser (`24× Ø4 mm` ports). | `co2_servo_hawk_reference.jpg`, `co2_cartridge_hardware_reference.jpg` | `"Fruity Chutes Hawk" CO2 OR "bicycle CO2 inflator piercing pin" cutaway` | Compact anodized aluminum barrel gripping the cartridge neck, transverse sear/cam mechanism at the flange end, perforated cylindrical diffuser shroud around the vent plenum. |
| **`1010` Delrin (POM) Launch Rail Button** *(Part 13)* | Fits `1"×1"` 1010 rail (`6.35 mm` slot): Base flange **`Ø9.65 × 2.5 mm`**, Narrow waist **`Ø5.33 × 4.5 mm`**, Outer flange **`Ø9.65 × 2.5 mm`**, Total height **`9.50 mm`**, `82°/90°` countersunk `#8-32 / M4 / M5` center bore. | *(Use `search_web`)* | `"1010 rail button" rocketry Delrin dimensions drawing` | Miniature black/white plastic H-spool / bobbin sitting radially on the `165 mm` OD PVC wall with a flush countersunk flat-head screw in the center. |
| **`DIN 580 M8` Forged Lifting Eye-Bolt** *(Part 15)* | Thread `M8×1.25 × 13 mm` long, Collar **`Ø20.0 × 6.0 mm`**, Ring **`OD 36.0 mm / ID 20.0 mm`**, Ring cross-section **`8.0 mm`**, Total height **`36.0 mm`** above collar seat. | *(Use `search_web`)* | `"DIN 580" M8 eye bolt dimensions drawing mm` | Forged circular torus ring sitting on a wide machined circular collar shoulder (NEVER a thin bent-wire hook!). |
| **`DIN 7991 / ISO 10642 M6` Countersunk Screw** *(Parts 01, 08, 10)* | Thread `M6×1.0`, Head **`OD 12.00 mm`** (DIN 7991) / `11.57–13.44 mm` (ISO 10642), Head height **`3.3–3.7 mm`**, **`90°` conical underside**, `4.0 mm` internal hex socket. | `countersunk_socket_screw.jpg` | `"DIN 7991" M6 countersunk socket screw dimensions drawing` | Completely flat flush outer face with internal hexagonal drive socket and `90°` conical taper nesting flush into the `4.0 mm` PVC tube outer surface. |
| **ASTM A228 Helical Compression Springs** *(Parts 19, 22, 25)* | **P1:** `d=1.50, OD=18.0, Na=14, L_f=85→35 mm` (`L_sol=24.0`); **P2:** `d=1.60, OD=24.0, Na=14, L_f=95→28 mm` (`L_sol=25.6`); **P3:** `d=2.40, OD=15.8, L_c=16 mm`. Closed & ground flat ends. | `helical_compression_spring.jpg`, `axial_spring_pusher_reference.jpg` | `"compression spring" closed and ground ends engineering drawing` | Uniform helical coils with flat squared end coils sitting cleanly inside circular alignment pockets / bosses with zero coil overlap. |
| **Rotating Bayonet Cam-Ring & Axial Pusher** *(Parts 19, 20)* | Pusher `Ø146.0 × 6.0 mm` + `Ø16 mm` central post w/ `3×` `40°` lugs (`OD 26.0`); Cam-ring `OD 45.4 / ID 17.0 × 6.0 mm` w/ `3× 46°` keyhole slots (`OD 27.0`), rotates `60°` on `1.0 mm` PTFE washer. | `rotating_cam_ring_reference.jpg`, `axial_payload_bay_cad_reference.png`, `bulkhead_piston_seal_reference.png` | `"bayonet lock" 3-lug cam ring CAD mechanism drawing` | Flat circular disc with 3 symmetric internal keyhole notches (`120°` apart) and an external crank ear; lugs visibly blocked at `0°` and aligned with notches at `60°`. |
| **`SF-1F 0404` PTFE-Lined Bronze Flanged Bushing** *(Part 23)* | **`ID 4.00 mm`**, **`OD 6.00 mm`** (H7 press-fit), **Flange `OD 12.00 mm × 1.00 mm`** thick, Barrel length `4.0–6.0 mm` (stack back-to-back or sleeve to `18 mm` guide). | *(Use `search_web`)* | `"SF-1F" flanged PTFE bronze bushing 4mm dimensions drawing` | Copper/bronze outer shell with dark gray PTFE inner liner and a crisp `1.0 mm` circular thrust flange. |
| **Avionics Stack: Altimeters, `2S 1500mAh` LiPo & `5A UBEC`** *(Part 16)* | **StratoLoggerCF:** `50.8 × 21.3 × 12.7 mm`; **Blue Raven:** `45.7 × 20.3 mm` (`2× #4-40` holes); **`2S 1500mAh` LiPo:** **`69 × 35 × 18 mm`** (up to `78×39×15 mm`); **Hobbywing 5A UBEC:** **`50 × 17 × 10 mm`** (`21 g`). | *(Use `search_web`)* | `"PerfectFlite StratoLoggerCF" OR "Featherweight Blue Raven" altimeter sled CAD` | Clean rectangular PCB envelopes mounted on standoffs on opposite sides of the `3.0 mm` G10 sled, LiPo packs strapped aft with Velcro slots, zero components protruding past `R = 74.5 mm`. |
| **`20 × 15 × 2.0 mm` 6061-T6 Fin L-Angles** *(Part 13)* | Trimmed from `20×20×2.0 mm` extrusion: `20 mm` vertical leg (`r = 49→69 mm`), `15 mm` base foot on `Ø98 mm` MMT, `160 mm` long (`Z = 1466–1626`), `4× Ø5.3 mm` bolt holes @ `r = 61 mm` (`40 mm` pitch). | *(Use `search_web`)* | `high power rocketry aluminum fin bolted L-angle through the wall mount` | Crisp `90°` extruded aluminum L-channel flanking both sides of the `4.0 mm` fin tab with 4 evenly spaced M5 bolts + flat washers + nyloc nuts clearing the MMT heel by `4 mm`. |

---

### 12.2 Verified Local Visual Reference Gallery (`cad/references/`)

The following real hardware & mechanism images are stored locally inside `cad/references/` so any CAD agent can call `read_file` on them directly before modeling:

| Reference Image | Applies To | Visual Preview |
|---|---|---|
| `cad/references/co2_servo_hawk_reference.jpg` | Parts `24, 25, 26` (Phase 3 Servo-Punctured CO₂) | ![Servo CO2 Reference](cad/references/co2_servo_hawk_reference.jpg) |
| `cad/references/co2_cartridge_hardware_reference.jpg` | Parts `24, 25` (CO₂ Cartridge & CNC Barrel) | ![CO2 Hardware Reference](cad/references/co2_cartridge_hardware_reference.jpg) |
| `cad/references/axial_spring_pusher_reference.jpg` | Parts `19, 22` (Axial Ejection Springs & Pusher) | ![Axial Spring Pusher](cad/references/axial_spring_pusher_reference.jpg) |
| `cad/references/axial_payload_bay_cad_reference.png` | Parts `17, 18, 19` (Payload Bay Clearances) | ![Axial Payload Bay](cad/references/axial_payload_bay_cad_reference.png) |
| `cad/references/rotating_cam_ring_reference.jpg` | Part `20` (Rotating 3-Lug Bayonet Cam-Ring) | ![Rotating Cam Ring](cad/references/rotating_cam_ring_reference.jpg) |
| `cad/references/bulkhead_piston_seal_reference.png` | Parts `14, 15, 19` (Bulkhead & Pusher Geometry) | ![Bulkhead Piston Reference](cad/references/bulkhead_piston_seal_reference.png) |
| `cad/references/countersunk_socket_screw.jpg` | Parts `01, 08, 10` (`DIN 7991` M6 Radial Bolts) | ![Countersunk Screws](cad/references/countersunk_socket_screw.jpg) |
| `cad/references/helical_compression_spring.jpg` | Parts `19, 22, 25` (Closed-End Helical Springs) | ![Helical Springs](cad/references/helical_compression_spring.jpg) |

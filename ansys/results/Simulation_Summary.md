# UVCE Marvel | Three preliminary ANSYS studies

**Rev 2.2 · 20 December 2026 · ANSYS Student 2026 R1 · Source commit 6482439**
The two structural models screen for yielding under the factored project loads. The flow study estimates clean-body drag at 143 m/s and zero incidence. No physical testing or flight approval is implied.

| Study | Nodes / elements or cells | Peak von Mises | Max displacement | Yield factor | Assessment |
|---|---:|---:|---:|---:|---|
| [FEA-01 flange](images/01_Thrust_Flange_Stress.png) | 42,018 / 22,714 | 104.64 MPa | 0.167 mm | 2.64 | Meets 2.0 and 0.50 mm screens |
| [FEA-02A fin](images/02_Fin_Deformation.png) | 54,720 / 27,573 | 84.87 MPa | 11.06 mm at tip | 3.25 | Above 3.0 in linear model only |
| CFD-01 [pressure](images/03_Rocket_Pressure_Contour.png) · [velocity](images/04_Rocket_Velocity_Contour.png) | 193,196 / 177,508 | — | — | — | Converged · Cd 0.280 · 74.87 N |

### Structural checks

[Project inputs](../../ANSYS_WINDOWS_EXECUTION_PROMPT.md) and the P06 and P12 single-part [STEP files](../../cad/freecad/step/) define the geometry and loading. Mechanical generated quadratic tetrahedra at nominal 1.7 and 2.2 mm sizes. MAPDL used SOLID187, 6061-T6 aluminum (68.9 GPa, ν 0.33) and small-displacement elasticity. Yield factor equals 276 MPa divided by peak nodally averaged von Mises stress. Both static solves finished with zero errors and reaction imbalance below 0.01%.

- **Flange.** The 3,522 N load acts along +Z over radii 78.5–82.5 mm. Nominal bearing pressure is 1.741 MPa. The discretized area was 2,021.5 mm² versus 2,023.2 mm² analytically. Peak stress occurs at a fixed tie-rod bore. The STEP has no distinct spot-face there. Fixing four bores omits joint compliance, contact and preload.
- **Fin.** The +Y load of 215.2 N spans 35,750 mm² of projected exposed area. Four bores and the 20 × 160 mm tab strips are fixed. A constant-section beam estimate using the mean chord gives 9.36 mm (FL³/8EI). The model predicts 18% more with the tab extension, sweep and tapered edges. Deflection reaches 2.76 times the thickness. Check geometric nonlinearity before relying on this margin. MAPDL flagged 25 element shapes, none touching the peak node. Both studies use a single mesh, so local peaks remain mesh-sensitive.

### External aerodynamics

Fluent used steady coupled SST k–ω with second-order convection, ideal-gas air at an assumed 288.15 K, an assumed 101,325 Pa reference pressure and viscosity 1.7894 × 10⁻⁵ Pa·s. Inlet turbulence was 5% with viscosity ratio 10. A 45° sector spans half a fin to mid-gap. The 1.656 m envelope uses a simplified ogive, 165 mm body, four swept tapered fins and flat base. A 2 mm radius slip core truncates the nose and wake axis. Small features and rail hardware are omitted. The domain extends 3 m upstream, 8 m downstream and 2.5 m radially. The mesh passed Fluent's check. Near-wall resolution and mesh independence remain unverified.

**Fluent converged at iteration 457.** Continuity reached 7.44 × 10⁻⁵, all other residuals were below 10⁻⁴ and drag stayed within 0.0026% of its last 50-step mean. The numerical pseudo-time scale increased from 1 to 4 after 220 iterations. At Mach 0.420, sector force 9.359 N × 8 gives **74.87 N**. With ρ = 1.225 kg/m³, q = 12,525 Pa and frontal area 0.0213825 m², Cd = D/(qA) = **0.2796**. Independent wall pressure integration gives 33.89 N of that drag.

The playbook's OpenRocket estimate is 0.37–0.38. The .ork contains no matching saved time series. The 24–26% shortfall remains unresolved. Clean surfaces, omitted hardware and coarse wall spacing may contribute. Peak wall gauge pressure **9,388 Pa** is 28% below ideal stagnation pressure (13,088 Pa). The truncated tip misses the stagnation point. Treat local nose pressure and absolute drag as uncertain.

### Presentation Talking Points

- The flange’s highest stresses occur around the tie-rod holes. Its predicted movement is about one-third of the 0.50 mm project limit.
- The fin clears the linear yield screen by only 8%. Its 11 mm tip motion warrants a closer look at bending and restraint.
- The flow section shows a low-speed wake. Use the drag value only for this simplified geometry.
- These calculations support prototype review. A qualified reviewer should assess the joints and test evidence before release.

**Reproduction.** From a fresh checkout with ANSYS 261 and the existing PyAnsys environment, run the [Python scripts](../scripts/) in order — `import_step.py`, `structural.py`, `plots.py`, `sector.py`, `flow.py`, `flowplots.py`. The import and flow drivers use helper modules. Allow each solver to release its Student license. Plots use PyVista and Matplotlib with MAPDL result files and Fluent fields. Solver files and logs remain local.

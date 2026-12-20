# UVCE Marvel | Flow sensitivity and fin bending

**Presentation takeaway** — At 143 m/s, the turbulence model and wall treatment changed predicted drag more than either the inlet turbulence level or the air-density assumption. The refined SST result is a useful preliminary estimate for the clean exterior. It remains below the project’s OpenRocket estimate of 0.37–0.38.

### What changed in Fluent

| Configuration | Cells | Drag (N) | Cd | Peak gauge (Pa) | Last 50 drag variation |
|---|---:|---:|---:|---:|---:|
| Baseline SST | 177508 | 74.87 | 0.2796 | 9388 | 0.0026% |
| 1% turbulence | 177508 | 74.90 | 0.2797 | 9388 | 0.0220% |
| Constant density | 177508 | 74.19 | 0.2770 | 8945 | 0.0686% |
| Realizable k–ε | 177508 | 68.59 | 0.2561 | 9393 | 0.0087% |
| Refined SST | 249320 | 75.63 | 0.2824 | 9396 | 0.0620% |

Each comparison changes one aspect of the [baseline](../Simulation_Summary.md). All use ANSYS Student 2026 R1, zero incidence, the same 45° sector and 143 m/s. The baseline uses ideal-gas SST k–ω, 5% inlet turbulence and viscosity ratio 10. The density check holds air at 1.225 kg/m³. Realizable k–ε uses standard wall functions. The refined SST case starts fresh with closer spacing along the body, fin sides and base wake. Other variants restart from iteration 457. The k–ε continuation added 55 iterations after its first drag check exceeded the limit.

The [comparison CSV](CFD_comparison.csv) records each run’s maximum final residual and maximum departure from its final 50-step mean force. The project thresholds are below 10⁻⁴ and within ±0.2%, respectively. Reported forces equal eight times Fluent’s sector force. Cd uses 12,525 Pa dynamic pressure and 0.0213825 m² frontal area. The pressure contribution is independently integrated from wall faces. The remainder includes viscous drag and integration error.

### Presentation Talking Points

- [Drag comparison](08_Drag_comparison.png) — Reducing inlet turbulence to 1% changed drag by just 0.03%. Constant density reduced it by 0.91%. Switching turbulence model and wall treatment reduced it by 8.39%, primarily through pressure drag.
- [Mesh check](11_Wall_resolution.png) — Refinement put 86.9% of the wall area inside the project’s y⁺ target of 30–80, up from 1.5%. Drag rose 1.01%. Two grids do not establish mesh independence.
- [Wake](07_z-velocity.png) — The axial velocity changes sign behind the base. The zero contour separates reverse flow from forward flow. The [turbulence plot](09_turb-kinetic-energy.png) shows where the steady model predicts strong fluctuations.
- [Fin bending](12_Fin_bending.png) — Under 215.2 N, the large-deflection model predicts 11.03 mm tip motion, 0.22% below the linear result. [Peak stress](04_Fin_stress.png) decreased 1.09% to 83.94 MPa, giving a nominal yield factor of 3.29 against 276 MPa. The reaction was −215.200 N. Four substeps converged. The same 25 mesh shape warnings and idealized clamp remain.

### Additional views and limits

[Front and rear](01_End_views.png) · [Fin and base](02_Aft_pressure.png) · [Flange](03_Flange_face.png) · [Shear](05_wall-shear.png) · [Wall spacing](06_y-plus.png) · [Mach](10_mach-number.png) · [Pressure profile](13_Pressure_profile.png) · [Profile CSV](Pressure_profiles.csv)

Images 05–07, 09 and 10 use the 1% case. The profile uses wall nodes halfway between fins. The 2 mm slip core omits the stagnation point. Peak pressures underresolve the ideal 13.1 kPa stagnation rise. No off-axis or transient predictions are implied. These are numerical comparisons for review, with no experimental validation or flight sign-off.

**Reproduce** with the baseline scratch files and [scripts](../../scripts/). Run comparison.py, fin_large.py, sector.py --refined, refined.py and continue_epsilon.py sequentially. The last opens Fluent for inspection. Then run gallery.py, flow_details.py, compare_results.py, resolution.py and profiles.py. All plots use exported Fluent or MAPDL data.

import ansys.fluent.core as pf
import os,numpy as np
from pathlib import Path
os.chdir(Path(__file__).resolve().parents[1]/'scratch')
s=pf.launch_fluent(fluent_path=os.environ['AWP_ROOT261']+r'\fluent\ntbin\win64\fluent.exe',processor_count=3,precision='double',mode='solver',ui_mode='no_gui',cwd=os.getcwd(),start_transcript=False)
a=s.settings
s.transcript.start(file_name=str(Path('../logs/flow.log').resolve()),write_to_stdout=False)
a.file.read_mesh(file_name='sector.msh')
a.mesh.check()
b=a.setup.boundary_conditions
v=b.velocity_inlet['inlet']
print(v.momentum(),a.setup.models.viscous.model())
v.momentum.velocity_magnitude.value=143
a.setup.models.energy.enabled=True
air=a.setup.materials.fluid['air']
air.density.option='ideal-gas'
air.viscosity.value=1.7894e-5
v.thermal.temperature.value=288.15
sol=a.solution
rd=sol.report_definitions
rd.force['axial']={'zones':['rocket'],'force_vector':[0,0,1]}
print(rd.force['axial'](),sol.methods.p_v_coupling(),v.turbulence())
sol.monitor.report_files['drag']={'report_defs':['axial'],'file_name':'drag.out'}
sol.initialization.hybrid_initialize()
sol.run_calculation.iterate(iter_count=220)
sol.run_calculation.pseudo_time_settings.time_step_method.time_step_size_scale_factor.set_state(4.0)
sol.run_calculation.iterate(iter_count=140)
sol.monitor.residual.equations['continuity'].absolute_criteria.set_state(0.00008)
sol.run_calculation.iterate(iter_count=150)
import runpy
runpy.run_path(str(Path('../scripts/fields.py')),init_globals={'pf':pf,'s':s,'np':np})
a.file.write_case_data(file_name='steady.cas.h5')
s.transcript.stop()
s.exit()

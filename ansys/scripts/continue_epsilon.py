"""Warm starts from flow.py. Run once with a fresh scratch/comparison folder."""
import os, sys, traceback, json
import numpy as np
import ansys.fluent.core as pf
from pathlib import Path
root=Path(__file__).resolve().parents[1]
out=root/'scratch'/'comparison'
out.mkdir(exist_ok=True)
os.chdir(out)
s=pf.launch_fluent(fluent_path=os.environ['AWP_ROOT261']+r'\fluent\ntbin\win64\fluent.exe',processor_count=3,precision='double',mode='solver',ui_mode='gui',cleanup_on_exit=False,start_watchdog=False,cwd=str(out),start_transcript=False)
a=s.settings
tag='epsilon2'
s.transcript.start(file_name=str(root/'logs'/'epsilon2.trn'),write_to_stdout=False)
a.file.read_case_data(file_name='epsilon.cas.h5')
sol=a.solution
sol.monitor.report_files['drag'].file_name.set_state(tag+'.out')
sol.monitor.residual.equations['continuity'].absolute_criteria.set_state(1e-9)
try:
    sol.monitor.residual.options.plot.set_state(True)
except Exception as exc: print(str(exc)[:120])
sol.run_calculation.iterate(iter_count=55)
a.file.write_case_data(file_name=tag+'.cas.h5')
forces=sol.report_definitions.compute(report_defs=['axial'])
print(tag,forces,flush=True)
Path(tag+'.json').write_text(json.dumps(forces))
get=s.fields.field_data.get_field_data
for zone in ['rocket','diagonal','section']:
    geo=get(pf.SurfaceFieldDataRequest(surfaces=[zone],data_types=[pf.SurfaceDataType.Vertices,pf.SurfaceDataType.FacesConnectivity]))[zone]
    data=dict(xyz=geo.vertices,quads=np.array(geo.connectivity))
    for field in (['pressure','wall-shear','y-plus'] if zone=='rocket' else ['velocity-magnitude','z-velocity','turb-kinetic-energy','mach-number','pressure']):
        for nodal in [False,True]:
            try:
                data[field+('_node' if nodal else '')]=get(pf.ScalarFieldDataRequest(surfaces=[zone],field_name=field,node_value=nodal))[zone]
            except Exception as exc: print(str(exc)[:160])
    np.savez(tag+'_'+zone,**data)
s.transcript.stop()
# Leave the visible solver open for review.

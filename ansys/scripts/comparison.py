"""Warm starts from flow.py. Run once with a fresh scratch/comparison folder."""
import os, sys, traceback, json
import numpy as np
import ansys.fluent.core as pf
from pathlib import Path
root=Path(__file__).resolve().parents[1]
out=root/'scratch'/'comparison'
out.mkdir(exist_ok=True)
os.chdir(out)
s=pf.launch_fluent(fluent_path=os.environ['AWP_ROOT261']+r'\fluent\ntbin\win64\fluent.exe',processor_count=4,precision='double',mode='solver',ui_mode='no_gui',cwd=str(out),start_transcript=False)
a=s.settings
def run(tag):
    log=root/'logs'/(tag+'.trn')
    s.transcript.start(file_name=str(log),write_to_stdout=False)
    a.file.read_case_data(file_name=str(root/'scratch'/'steady.cas.h5'))
    sol=a.solution
    model=a.setup.models.viscous
    inlet=a.setup.boundary_conditions.velocity_inlet['inlet']
    air=a.setup.materials.fluid['air']
    a.mesh.check()
    assert inlet.momentum.velocity_magnitude.value()==143
    print(tag,model.model(),air.density(),inlet.turbulence(),flush=True)
    if tag=='quiet':
        inlet.turbulence.turbulent_intensity.set_state(.01)
    elif tag=='constant':
        air.density.option.set_state('constant')
        air.density.value.set_state(1.225)
    elif tag=='epsilon':
        model.model.set_state('k-epsilon')
        model.k_epsilon_model.set_state('realizable')
    elif tag!='reference': raise ValueError(tag)
    print(model(),air.density(),inlet.turbulence(),flush=True)
    if tag!='reference':
        sol.monitor.report_files['drag'].file_name.set_state(tag+'.out')
        sol.monitor.residual.equations['continuity'].absolute_criteria.set_state(1e-7)
        sol.run_calculation.iterate(iter_count=60)
        sol.monitor.residual.equations['continuity'].absolute_criteria.set_state(8e-5)
        sol.run_calculation.iterate(iter_count=240)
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
try:
    for tag in sys.argv[1:] or ['quiet','constant','epsilon','reference']:
        try: run(tag)
        except Exception: traceback.print_exc()
        finally: s.transcript.stop()
finally: s.exit()

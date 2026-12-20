"""Run once from repository root with a free Student license."""
import os
from pathlib import Path
from ansys.mechanical.core import launch_mechanical
root=Path.cwd()
for folder in ['scratch','logs','results/images']:
    (root/'ansys'/folder).mkdir(parents=True,exist_ok=True)
m=launch_mechanical(exec_file=os.environ['AWP_ROOT261']+r'\aisol\bin\winx64\AnsysWBU.exe',batch=True)
try:
    for part,size in [('P06',1.7),('P12_Tr',2.2)]:
        source=next((root/'cad/freecad/step').glob(part+'*.step'))
        target=root/'ansys/scratch'/part
        if target.exists():
            raise FileExistsError('Use a fresh scratch directory for a new mesh')
        m.clear()
        script='source=%r\ntarget=%r\nsize=%s\n'%(str(source),str(target),size)+(root/'ansys/scripts/mesh.py').read_text()
        compile(script,'mesh','exec')
        print(m.run_python_script(script,enable_logging=True))
        assert target.exists(), 'Check mesh size and import diagnostics'
finally:
    m.exit(force=True)

"""Same mesh, material and global nodal forces as FEA-02A. Enable geometric nonlinearity."""
from pathlib import Path
import os,subprocess
os.chdir(Path(__file__).resolve().parents[1]/'scratch')
deck=Path('P12_Tr.inp').read_text()
assert deck.count('antype,static\nsolve')==1
target=Path('large.inp')
target.write_text(deck.replace('antype,static\nsolve','antype,static\nnlgeom,on\nautots,on\nnsubst,4,32,2\noutres,all,last\nsolve'))
subprocess.run([os.environ['AWP_ROOT261']+r'\ansys\bin\winx64\ANSYS261.exe','-b','-smp','-np','4','-j','large','-i','large.inp','-o','../logs/large.out'],check=True)

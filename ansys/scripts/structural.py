import os,sys,subprocess
from pathlib import Path
import numpy as np
os.chdir(Path(__file__).resolve().parents[1]/'scratch')
for part in ['P06','P12_Tr']:
    fin=part!='P06'
    nodes,els=Path(part).read_text().split('elements')
    assert nodes.startswith('mm')
    n=np.fromstring(nodes[2:],sep=' ').reshape(-1,4)
    p=n[:,1:]
    x,y,z=p.T
    e=np.fromstring(els,sep=' ',dtype=int).reshape(-1,10)-1
    assert np.all(n[:,0]==np.arange(1,len(n)+1)) and len(n)<115000 and len(e)<128000
    v=p[e[:,:4]]
    det=np.linalg.det(v[:,1:]-v[:,:1])
    print(part,len(n),len(e),p.min(0),p.max(0),det.min(),det.max())
    assert det.min()>0
    a=e[:,[[0,1,2,4,5,6],[0,1,3,4,8,7],[1,2,3,5,9,8],[2,0,3,6,7,9]]].reshape(-1,6)
    _,ii,count=np.unique(np.sort(a[:,:3]),axis=0,return_index=True,return_counts=True)
    surf=a[ii[count==1]]
    c=p[surf[:,:3]]
    u=c.mean(1)
    if fin:
        fixed=((x<=69)&(abs(abs(y)-2)<.001)&(z>=1466)&(z<=1626))
        for h in [1486,1526,1566,1606]:
            fixed|=abs(np.hypot(x-61,z-h)-2.65)<.002
        pick=(u[:,0]>82.5)&(u[:,1]<0)
        axis,F=1,215.2
        print('beam mm',F*260**3/(8*68900*(137.5*4**3/12)))
    else:
        fixed=abs(np.hypot(abs(x)-64/2**.5,abs(y)-64/2**.5)-3.25)<.002
        pick=(abs(u[:,2]-1650)<.001)&(np.hypot(*u[:,:2].T)>=78.5)
        axis,F=2,3522
        print('bearing MPa',F/(np.pi*(82.5**2-78.5**2)))
    area=abs(np.cross(c[:,1]-c[:,0],c[:,2]-c[:,0])[:,axis])/2
    if not fin:
        pick=abs(u[:,2]-1650)<.001
        b=np.random.default_rng(22).dirichlet([1,1,1],512)
        area[pick]*=(np.linalg.norm(b@c[pick,:,:2],axis=2)>=78.5).mean(1)
    weights=np.bincount(surf[pick,3:].flatten(),np.repeat(area[pick]/3,3),minlength=len(n))
    print('fixed, projected area, load centre',fixed.sum(),weights.sum(),weights@p/weights.sum(),flush=True)
    assert fixed.sum()>50 and abs(weights.sum()/(35750 if fin else 2023)-1)<.03
    weights*=F/weights.sum()
    np.savez(part,p=p,surf=surf)
    with open(part+'.inp','w') as f:
        f.write('/prep7\n/nopr\net,1,187\nmp,ex,1,68900\nmp,prxy,1,.33\n')
        np.savetxt(f,n,fmt='n,%d,%.10f,%.10f,%.10f')
        np.savetxt(f,e+1,fmt='e,'+','.join(['%d']*8)+'\nemore,%d,%d')
        for i in np.where(fixed)[0]: print(f'd,{i+1},all,0',file=f)
        for i in np.where(weights>0)[0]: print(f'f,{i+1},f{"XYZ"[axis]},{weights[i]:.12g}',file=f)
        f.write('/gopr\nfinish\n/solu\nantype,static\nsolve\nfinish\n/post1\nset,last\nprrsol,f\nfinish\n/exit,nosave\n')
    subprocess.run([os.environ['AWP_ROOT261']+r'\ansys\bin\winx64\ANSYS261.exe','-b','-smp','-np','3','-j',part,'-i',part+'.inp','-o','../logs/'+part+'.out'],check=True)

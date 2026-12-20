"""45 degree clean exterior sector. Grid indices are radial, angular, axial."""
import numpy as np
from pathlib import Path
import os, sys
os.chdir(Path(__file__).resolve().parents[1]/'scratch')
refined='--refined' in sys.argv
if refined:
    Path('comparison').mkdir(exist_ok=True)
    os.chdir('comparison')
lin=np.linspace
def grow(length,n,rate):
    w=np.cumsum(rate**np.arange(n))
    return length*w/w[-1]
Z=np.r_[-grow(3000,26,1.24)[::-1],lin(0,250,32),lin(250,1280,35)[1:],lin(1280,1460,15)[1:],lin(1460,1650,32)[1:],1653,1656,1656+grow(8000,55,1.135)]
R=np.r_[lin(2,72,10),82.5-grow(10.5,8,1.3)[::-1][1:],82.5,82.5+grow(34,12,1.26),lin(116.5,342.5,25)[1:],342.5+grow(2157.5,17,1.36)]
if refined:
    # Tighten spacing on the body, the fin sides and behind the flat base.
    R=np.r_[R[R<=82.5],82.5+grow(34,16,1.24),R[R>116.5]]
    Z=np.r_[Z[Z<=1656],1656+grow(8000,63,1.135)]
B=np.searchsorted(R,82.5)
T=np.searchsorted(R,342.5)
K=np.searchsorted(Z,1656)
A=20 if refined else 16
I,J,L=len(R)-1,A,len(Z)-1
ids={}
points=[]
def node(i,j,k):
    key=i,j,k
    if key in ids:return ids[key]
    z=Z[k]
    r=R[i]
    s=min(1,max(0,(r-82.5)/260))
    # Fit fin sweep and retain a flat trailing edge
    z+=105*s*np.interp(z,[950,1460,1650],[0,1,0])
    if z<250:
        rho=(250**2+80.5**2)/161
        offset=rho-np.sqrt(rho**2-(250-max(0,z))**2)
        r-=offset*max(0,(500-r)/417.5)
    t=(z-1460-105*s)/(190-105*s)
    half=np.interp(t,[-.25,0,.2,.7,1,1.25],[2,.2,2,2,.2,2])
    start=np.arcsin(half/max(82.5,r))
    rate=4.95 if refined else 3.0
    theta=0 if j==0 else start+(np.pi/4-start)*(np.exp(rate*(j-1)/(A-1))-1)/(np.exp(rate)-1)
    points.append((r*np.cos(theta)*.001,r*np.sin(theta)*.001,z*.001))
    ids[key]=len(points)
    return len(points)
cells={(i,j,k):0 for k in range(L) for i in range(0 if k>=K else B,I) for j in range(J)
       if not (j==0 and i<T and 1460<=Z[k]<1650)}
for n,key in enumerate(cells,1):cells[key]=n
zones=['interior','rocket','inlet','outlet','section','outer','diagonal','core']
types=[2,3,10,5,7,7,7,7]
faces=[[] for _ in zones]
for (i,j,k),cid in cells.items():
    v=[node(i+a,j+b,k+c) for c in (0,1) for a,b in [(0,0),(1,0),(1,1),(0,1)]]
    for d,(di,dj,dk,order) in enumerate([(-1,0,0, (0,3,7,4)),(1,0,0,(1,5,6,2)),(0,-1,0,(0,4,5,1)),(0,1,0,(3,2,6,7)),(0,0,-1,(0,1,2,3)),(0,0,1,(4,7,6,5))]):
        other=cells.get((i+di,j+dj,k+dk),0)
        if other and other<cid:continue
        zone=0 if other else [7 if i==0 or (i==B and k<26) else 1,5,4 if j==0 else 1,6,2 if k==0 else 1,3][d]
        faces[zone].append(tuple(v[q] for q in order)+(cid,other))
nc=len(cells)
nn=len(points)
print(nc,nn,list(map(len,faces)))
assert max(nc,nn)<900000
with open('sector.msh','w') as f:
    f.write(f'(2 3)\n(10 (0 1 {nn:x} 0 3))\n(10 (1 1 {nn:x} 1 3)(\n')
    np.savetxt(f,points,fmt='%.11g')
    f.write(f'))\n(12 (0 1 {nc:x} 0))\n(12 (2 1 {nc:x} 1 4))\n(13 (0 1 {sum(map(len,faces)):x} 0))\n')
    first=1
    for idx,fs in enumerate(faces):
        last=first+len(fs)-1
        f.write(f'(13 ({idx+3:x} {first:x} {last:x} {types[idx]:x} 4)(\n')
        f.writelines('%x %x %x %x %x %x\n'%face for face in fs)
        f.write('))\n')
        first=last+1
    f.write('(45 (2 fluid airzone)())\n')
    for idx,name in enumerate(zones):
        kind={2:'interior',3:'wall',10:'velocity-inlet',5:'pressure-outlet',7:'symmetry'}[types[idx]]
        f.write(f'(45 ({idx+3} {kind} {name})())\n')

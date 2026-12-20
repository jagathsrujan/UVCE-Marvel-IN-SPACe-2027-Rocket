from plots import *
def load(zone):
    d=np.load(zone+'.npz')
    x,q,f=d['xyz'],d['quads'],d['values'].ravel()
    assert q.min()==0 and q.max()<len(x) and len(f)==len(x)
    return x,q,f,d['raw']
x,q,f,raw=load('rocket')
points=[]
faces=[]
for j in range(4):
    t=j*np.pi/2
    for side in [1,-1]:
        u,v,w=x.T
        faces.append(q+len(points)*len(x))
        points.append(np.c_[w,u*np.cos(t)-side*v*np.sin(t),u*np.sin(t)+side*v*np.cos(t)])
mesh=pv.PolyData(np.vstack(points),np.c_[np.full(8*len(q),4),np.vstack(faces)])
mesh['field']=np.tile(f,8)
lim=(-4000,6000)
fig,ax=plate(3,'External flow  /  Surface gauge pressure','CFD-01     •     143 m/s     /     0° incidence     /     Mirrored 45° sector     /     Preliminary field',f'Peak face pressure   {raw.max()/1000:.2f} kPa      |      Color limits highlight body pressure. Values outside the scale use end colors.','Pa',lim,'coolwarm')
render(ax,mesh,[.38,-1,.47],[0,0,1],lim,'coolwarm')
save(fig,'03_Rocket_Pressure_Contour')
x,q,f,raw=load('diagonal')
lim=(0,180)
fig,ax=plate(4,'External flow  /  Velocity magnitude','CFD-01     •     143 m/s     /     0° incidence     /     Section halfway between adjacent fins', 'Flow from left to right      |      The mirrored section shows the base wake. The fin surfaces lie outside this plane.','m/s',lim)
tri=np.vstack([q[:,[0,1,2]],q[:,[0,2,3]]])
for sign in [-1,1]:
    ax.tripcolor(x[:,2],sign*np.hypot(*x[:,:2].T),tri,f,shading='gouraud',cmap='turbo',vmin=0,vmax=180)
ax.set(xlim=(-.25,2.4),ylim=(-.57,.57),aspect='equal')
save(fig,'04_Rocket_Velocity_Contour')

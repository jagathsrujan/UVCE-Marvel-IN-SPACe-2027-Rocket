from gallery import *
d=np.load(c/'quiet_rocket.npz')
for i,key,lim,title,unit,note in [
    (5,'wall-shear',(0,70),'Wall shear on the clean exterior','Pa','Wall shear measures tangential stress. The sharp fin edges and small nose region are sensitive to mesh spacing.'),
    (6,'y-plus',(0,800),'How well does the mesh resolve the wall?','y⁺','The project target is 30–80. Only 1.5% of the modeled wall area falls inside this range.')]:
    fig=frame('CFD   /   %02d'%(i),title,'143 m/s   •   1% inlet turbulence   •   SST k–ω   •   Side view of the mirrored sector',note)
    ax=field(fig,unit,lim,'viridis','%.0f')
    mesh=exterior(d,d[key+'_node'])
    render(ax,mesh,[.10,-1,.35],[0,0,1],lim,'viridis')
    write(fig,f'{i:02}_'+key)
q=d['quads']
p=d['xyz'][q].astype(float)
area=np.linalg.norm(np.cross(p[:,2]-p[:,0],p[:,3]-p[:,1]),axis=1)/2
y=d['y-plus']
print('Area fractions below / within / above',*[area[t].sum()/area.sum() for t in (y<30,(y>=30)&(y<=80),y>80)])
for num,zone,key,title,subtitle,note,unit,lim,cm,xlim,ylim in [
    (7,'diagonal','z-velocity','Reverse flow behind the base','Mid-gap section   •   143 m/s   •   1% inlet turbulence   •   Axial velocity','The black line marks zero axial velocity. Negative values identify flow directed back toward the base.','m/s',(-55,165),'coolwarm',(1.48,2.22),(-.16,.16)),
    (9,'section','turb-kinetic-energy','Turbulent kinetic energy in the wake','Fin center plane   •   143 m/s   •   1% inlet turbulence   •   Steady RANS estimate','White areas show excluded geometry and the axial slip core. Bright regions indicate stronger modeled fluctuations.','m²/s²',(0,800),'inferno',(1.29,2.96),(-.365,.365)),
    (10,'diagonal','mach-number','How flow accelerates around the nose','Mid-gap section   •   Freestream Mach 0.420   •   1% inlet turbulence','The thin centerline gap is the excluded 2 mm core. The calculated peak depends on local mesh resolution.','Mach',(0,.5),'turbo',(-.16,.64),(-.175,.175))]:
    d=np.load(c/('quiet_'+zone+'.npz'))
    fig=frame(f'CFD   /   {num:02}',title,subtitle,note)
    ax=field(fig,unit,lim,cm)
    x,q,f=d['xyz'],d['quads'],d[key+'_node']
    tri=np.vstack([q[:,[0,1,2]],q[:,[0,2,3]]])
    for sign in [-1,1]:
        u=x[:,2]
        v=sign*np.hypot(*x[:,:2].T)
        ax.tripcolor(u,v,tri,f,shading='gouraud',cmap=cm,vmin=lim[0],vmax=lim[1])
        if num==7: ax.tricontour(u,v,tri,f,levels=[0],colors='black',linewidths=1.4)
    ax.set(xlim=xlim,ylim=ylim,aspect='equal')
    write(fig,f'{num:02}_'+key)

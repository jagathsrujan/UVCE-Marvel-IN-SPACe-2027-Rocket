"""One axial pressure series per body. Exclude fins by using the mid-gap cut."""
from gallery import *
fig=frame('CFD   /   13','Pressure along the body','Mid-gap wall nodes   •   143 m/s   •   0° incidence   •   5% inlet turbulence','The pressure coefficient divides gauge pressure by 12,525 Pa. The flat rear face is excluded from the profile.')
ax=fig.add_axes([.111,.212,.802,.495])
with (base/'Pressure_profiles.csv').open('w',newline='') as stream:
    writer=csv.writer(stream)
    writer.writerow(['case','axial_m','radius_m','gauge_Pa','Cp'])
    for tag,col,style,label in [('reference',ink,'-','Baseline SST'),('refined','#ed662f','--','Refined SST'),('epsilon2',teal,':','Realizable k–ε')]:
        d=np.load(c/(tag+'_rocket.npz'))
        x,y,z=d['xyz'].T
        ids=np.where((abs(x-y)<1e-6)&(z<1.65599))[0]
        ids=ids[np.unique(z[ids],return_index=True)[1]]  # collapse shared partition nodes
        assert len(ids)>60 and np.all(np.diff(z[ids])>0)
        p=d['pressure_node'][ids]
        cp=p/(.5*1.225*143**2)
        for j,k in enumerate(ids): writer.writerow([tag,z[k],np.hypot(x[k],y[k]),p[j],cp[j]])
        ax.plot(z[ids],cp,color=col,ls=style,label=label,linewidth=2.8)
ax.axvline(.25,color='#668594',alpha=.65,ls='--')
ax.text(.268,.4,'Nose shoulder',fontsize=14,color=ink)
ax.set(xlim=(0,1.656))
ax.set_xlabel('Distance from nose (m)',fontsize=16,labelpad=9)
ax.set_ylabel('Pressure coefficient',fontsize=16,labelpad=9)
ax.spines[:].set_visible(False)
ax.grid(axis='y',alpha=.25)
ax.tick_params(labelsize=14)
ax.legend(loc='upper right',frameon=False,fontsize=15)
write(fig,'13_Pressure_profile')

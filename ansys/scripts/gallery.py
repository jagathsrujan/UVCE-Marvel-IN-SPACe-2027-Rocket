"""Reconstruct the symmetric exterior and render raw Fluent/MAPDL fields."""
from plots import *
import csv,json,re
base=Path('../results/extended')
base.mkdir(exist_ok=True)
c=Path('comparison')
ink='#102e49'
teal='#007870'
def frame(name,title,subtitle,foot):
    fig=plt.figure(figsize=(16,9),dpi=120)
    fig.text(.052,.923,'UVCE MARVEL    /    IN-SPACe 2027                                         ANSYS STUDENT    /    2026 R1',fontsize=14,weight='bold',color=teal)
    fig.text(.95,.923,name,ha='right',fontsize=14,weight='bold',color=teal)
    fig.text(.05,.833,title,fontsize=32,weight='bold',color=ink)
    fig.text(.052,.773,subtitle,fontsize=16,color='#455a71')
    fig.text(.052,.05,foot,fontsize=14,color='#384d63')
    return fig
def field(fig,unit,lim,cmap='turbo',fmt='%.1f'):
    bar=fig.add_axes([.865,.19,.017,.49])
    fig.colorbar(mpl.cm.ScalarMappable(norm=mpl.colors.Normalize(*lim),cmap=cmap),cax=bar,ticks=np.linspace(*lim,6),format=fmt)
    bar.tick_params(labelsize=13,length=0,pad=10)
    bar.set_title(unit,pad=15,fontsize=15,weight='bold')
    ax=fig.add_axes([.038,.12,.79,.60])
    ax.axis('off')
    return ax
def write(fig,name):
    fig.savefig(base/(name+'.png'),dpi=120)
    plt.close(fig)
def exterior(d,f):
    x,q=d['xyz'],d['quads']
    points,faces=[],[]
    for j in range(4):
        t=j*np.pi/2
        for side in [1,-1]:
            u,v,w=x.T
            faces.append(q+len(points)*len(x))
            points.append(np.c_[w,u*np.cos(t)-side*v*np.sin(t),u*np.sin(t)+side*v*np.cos(t)])
    mesh=pv.PolyData(np.vstack(points),np.c_[np.full(8*len(q),4),np.vstack(faces)])
    mesh['field']=np.tile(f,8)
    return mesh
def surface():
    d=np.load('rocket.npz')
    lim=(-3.5,9.5)
    mesh=exterior(d,d['values']/1000)
    fig=frame('CFD   /   01','Where pressure builds on the airframe','143 m/s   •   0° incidence   •   SST k–ω   •   Gauge pressure on the clean exterior','Mirrored sector, viewed from the front and rear. The 2 mm slip core leaves out the stagnation point.')
    ax=field(fig,'kPa',lim,'coolwarm')
    ax.remove()
    for x,direction,label in [(.036,[-1,.12,.06],'Nose view'),(.436,[1,.12,.06],'Base view')]:
        ax=fig.add_axes([x,.18,.39,.53])
        ax.axis('off')
        render(ax,mesh,direction,[0,0,1],lim,'coolwarm')
        fig.text(x+.195,.13,label,ha='center',fontsize=16,weight='bold',color=ink)
    write(fig,'01_End_views')
    fig=frame('CFD   /   02','Fin and base pressure','143 m/s   •   0° incidence   •   Rear quarter view   •   Gauge pressure','The color range is narrowed to show pressure changes near the fins. End colors include values beyond the limits.')
    lim=(-2.5,2.5)
    ax=field(fig,'kPa',lim,'coolwarm')
    render(ax,mesh.clip(normal='x',origin=(1.14,0,0),invert=False),[.65,-1,.52],[0,0,1],lim,'coolwarm')
    write(fig,'02_Aft_pressure')
def structure(part,caption,name,fin=False):
    r=reader.read_binary(part+'.rst')
    d=np.load(('P12_Tr' if fin else 'P06')+'.npz')
    p=d['p']
    ids,u=r.nodal_solution(r.nsets-1)
    vm=r.principal_nodal_stress(r.nsets-1)[1][:,4]
    mag=np.linalg.norm(u,axis=1)
    rf,_,dof=r.nodal_reaction_forces(r.nsets-1)
    print(part,r.time_values,np.bincount(dof,rf),np.nanmax(vm),mag.max(),276/np.nanmax(vm),p[np.nanargmax(vm)])
    assert np.all(ids==np.arange(1,len(p)+1))
    idx,inv=np.unique(d['surf'][:,:3].flatten(),return_inverse=True)
    mesh=pv.PolyData((p+u if fin else p)[idx],np.c_[np.full(len(inv)//3,3),inv.reshape(-1,3)])
    mesh['field']=(vm if fin else mag)[idx]
    lim=(0,np.nanmax(vm) if fin else mag.max())
    if fin:
        fig=frame('FEA   /   02',caption,'215.2 N   •   Large-deflection solution   •   True scale 1×   •   6061-T6 aluminum',f'Peak von Mises stress   {lim[1]:.2f} MPa      |      Fixed tab and bolt holes. Local stresses depend on the support model.')
        ax=field(fig,'MPa',lim)
        render(ax,mesh,[.05,1,.20],[0,0,-1],lim)
    else:
        fig=frame('FEA   /   01',caption,'3,522 N   •   Forward view   •   Total displacement shown on undeformed geometry',f'Maximum displacement   {lim[1]:.3f} mm      |      Blue areas around the four fixed bores indicate restrained motion.')
        ax=field(fig,'mm',lim,fmt='%.3f')
        render(ax,mesh,[0,0,-1],[0,1,0],lim)
    write(fig,name)
if __name__=='__main__':
    surface()
    structure('P06','Flange displacement between supports','03_Flange_face')
    if Path('large.rst').exists(): structure('large','Fin stress under transverse loading','04_Fin_stress',True)

import os,sys
from pathlib import Path
import numpy as np
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import pyvista as pv
from ansys.mapdl import reader
os.chdir(Path(__file__).resolve().parents[1]/'scratch')
def plate(i,title,subtitle,foot,unit,limits,cmap='turbo'):
    fig=plt.figure(figsize=(16,9),dpi=120)
    fig.text(.055,.91,f'UVCE MARVEL    /    IN-SPACe 2027                                      ANSYS STUDENT    /    2026 R1                                  {i:02d}    /    04',fontsize=14,color='#007871',weight='bold')
    fig.text(.052,.814,title,fontsize=33,color='#132e49',weight='bold')
    fig.text(.055,.758,subtitle,fontsize=16,color='#455a71')
    fig.text(.055,.053,foot,fontsize=14,color='#394d66')
    bar=fig.add_axes([.866,.19,.018,.47])
    fig.colorbar(mpl.cm.ScalarMappable(norm=mpl.colors.Normalize(*limits),cmap=cmap),cax=bar,ticks=np.linspace(*limits,6),format='%.2f' if limits[1]<1000 else '%.0f')
    bar.tick_params(labelsize=13,length=0,pad=10)
    bar.set_title(unit,pad=15,fontsize=15,weight='bold')
    ax=fig.add_axes([.035,.114,.79,.61])
    ax.axis('off')
    return fig,ax
def render(ax,mesh,direction,up,limits,cmap='turbo'):
    view=pv.Plotter(off_screen=True,window_size=[2528,1098])
    view.set_background('white')
    view.add_mesh(mesh,scalars='field',clim=limits,cmap=cmap,show_scalar_bar=False,lighting=False)
    view.enable_parallel_projection()
    view.view_vector(direction,viewup=up)
    view.reset_camera()
    view.camera.zoom(1.13)
    im=view.screenshot(return_img=True)
    view.close()
    yy,xx=np.where((im[:,:,:3]<245).any(-1))
    print('frame bounds',xx.min(),xx.max(),yy.min(),yy.max())
    ax.imshow(im[yy.min():yy.max()+1,xx.min():xx.max()+1])
def save(fig,name):
    fig.savefig('../results/images/'+name+'.png',dpi=120)
    plt.close(fig)
def structural():
    for part in ['P06','P12_Tr']:
        r=reader.read_binary(part+'.rst')
        d=np.load(part+'.npz')
        p=d['p']
        ids,u=r.nodal_solution(0)
        assert np.all(ids==np.arange(1,len(p)+1))
        vm=r.principal_nodal_stress(0)[1][:,4]
        disp=np.linalg.norm(u,axis=1)
        rf,nid,dof=r.nodal_reaction_forces(0)
        print(part,'reaction',np.bincount(dof,rf),'vm',np.nanmax(vm),'p99',np.nanpercentile(vm,99),'SF',276/np.nanmax(vm),'peak at',p[np.nanargmax(vm)],'max mm',disp.max(),'tip',disp[p[:,0]>342.49].max(initial=0))
        tri=d['surf'][:,:3]
        fin=part!='P06'
        idx,inv=np.unique(tri.flatten(),return_inverse=True)
        mesh=pv.PolyData((p+u if fin else p)[idx],np.c_[np.full(len(tri),3),inv.reshape(-1,3)])
        mesh['field']=(disp if fin else vm)[idx]
        assert np.isfinite(mesh['field']).all()
        lim=(0,disp.max() if fin else np.nanmax(vm))
        if fin:
            fig,ax=plate(2,'Fin  /  Total deformation','FEA-02A     •     215.2 N transverse gust load     /     6061-T6 aluminum     /     True displacement scale 1×',f'Tip displacement   {lim[1]:.2f} mm      |      Fixed tab at left. Linear response requires a large-deflection check.','mm',lim)
            render(ax,mesh,[.25,1,.9],[0,0,-1],lim)
            save(fig,'02_Fin_Deformation')
        else:
            fig,ax=plate(1,'Thrust flange  /  von Mises stress','FEA-01     •     3,522 N axial bearing load     /     6061-T6 aluminum     /     Undeformed geometry',f'Peak   {lim[1]:.1f} MPa      |      The four fixed bores concentrate stress. Local peaks depend on how the bolts are modeled.','MPa',lim)
            render(ax,mesh,[1,.55,-.88],[0,0,-1],lim)
            save(fig,'01_Thrust_Flange_Stress')
if __name__=='__main__': structural()

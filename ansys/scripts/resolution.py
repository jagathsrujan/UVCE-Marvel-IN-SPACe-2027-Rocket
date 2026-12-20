from gallery import *
def resolution(tag):
    d=np.load(c/(tag+'_rocket.npz'))
    q=d['quads']
    v=d['xyz'][q].astype(float)
    y=d['y-plus']
    areas=np.linalg.norm(np.cross(v[:,2]-v[:,0],v[:,3]-v[:,1]),axis=1)/2
    area_pct=100*areas[(y>=30)&(y<=80)].sum()/areas.sum()
    print(tag,area_pct,np.percentile(y,[0,50,100]))
    return exterior(d,d['y-plus_node']),area_pct
fig=frame('CFD   /   11','Near-wall mesh refinement','143 m/s   •   5% inlet turbulence   •   SST k–ω   •   Target y⁺ from 30 to 80','Color shows interpolated y⁺. Percentages use the areas of individual wall faces. A two-mesh check cannot prove independence.')
lim=(0,200)
ax=field(fig,'y⁺',lim,'viridis','%.0f')
ax.remove()
for left,tag,title in [(.035,'reference','177,508 cells'),(.445,'refined','249,320 cells')]:
    mesh,pct=resolution(tag)
    ax=fig.add_axes([left,.29,.39,.35])
    ax.axis('off')
    render(ax,mesh,[.1,-1,.35],[0,0,1],lim,'viridis')
    fig.text(left+.195,.665,title,fontsize=17,color=ink,weight='bold',ha='center')
    fig.text(left+.195,.205,f'{pct:.1f}% of wall area in target range',fontsize=16,color=teal,weight='bold',ha='center')
fig.text(.055,.114,'Values above 200 use the top color.',color=ink,fontsize=13)
write(fig,'11_Wall_resolution')
fig=frame('FEA   /   12','Fin bending from root to tip','215.2 N applied in +Y   •   Peak nodal displacement in 3 mm bands   •   Positive values follow the load','The linear and large-deflection curves nearly coincide. Both models use the same idealized restraint and fixed load direction.')
ax=fig.add_axes([.108,.213,.79,.482])
p=np.load('P12_Tr.npz')['p']
for name,style,color,lab in [('P12_Tr','-',ink,'Linear'),('large','--','#e56825','Large deflection')]:
    r=reader.read_binary(name+'.rst')
    ids,u=r.nodal_solution(r.nsets-1)
    assert np.all(ids==np.arange(1,len(p)+1))
    x,y=[],[]
    for a,b in zip(np.arange(49,343,3),np.arange(52,346,3)):
        sel=(p[:,0]>=a)&(p[:,0]<b)
        if sel.any():
            best=np.argmax(u[sel,1])
            x.append(p[sel][best,0])
            y.append(u[sel][best,1])
    ax.plot(x,y,style,color=color,label=lab,linewidth=3)
    print(name,max(y),u[p[:,0]>342.49,1].max())
ax.set_xlim(49,343)
ax.set_ylim(0,12)
ax.set_xticks([49,82.5,150,200,250,300,342.5])
ax.set_xlabel('Radial position X (mm)',fontsize=16,labelpad=9)
ax.set_ylabel('Displacement Y (mm)',fontsize=16,labelpad=9)
ax.axvspan(49,69,color='#dae6ec')
ax.axvline(82.5,color=teal,ls=':')
ax.text(85,8,'Body radius',color=teal,fontsize=14)
ax.spines[:].set_visible(False)
ax.grid(axis='y',alpha=.24)
ax.tick_params(labelsize=14)
ax.legend(loc='upper left',bbox_to_anchor=(.22,1),fontsize=15,frameon=False)
write(fig,'12_Fin_bending')

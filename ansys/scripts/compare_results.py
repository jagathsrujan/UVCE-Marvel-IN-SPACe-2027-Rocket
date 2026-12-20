from gallery import *
rows=[]
for tag,label in [('reference','Baseline SST'),('quiet','1% turbulence'),('constant','Constant density'),('epsilon','Realizable k–ε'),('refined','Refined SST')]:
    if tag=='epsilon' and (c/'epsilon2.json').exists(): tag='epsilon2'
    if not (c/(tag+'.json')).exists(): continue
    d=np.load(c/(tag+'_rocket.npz'))
    hist=np.loadtxt('drag.out' if tag=='reference' else c/(tag+'.out'),skiprows=3)
    log=Path('../logs')/('flow.log' if tag=='reference' else tag+'.trn')
    lines=[l.split() for l in log.read_text(errors='replace').splitlines() if re.match(r'^\s*\d+\s+\d\.\d+e[-+]\d+',l) and len(l.split())>=10]
    line=lines[-1]
    print(tag,line)
    assert int(line[0])==hist[-1,0]
    res=max(map(float,line[1:8]))
    f=hist[-50:,1]*8
    force=json.loads((c/(tag+'.json')).read_text())[0]['axial'][0]*8
    assert abs(force-f[-1])<.001
    drift=max(abs(f/f.mean()-1))*100
    p=d['pressure']
    v=d['xyz'][d['quads']].astype(float)
    da=np.cross(v[:,2]-v[:,0],v[:,3]-v[:,1])/2
    press=-8*np.dot(da[:,2],p)
    area=np.pi*.0825**2
    q=.5*1.225*143**2
    cd=force/(q*area)
    status='CONVERGED' if res<1e-4 and drift<=.2 and len(f)==50 else 'INCONCLUSIVE'
    y=d['y-plus']
    areas=np.linalg.norm(da,axis=1)
    within=100*areas[(y>=30)&(y<=80)].sum()/areas.sum()
    rows.append(dict(wall_area_in_target_pct=within,case=tag,model=label,velocity_m_s=143,alpha_deg=0,cells=249320 if tag=='refined' else 177508,area_m2=area,drag_N=force,Cd=cd,pressure_N=press,remainder_N=force-press,peak_Pa=float(p.max()),iterations=int(line[0])-(0 if tag in ['reference','refined'] else 457),max_residual=res,drift_pct=drift,status=status))
    print(rows[-1])
with (base/'CFD_comparison.csv').open('w',newline='',encoding='utf-8-sig') as f:
    writer=csv.DictWriter(f,fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)
fig=frame('CFD   /   08','Drag sensitivity at 143 m/s','One variable changes per run   •   0° incidence   •   Full vehicle forces','Pressure comes from wall-face integration. The remainder includes wall shear and numerical integration error.')
ax=fig.add_axes([.235,.25,.62,.435])
for i,row in enumerate(rows):
    p=row['pressure_N']
    f=row['drag_N']
    ax.barh(i,p,.54,color=teal)
    ax.barh(i,f-p,.54,left=p,color='#224e78')
    for x,label in [(p/2,f'{p:.1f} N'),((p+f)/2,f'{f-p:.1f} N')]:
        ax.text(x,i,label,ha='center',va='center',fontsize=15,color='white',weight='bold')
    ax.text(f+1,i,f'{f:.2f} N',va='center',color=ink,weight='bold',fontsize=15)
ax.set_yticks(range(len(rows)),[r['model']+(' *' if r['status']!='CONVERGED' else '') for r in rows])
ax.invert_yaxis()
ax.set_xlim(0,max(r['drag_N'] for r in rows)*1.17)
ax.spines[:].set_visible(False)
ax.tick_params(length=0,labelsize=14,colors=ink,pad=12)
ax.set_xticks([])
fig.text(.24,.705,'■   Pressure',fontsize=15,color=teal,weight='bold')
fig.text(.53,.705,'■   Remaining force',fontsize=15,color='#224e78',weight='bold')
if any(r['status']!='CONVERGED' for r in rows): fig.text(.06,.145,'*   Inconclusive. Treat this row as a solver snapshot.',color='#a14816',fontsize=15)
write(fig,'08_Drag_comparison')

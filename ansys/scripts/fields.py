from ansys.fluent.core import SurfaceFieldDataRequest as Geo,ScalarFieldDataRequest as Scalar
get=s.fields.field_data.get_field_data
for zone,field in [('rocket','pressure'),('diagonal','velocity-magnitude')]:
    geo=get(Geo(surfaces=[zone],data_types=[pf.SurfaceDataType.Vertices,pf.SurfaceDataType.FacesConnectivity]))[zone]
    values=get(Scalar(surfaces=[zone],field_name=field,node_value=True))[zone]
    raw=get(Scalar(surfaces=[zone],field_name=field,node_value=False))[zone]
    print(zone,geo.vertices.shape,len(geo.connectivity),np.shape(values),np.min(raw),np.max(raw))
    np.savez(zone,xyz=geo.vertices,quads=np.array(geo.connectivity),values=values,raw=raw)
# Sector integration and 50-iteration stability check
hist=np.loadtxt('drag.out',skiprows=3)
force=8*hist[-50:,1]
area=np.pi*0.0825**2
q=0.5*1.225*143**2
mach=143/np.sqrt(1.4*287.05*288.15)
cd=force[-1]/(area*q)
wall=np.load('rocket.npz')
vtx=wall['xyz'][wall['quads']].astype(float)
avec=np.cross(vtx[:,2]-vtx[:,0],vtx[:,3]-vtx[:,1])/2
pressure_drag=-8*np.dot(avec[:,2],wall['raw'])
print('step, N, Cd, deviation %, delta vs .37 and .38 %, peak gauge Pa, pressure drag N, Mach, stagnation Pa')
print(hist[-1,0],force[-1],cd,100*max(abs(force/force.mean()-1)),100*(cd/np.array([.37,.38])-1),wall['raw'].max(),pressure_drag,mach,101325*((1+.2*mach**2)**3.5-1))

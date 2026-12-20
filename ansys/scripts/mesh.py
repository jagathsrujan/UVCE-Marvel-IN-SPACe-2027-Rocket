# Run inside Mechanical 2026 R1, with source, target and size defined by driver
Model.GeometryImportGroup.AddGeometryImport().Import(source,GeometryImportPreference.Format.Automatic,Ansys.ACT.Mechanical.Utilities.GeometryImportPreferences())
body=Model.Geometry.GetChildren(DataModelObjectCategory.Body,True)[0]
print(body.Name,body.Volume)
mesh=Model.Mesh
mesh.ElementSize=Quantity(str(size)+' [mm]')
mesh.ElementOrder=ElementOrder.Quadratic
sel=ExtAPI.SelectionManager.CreateSelectionInfo(SelectionTypeEnum.GeometryEntities)
sel.Ids=[body.GetGeoBody().Id]
method=mesh.AddAutomaticMethod()
method.Location=sel
method.Method=MethodType.AllTriAllTet
mesh.GenerateMesh()
md=ExtAPI.DataModel.MeshDataByName('Global')
print(md.Unit,md.NodeCount,md.ElementCount)
if md.NodeCount<115000 and md.ElementCount<128000:
    with open(target,'w') as f:
        f.write(str(md.Unit)+'\n')
        for n in md.Nodes:
            f.write('%d %.12g %.12g %.12g\n'%(n.Id,n.X,n.Y,n.Z))
        f.write('elements\n')
        for e in md.Elements:
            f.write(' '.join(map(str,e.NodeIds))+'\n')

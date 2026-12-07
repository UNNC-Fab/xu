import bpy, os, struct, json
from mathutils import Vector
base=os.path.dirname(os.path.abspath(__file__))
out=os.path.join(base,'exports','fusion');os.makedirs(out,exist_ok=True)
bpy.ops.wm.open_mainfile(filepath=os.path.join(base,'models','UNNC_Robot_HeadBody.blend'))
bpy.ops.object.select_all(action='DESELECT')
model=bpy.data.collections['ROBOT | Head and Body']
objects=[o for o in model.all_objects if o.type in {'MESH','CURVE'}]
for o in objects:o.select_set(True)
bpy.context.view_layer.objects.active=objects[0]
bpy.ops.object.convert(target='MESH')
objects=list(bpy.context.selected_objects)
kwargs=dict(export_selected_objects=True,global_scale=1000,forward_axis='Y',up_axis='Z')
bpy.ops.wm.obj_export(filepath=os.path.join(out,'Robot_HeadBody_mm.obj'),export_materials=True,**kwargs)
bpy.ops.wm.stl_export(filepath=os.path.join(out,'Robot_HeadBody_mm.stl'),ascii_format=False,apply_modifiers=True,**kwargs)
# Verify the actual exported binary STL bounds and triangle count.
path=os.path.join(out,'Robot_HeadBody_mm.stl')
with open(path,'rb') as f:
    f.read(80);count=struct.unpack('<I',f.read(4))[0]
    lo=[float('inf')]*3;hi=[float('-inf')]*3
    for _ in range(count):
        vals=struct.unpack('<12fH',f.read(50))
        for v in (vals[3:6],vals[6:9],vals[9:12]):
            for i in range(3):lo[i]=min(lo[i],v[i]);hi[i]=max(hi[i],v[i])
report={'triangles':count,'bounds_min_mm':lo,'bounds_max_mm':hi,'dimensions_mm':[b-a for a,b in zip(lo,hi)]}
assert abs(report['dimensions_mm'][0]-700)<.01,report
with open(os.path.join(out,'export_check.json'),'w') as f:json.dump(report,f,indent=2)
with open(os.path.join(out,'README.txt'),'w',encoding='utf-8') as f:
    f.write('Fusion import: Insert > Insert Mesh. Choose units: Millimeter (mm).\nBase maximum width: 700 mm. Shoulder section width: 550 mm.\nOBJ preserves separate object names; keep MTL next to OBJ. Fusion appearance import may vary.\nSTL contains geometry only. Both are mesh representations, not STEP/NURBS/parametric solids.\nIncludes head/body details; excludes studio floor, lights and cameras.\nSource: saved UNNC_Robot_HeadBody.blend; live unsaved edits are not included.\nOverlapping decorative parts are not boolean-unioned; no wall thickness is designed.\n')
print('EXPORT_CHECK',json.dumps(report))

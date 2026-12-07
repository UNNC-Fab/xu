import bpy, math, os, json
from mathutils import Vector, Quaternion
from math import sin, cos, pi
ROOT=os.path.dirname(os.path.abspath(__file__))
OUT=os.path.join(ROOT,'models')
RENDERS=os.path.join(ROOT,'assets','renders')
os.makedirs(OUT,exist_ok=True)
os.makedirs(RENDERS,exist_ok=True)
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete(use_global=False)
for c in list(bpy.data.collections):
    if c.name!='Collection': bpy.data.collections.remove(c)
root=bpy.data.collections['Collection']; root.name='ROBOT | Head and Body'
def mat(name,c,metal=0,rough=.35,emit=0):
    m=bpy.data.materials.new(name); m.diffuse_color=(*c,1); m.use_nodes=True
    p=m.node_tree.nodes.get('Principled BSDF'); p.inputs['Base Color'].default_value=(*c,1); p.inputs['Metallic'].default_value=metal; p.inputs['Roughness'].default_value=rough
    if emit: p.inputs['Emission Color'].default_value=(*c,1); p.inputs['Emission Strength'].default_value=emit
    return m
ivory=mat('Porcelain | warm ivory',(.83,.79,.69),.12,.28)
white=mat('Trim | pearl',(.95,.91,.8),.15,.23)
black=mat('Visor | midnight glass',(.008,.012,.022),.35,.16)
gold=mat('Beak | warm yellow',(.94,.60,.12),.15,.3)
pink=mat('Cheeks | coral',(.68,.27,.22),0,.46)
light=mat('Warm luminous details',(1,.80,.38),0,.28,3)
screen=mat('Display | ice blue',(.31,.56,.78),.1,.25,.25)
blue=mat('Tile blue',(.12,.35,.61),0,.4)
purple=mat('Tile purple',(.36,.27,.62),0,.4)
teal=mat('Tile teal',(.12,.44,.46),0,.4)
ink=mat('Display graphics',(.77,.94,1),0,.4,.6)
def mesh(name,vs,fs,ma):
    me=bpy.data.meshes.new(name); me.from_pydata(vs,[],fs); me.update()
    ob=bpy.data.objects.new(name,me); root.objects.link(ob); ob.data.materials.append(ma)
    for f in me.polygons:f.use_smooth=True
    return ob
def sp(v,e):return math.copysign(abs(v)**e,v)
def smooth_profile(rings):
    if len(rings)>40:return rings
    zs=[r[0] for r in rings]; hs=[b-a for a,b in zip(zs,zs[1:])]; slopes=[]
    for col in (1,2):
        ys=[r[col] for r in rings]; ds=[(b-a)/h for a,b,h in zip(ys,ys[1:],hs)];ms=[ds[0]]
        for k in range(1,len(ys)-1):
            if ds[k-1]*ds[k]<=0:ms.append(0)
            else:
                w1=2*hs[k]+hs[k-1];w2=hs[k]+2*hs[k-1];ms.append((w1+w2)/(w1/ds[k-1]+w2/ds[k]))
        ms.append(ds[-1]);slopes.append(ms)
    result=[]
    for k,h in enumerate(hs):
        for j in range(8):
            t=j/8;row=[zs[k]+t*h]
            for col,ms in zip((1,2),slopes):row.append((2*t**3-3*t*t+1)*rings[k][col]+(t**3-2*t*t+t)*h*ms[k]+(-2*t**3+3*t*t)*rings[k+1][col]+(t**3-t*t)*h*ms[k+1])
            result.append(tuple(row))
    return result+[rings[-1]]
def loft(name,rings,ma,n=128,exp=1):
    rings=smooth_profile(rings)
    vs=[(rx*sp(cos(2*pi*j/n),exp),ry*sp(sin(2*pi*j/n),exp),z) for z,rx,ry in rings for j in range(n)]
    fs=[]
    for k in range(len(rings)-1):
        for j in range(n):fs.append((k*n+j,k*n+(j+1)%n,(k+1)*n+(j+1)%n,(k+1)*n+j))
    fs.extend([tuple(reversed(range(n))),tuple((len(rings)-1)*n+j for j in range(n))])
    return mesh(name,vs,fs,ma)
def uv(name,loc,scale,ma):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=32,location=loc); o=bpy.context.object; o.name=name; o.scale=scale; o.data.materials.append(ma)
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    for p in o.data.polygons:p.use_smooth=True
    return o
def curve(name,pts,r,ma):
    cu=bpy.data.curves.new(name,'CURVE');cu.dimensions='3D';cu.resolution_u=16;cu.bevel_depth=r;cu.bevel_resolution=4
    s=cu.splines.new('POLY');s.points.add(len(pts)-1)
    for p,co in zip(s.points,pts):p.co=(*co,1)
    o=bpy.data.objects.new(name,cu);root.objects.link(o);o.data.materials.append(ma);return o
bodyrings=[(.065,.294,.211),(.073,.31,.219),(.095,.318,.225),(.14,.316,.224),(.20,.307,.218),(.30,.292,.209),(.40,.279,.201),(.50,.268,.192),(.55,.275,.188),(.575,.258,.179),(.59,.225,.159),(.595,.15,.12)]
body=loft('BODY | shoulder 550 mm',bodyrings,ivory,exp=.65)
body['shoulder_width_m']=.55;body['design_stage']='Exterior concept; no wall thickness or mounting structure'
base=loft('BASE | maximum width 700 mm',[(.012,.316,.232),(.017,.337,.244),(.025,.35,.252),(.038,.35,.252),(.052,.340,.246),(.075,.327,.236),(.091,.324,.233)],white,exp=.65)
loft('BASE | upper tier',[(.087,.321,.232),(.093,.328,.236),(.102,.326,.234),(.125,.317,.228)],ivory,exp=.65)
loft('BODY | lower light band',[(.13,.319,.227),(.136,.3195,.2275),(.143,.319,.227)],light,exp=.65)
loft('BODY | lower pearl trim',[(.118,.317,.226),(.123,.319,.227),(.13,.318,.227)],white,exp=.65)
loft('NECK | collar',[(.584,.17,.13),(.588,.20,.146),(.602,.20,.146),(.612,.18,.14)],white,exp=.85)
# Rounded rectangular head: dense superellipsoid rings preserve the broad forehead and soft chin.
hr=[]
for i in range(65):
    a=-pi/2+pi*i/64;fac=max(0.0001,abs(cos(a))**.63)
    hr.append((.755+.155*sp(sin(a),.75),.246*fac,.181*fac))
head=loft('HEAD | rounded ivory shell',hr,ivory,exp=.72)
def head_y(x,z):
    zz=min(.9999,abs((z-.755)/.155));ss=zz**(1/.75);cc=math.sqrt(max(.00001,1-ss*ss));rx=.246*cc**.63;ry=.181*cc**.63
    return -ry*max(.00001,1-min(.99999,abs(x/rx))**(2/.72))**(.72/2)
def patch(name,cx,cz,w,h,taper,ma,surf,bulge=0):
    # concentric rounded-rectangle rings with a regular quad surface
    vs=[(cx,surf(cx,cz)-bulge,cz)];n=128;count=16
    for k in range(1,count+1):
        f=k/count
        for j in range(n):
            a=2*pi*j/n;zz=sp(sin(a),.42)*h/2*f;xx=sp(cos(a),.42)*w/2*f*(1+taper*zz/(h/2))
            x=cx+xx;z=cz+zz;vs.append((x,surf(x,z)-bulge*(1-f*f),z))
    fs=[(0,1+j,1+(j+1)%n) for j in range(n)]
    for k in range(count-1):
        a=1+k*n;b=a+n
        for j in range(n):fs.append((a+j,b+j,b+(j+1)%n,a+(j+1)%n))
    ob=mesh(name,vs,fs,ma);s=ob.modifiers.new('Backing thickness','SOLIDIFY');s.thickness=.003;return ob
patch('FACE | pearl visor rim',0,.784,.421,.151,0,white,lambda x,z:head_y(x,z)-.002,.008)
patch('FACE | black curved visor',0,.786,.397,.129,0,black,lambda x,z:head_y(x,z)-.008,.012)
for cx in [-.112,.112]:
    pts=[]
    for i in range(41):
        a=pi*i/40;x=cx+.030*cos(a);z=.789+.026*sin(a);pts.append((x,head_y(x,z)-.027,z))
    curve('EYE | smiling arc',pts,.004,light)
for x in [-.177,.177]:uv('CHEEK | blush',(x,head_y(x,.714)-.005,.714),(.027,.006,.016),pink)
uv('BEAK | upper bill',(0,-.195,.727),(.086,.053,.024),gold)
uv('BEAK | lower lip',(0,-.205,.710),(.067,.038,.013),gold)
for x in [-.018,.018]:uv('BEAK | nostril',(x,-.231,.744),(.003,.002,.0016),ivory)
for x in [-.245,.245]:
    uv('EAR | side pearl pod',(x,0,.755),(.012,.062,.068),white)
    uv('EAR | golden inset',(x*1.039,-.003,.755),(.004,.046,.052),gold)
# Crest swept rearwards, modeled as a softly tapering leaf.
vs=[];fs=[]
for k in range(33):
    t=k/32;rr=max(.001,sin(pi*t)**.65);x=.012+.055*t;y=.012+.025*t;z=.892+.073*t
    for j in range(48):
        a=2*pi*j/48;vs.append((x+.043*rr*cos(a),y+.030*rr*sin(a),z))
for k in range(32):
    for j in range(48):fs.append((k*48+j,k*48+(j+1)%48,(k+1)*48+(j+1)%48,(k+1)*48+j))
fs.extend([tuple(reversed(range(48))),tuple(32*48+j for j in range(48))]);mesh('CREST | swept ivory tuft',vs,fs,white)
uv('CREST | small tuft',(.063,.035,.903),(.028,.025,.021),ivory)
def bs(x,z):
    rs=smooth_profile(bodyrings)
    for a,b in zip(rs,rs[1:]):
        if a[0]<=z<=b[0]:
            t=(z-a[0])/(b[0]-a[0]);rx=a[1]*(1-t)+b[1]*t;ry=a[2]*(1-t)+b[2]*t
            return -ry*max(.001,1-abs(x/rx)**(2/.65))**(.65/2)-.003
    return -.2
patch('CHEST | inset pearl surround',0,.377,.444,.324,-.18,white,lambda x,z:bs(x,z)-.001)
patch('CHEST | graphite display bezel',0,.426,.388,.224,-.20,black,lambda x,z:bs(x,z)-.009)
patch('CHEST | blue display',0,.427,.357,.194,-.20,screen,lambda x,z:bs(x,z)-.014)
for idx,(cx,ma) in enumerate([(-.112,blue),(0,purple),(.112,teal)]):
    patch('SCREEN | science tile '+str(idx+1),cx,.432,.084,.083,0,ma,lambda x,z:bs(x,z)-.019)
def graphic(name,xzs):return curve(name,[(x,bs(x,z)-.025,z) for x,z in xzs],.0025,ink)
graphic('ICON | flask',[(-.124,.460),(-.100,.460),(-.105,.460),(-.105,.442),(-.091,.413),(-.133,.413),(-.119,.442),(-.119,.460)])
graphic('ICON | microscope',[(.018,.410),(-.021,.410),(-.021,.419),(.008,.419),(.018,.433),(.004,.448),(-.006,.443),(.009,.427)])
graphic('ICON | eyepiece',[(.004,.448),(-.004,.460),(-.013,.453),(-.006,.443)])
for a,b in [((.093,.425),(.112,.444)),((.112,.444),(.132,.434)),((.112,.444),(.119,.461))]:graphic('ICON | molecule bond',[a,b])
for x,z in [(.093,.425),(.112,.444),(.132,.434),(.119,.461)]:uv('ICON | molecule node',(x,bs(x,z)-.026,z),(.006,.002,.006),ink)
uv('CHEST | round badge',(0,bs(0,.297)-.014,.297),(.021,.004,.021),gold)
uv('CHEST | badge pearl',(0,bs(0,.297)-.018,.297),(.018,.003,.018),white)
graphic('BADGE | clock hands',[(0,.308),(0,.297),(.008,.303)])
# Collections separate editable model and presentation objects.
studio=bpy.data.collections.new('STUDIO | cameras and lighting');bpy.context.scene.collection.children.link(studio)
def move_studio(o):
    for c in list(o.users_collection):c.objects.unlink(o)
    studio.objects.link(o)
floor=mat('Studio | lavender grey',(.25,.235,.27),0,.8)
bpy.ops.mesh.primitive_plane_add(size=200);o=bpy.context.object;o.name='Studio floor';o.data.materials.append(floor);o.location.z=.005;move_studio(o)
def camera(name,loc,target,ortho):
    bpy.ops.object.camera_add(location=loc);o=bpy.context.object;o.name=name;o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler();o.data.type='ORTHO';o.data.ortho_scale=ortho;move_studio(o);return o
cam=camera('Camera | portrait three quarter',(1.15,-2.6,1.18),(0,0,.49),1.18)
front=camera('Camera | front elevation',(0,-3,.49),(0,0,.49),1.13)
for name,loc,power,size in [('Key',(-1.2,-1.5,2),140,1.5),('Fill',(1,-.8,1.3),80,1),('Rim',(.3,1,1.8),180,1.2)]:
    bpy.ops.object.light_add(type='AREA',location=loc);o=bpy.context.object;o.name=name;o.data.energy=power;o.data.shape='DISK';o.data.size=size;o.rotation_euler=(Vector((0,0,.5))-o.location).to_track_quat('-Z','Y').to_euler();move_studio(o)
s=bpy.context.scene;s.unit_settings.system='METRIC';s.unit_settings.length_unit='CENTIMETERS';s.unit_settings.scale_length=1
s.camera=cam;s.render.engine='CYCLES';s.cycles.samples=40;s.cycles.use_denoising=True;s.render.resolution_x=900;s.render.resolution_y=1050;s.render.resolution_percentage=100
s.world.color=(.25,.25,.25);s.view_settings.view_transform='AgX';s.render.image_settings.file_format='PNG'
for area in bpy.context.screen.areas:
    if area.type=='VIEW_3D':
        area.spaces.active.region_3d.view_distance=1.6;area.spaces.active.region_3d.view_location=(0,0,.48);area.spaces.active.region_3d.view_rotation=cam.rotation_euler.to_quaternion();area.spaces.active.shading.type='MATERIAL'
bpy.ops.object.select_all(action='DESELECT');head.select_set(True);bpy.context.view_layer.objects.active=head
s['reference']='Single supplied image; depth inferred. Arms and feet excluded by scope.'
s['dimensions']='Shoulder 55 cm; base maximum 70 cm; shell and crest height 96.5 cm'
text=bpy.data.texts.new('README | dimensions and scope');text.write('UNNC reference robot - HEAD + BODY\nUnits: metres internally; UI centimetres.\nShoulder width 0.550 m at z=0.550 m. Base max width 0.700 m.\nHead shell width 0.492 m. Approx total height 0.965 m.\nSingle-view artistic reconstruction; side and rear inferred.\nExterior concept meshes, no engineering wall thickness or joints.\nArms and feet intentionally reserved for a later stage.\nEditable individual meshes and materials.\n')
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT,'UNNC_Robot_HeadBody.blend'))
# Save dimension validation using world-space vertex bounds.
def bounds(o):
    v=[o.matrix_world@Vector(c) for c in o.bound_box];return [max(p[i] for p in v)-min(p[i] for p in v) for i in range(3)]
report={'base_m':bounds(base),'body_m':bounds(body),'head_m':bounds(head),'shoulder_width_m':2*next(r[1] for r in bodyrings if r[0]==.55)}
assert abs(report['base_m'][0]-.7)<1e-6
assert abs(report['shoulder_width_m']-.55)<1e-6
with open(os.path.join(OUT,'dimensions.json'),'w') as f:json.dump(report,f,indent=2)
s.render.filepath=os.path.join(RENDERS,'Robot_Preview.png');bpy.ops.render.render(write_still=True)
s.camera=front;s.render.filepath=os.path.join(RENDERS,'Robot_Front.png');bpy.ops.render.render(write_still=True)
print('MODEL_COMPLETE',json.dumps(report))


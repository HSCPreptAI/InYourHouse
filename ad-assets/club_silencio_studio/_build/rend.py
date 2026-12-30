import bpy,numpy as np,sys,math
from mathutils import Matrix,Vector
pose,out,scale,spp,mirror=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]);thr=int(sys.argv[6]) if len(sys.argv)>6 else 4
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
P=np.load(pose);R,t,f=P["R"],P["t"].ravel(),float(P["f"])
def mesh(n,v,fc,uv=None,mat=None,smooth=True):
    me=bpy.data.meshes.new(n);me.from_pydata([tuple(map(float,a)) for a in v],[],[tuple(map(int,a)) for a in fc]);me.update()
    if uv is not None:
        l=me.uv_layers.new()
        for p in me.polygons:
            for li in p.loop_indices: l.data[li].uv=tuple(map(float,uv[me.loops[li].vertex_index]))
    o=bpy.data.objects.new(n,me);sc.collection.objects.link(o);me.materials.append(mat)
    for p in me.polygons:p.use_smooth=smooth
    return o
def nt(name):
    m=bpy.data.materials.new(name);m.use_nodes=True;N=m.node_tree.nodes;N.clear();return m,N,m.node_tree.links
def plastic(name,img=None,gold=None):
    m,N,L=nt(name);o=N.new("ShaderNodeOutputMaterial");b=N.new("ShaderNodeBsdfPrincipled");L.new(b.outputs[0],o.inputs[0])
    b.inputs["Roughness"].default_value=.13;b.inputs["IOR"].default_value=1.5;b.inputs["Coat Weight"].default_value=.35;b.inputs["Coat Roughness"].default_value=.03
    if img:
        i=N.new("ShaderNodeTexImage");i.image=bpy.data.images.load(img);i.extension="EXTEND";col=i.outputs[0]
    else:
        tc=N.new("ShaderNodeTexCoord")
        def noise(sc_,seed,det=2.0,stretch=(1,1,1)):
            mp=N.new("ShaderNodeMapping");mp.inputs["Location"].default_value=(seed,seed*.7,seed*1.3);mp.inputs["Scale"].default_value=stretch;L.new(tc.outputs["Object"],mp.inputs[0])
            n=N.new("ShaderNodeTexNoise");n.inputs["Scale"].default_value=sc_;n.inputs["Detail"].default_value=det;n.inputs["Roughness"].default_value=.42;n.inputs["Distortion"].default_value=.7;L.new(mp.outputs[0],n.inputs["Vector"]);return n.outputs[0]
        r=N.new("ShaderNodeValToRGB");c=r.color_ramp;c.elements[0].position=.43;c.elements[0].color=(.0045,.003,.0035,1);c.elements[1].position=.76;c.elements[1].color=(.92,.17,.012,1)
        for pos,cc in((.545,(.012,.003,.004,1)),(.60,(.085,.006,.006,1)),(.645,(.42,.03,.005,1)),(.685,(.80,.11,.008,1))): e=c.elements.new(pos);e.color=cc
        L.new(noise(.95,3.1),r.inputs[0]);col=r.outputs[0]
    L.new(col,b.inputs["Base Color"]);L.new(col,b.inputs["Emission Color"]);b.inputs["Emission Strength"].default_value=.22
    if gold:
        g=N.new("ShaderNodeTexImage");g.image=bpy.data.images.load(gold);g.image.colorspace_settings.name="Non-Color";g.extension="EXTEND"
        mt=N.new("ShaderNodeMath");mt.operation="MULTIPLY";mt.inputs[1].default_value=.35;L.new(g.outputs[0],mt.inputs[0]);L.new(mt.outputs[0],b.inputs["Metallic"])
    return m
fm=plastic("front");d=np.load("front_mesh.npz");fo=mesh("front",d["v"],d["f"],mat=fm)
sm=fo.modifiers.new("s","SMOOTH");sm.factor=.5;sm.iterations=6
a=np.load("arm_mesh.npz");nn=int(a["nn"]);v,uv,fc=a["v"],a["uv"],a["f"]
import os
cw=os.path.abspath
for side,img,g in((-1,"arm_near.png","gold_near.png"),(1,"side.png",None)):
    w=v*[side,1,1];F=fc if side<0 else fc[:,::-1]
    o=mesh("arm%d"%side,w,F,uv,plastic("arm%d"%side,cw(img),cw(g) if g else None))
    k=mesh("cap%d"%side,w[:nn],[tuple(range(nn))[::(1 if side>0 else -1)]],np.zeros((nn,2)),fm,False)
# lens: warm brown, glossy, faintly see-through
def lensm(cx):
 m,N,L=nt("lens");o=N.new("ShaderNodeOutputMaterial");em=N.new("ShaderNodeEmission");tr=N.new("ShaderNodeBsdfTransparent");gl=N.new("ShaderNodeBsdfGlossy");gl.inputs["Roughness"].default_value=.02;fr=N.new("ShaderNodeFresnel");fr.inputs[0].default_value=1.8
 tc=N.new("ShaderNodeTexCoord");sp=N.new("ShaderNodeSeparateXYZ");L.new(tc.outputs["Object"],sp.inputs[0]);mr=N.new("ShaderNodeMapRange");mr.inputs[1].default_value=-2.2;mr.inputs[2].default_value=2.0;L.new(sp.outputs[2],mr.inputs[0])
 rp=N.new("ShaderNodeValToRGB");rp.color_ramp.elements[0].color=(.36,.125,.036,1);rp.color_ramp.elements[1].color=(.17,.050,.014,1);L.new(mr.outputs[0],rp.inputs[0]);
 mx=N.new("ShaderNodeMath");mx.operation="MULTIPLY_ADD";mx.inputs[1].default_value=.75;mx.inputs[2].default_value=-.75*cx;L.new(sp.outputs[0],mx.inputs[0])
 ad=N.new("ShaderNodeMath");ad.operation="ADD";L.new(mx.outputs[0],ad.inputs[0]);L.new(sp.outputs[2],ad.inputs[1])
 sr=N.new("ShaderNodeMapRange");sr.interpolation_type="SMOOTHSTEP";sr.inputs[1].default_value=.9;sr.inputs[2].default_value=3.4;sr.inputs[4].default_value=.62;L.new(ad.outputs[0],sr.inputs[0])
 mc=N.new("ShaderNodeMix");mc.data_type="RGBA";L.new(sr.outputs[0],mc.inputs[0]);L.new(rp.outputs[0],mc.inputs[6]);mc.inputs[7].default_value=(.80,.86,1,1);L.new(mc.outputs[2],em.inputs[0])
 m1=N.new("ShaderNodeMixShader");m1.inputs[0].default_value=.10;L.new(em.outputs[0],m1.inputs[1]);L.new(tr.outputs[0],m1.inputs[2])
 m2=N.new("ShaderNodeMixShader");L.new(fr.outputs[0],m2.inputs[0]);L.new(m1.outputs[0],m2.inputs[1]);L.new(gl.outputs[0],m2.inputs[2]);L.new(m2.outputs[0],o.inputs[0])
 return m
d=np.load("lens_mesh.npz")
for s in(1,-1): mesh("lens%d"%s,d["v"]*[s,1,1],d["f"] if s>0 else d["f"][:,::-1],mat=lensm(3.9*s))
# pose into camera space (blender camera looks down -Z, Y up)
C=np.diag([1,-1,-1]);M=np.eye(4);M[:3,:3]=C@R;M[:3,3]=C@t
allv=np.concatenate([np.load("front_mesh.npz")["v"]]+[v*[s,1,1] for s in(1,-1)]);cam=(M[:3,:3]@allv.T).T+M[:3,3]
tilt=math.radians(3.5);up=np.array([0,math.cos(tilt),math.sin(tilt)])
for _ in range(12):                                   # roll until both lenses rest on the floor
    h_=cam@up;l_,r_=allv[:,0]<-1,allv[:,0]>1;dl,dr=cam[l_][h_[l_].argmin()],cam[r_][h_[r_].argmin()];g_=math.atan2(dl@up-dr@up,dr[0]-dl[0])
    c0=cam.mean(0);q_=np.array([[math.cos(g_),-math.sin(g_),0],[math.sin(g_),math.cos(g_),0],[0,0,1]]);X_=np.eye(4);X_[:3,:3]=q_;X_[:3,3]=c0-q_@c0;M=X_@M;cam=(M[:3,:3]@allv.T).T+M[:3,3]
print("REST",(cam@up)[l_].min()-(cam@up)[r_].min())
want=(847-.727*1695)/f;lw=cam[(cam@up).argmin()];M[1,3]+=want*-lw[2]-lw[1];M[0,3]-=.25;cam=(M[:3,:3]@allv.T).T+M[:3,3]

lo=(cam@up).min()-.015
Mir=np.eye(4)
if mirror: Mir[:3,:3]=np.eye(3)-2*np.outer(up,up);Mir[:3,3]=2*lo*up
low=cam[(cam@up).argmin()];print("CONTACT",[(603+f*low[0]/-low[2])/1206,(847-f*low[1]/-low[2])/1695])
T=Matrix((Mir@M).tolist())
for ob in list(sc.objects): ob.matrix_world=T
# light: bright cool studio with soft strips for clean highlights
W=bpy.data.worlds.new("w");sc.world=W;W.use_nodes=True;N=W.node_tree.nodes;L=W.node_tree.links;bg=N["Background"] if "Background" in N else N.new("ShaderNodeBackground")
g=N.new("ShaderNodeTexCoord");s=N.new("ShaderNodeSeparateXYZ");L.new(g.outputs["Generated"],s.inputs[0]);r=N.new("ShaderNodeValToRGB");c=r.color_ramp;c.elements[0].position=.25;c.elements[0].color=(.30,.36,.55,1);c.elements[1].position=.8;c.elements[1].color=(1,1,1,1);e=c.elements.new(.5);e.color=(.55,.66,.86,1)
ma=N.new("ShaderNodeMapRange");ma.inputs[1].default_value=-1;L.new(s.outputs[1],ma.inputs[0]);L.new(ma.outputs[0],r.inputs[0]);L.new(r.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=.55
if "World Output" in N: L.new(bg.outputs[0],N["World Output"].inputs[0])
cen=Vector(cam.mean(0));D=abs(cen.z)
def area(p,sx,sy,e):
    l=bpy.data.lights.new("a","AREA");l.shape="RECTANGLE";l.size=sx;l.size_y=sy;l.energy=e;o=bpy.data.objects.new("a",l);sc.collection.objects.link(o)
    pos=cen+Vector(p)
    if mirror: pos=Matrix(Mir.tolist())@pos
    tg=cen if not mirror else Matrix(Mir.tolist())@cen
    o.matrix_world=Matrix.Translation(pos)@((tg-pos).to_track_quat("-Z","Y").to_matrix().to_4x4())
area((0,30,4),30,14,16000);area((-28,12,10),5,26,5000);area((22,8,-22),22,10,1300)
ca=bpy.data.cameras.new("c");co=bpy.data.objects.new("c",ca);sc.collection.objects.link(co);sc.camera=co;ca.sensor_fit="HORIZONTAL";ca.sensor_width=36;ca.lens=36*f/1206;ca.clip_end=1000
# focus between the lettering and the near lens
fp=M[:3,:3]@np.array([-5.2,2.2,.5])+M[:3,3];ca.dof.use_dof=True;ca.dof.focus_distance=-fp[2]
z=(-cam[:,2]).max();blur=27/1206*36;fd=-fp[2];ap=blur*z*(fd-0)/(ca.lens*abs(z-fd))        # tip blur ~17px at 1206 wide
ca.dof.aperture_fstop=(ca.lens/1000*bpy.context.scene.unit_settings.scale_length)/(ap) if ap>0 else 8
sc.render.engine="CYCLES";cy=sc.cycles;cy.device="CPU";cy.samples=spp;cy.use_denoising=True;cy.max_bounces=6;sc.render.threads_mode="FIXED";sc.render.threads=thr
sc.render.film_transparent=True;sc.render.resolution_x=int(2160*scale);sc.render.resolution_y=int(2160*1695/1206*scale);sc.render.resolution_percentage=100
sc.view_settings.view_transform="Standard";sc.render.image_settings.file_format="PNG";sc.render.image_settings.color_mode="RGBA";sc.render.image_settings.color_depth="16";sc.render.filepath=os.path.abspath(out);print("FSTOP",ca.dof.aperture_fstop)
bpy.ops.render.render(write_still=True)

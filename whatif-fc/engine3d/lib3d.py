"""Blender (Cycles) kit for the 3D series: render settings, materials, primitives and stylised characters.
Runs inside `bpy` (pip install bpy). Scene scripts (episodes/<slug>/scene3d.py) import this, build their sets and
characters, define a timeline `state(t)` and a shot list; tools/render3d.py keyframes and renders them to PNG frames
that episode.py then shows under the normal captions / vote card / sound pipeline.

Conventions: metres, Z up, characters face -Y. FPS = 30 (same as the 2D pipeline)."""
import bpy, bmesh, math, random
from mathutils import Vector

FPS = 30
FONT_PATH = None


def setup(res=(540, 960), samples=14, fps=FPS, exposure=0.0, look='AgX - Medium High Contrast'):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    S = bpy.context.scene
    S.render.engine = 'CYCLES'
    S.cycles.device = 'CPU'
    S.cycles.samples = samples
    S.cycles.adaptive_threshold = 0.04
    S.cycles.use_denoising = True
    S.cycles.max_bounces = 4; S.cycles.diffuse_bounces = 2; S.cycles.glossy_bounces = 2
    S.cycles.transmission_bounces = 4; S.cycles.volume_bounces = 0; S.cycles.transparent_max_bounces = 8
    S.cycles.caustics_reflective = False; S.cycles.caustics_refractive = False
    S.cycles.blur_glossy = 1.0
    S.render.resolution_x, S.render.resolution_y = res
    S.render.fps = fps
    S.render.use_persistent_data = True
    S.render.use_motion_blur = True
    S.render.motion_blur_shutter = 0.4
    S.view_settings.view_transform = 'AgX'
    S.view_settings.look = look
    S.view_settings.exposure = exposure
    S.render.image_settings.file_format = 'PNG'
    return S


def world(col=(0.01, 0.012, 0.02), strength=1.0):
    W = bpy.data.worlds.new('world'); bpy.context.scene.world = W; W.use_nodes = True
    bg = W.node_tree.nodes['Background']; bg.inputs['Color'].default_value = (*col, 1); bg.inputs['Strength'].default_value = strength
    return W


def link(o):
    bpy.context.collection.objects.link(o); return o


def empty(name, loc=(0, 0, 0), parent=None):
    e = link(bpy.data.objects.new(name, None)); e.location = loc; e.empty_display_size = 0.05
    if parent: e.parent = parent
    return e


# ------------------------------------------------------------------------------------------------ materials
def mat(name, base=(0.5, 0.5, 0.5), rough=0.5, metal=0.0, emit=None, strength=0.0, coat=0.0, sss=0.0, alpha=1.0,
        transmission=0.0, sheen=0.0, bump=0.0, bump_scale=60.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; p = nt.nodes['Principled BSDF']
    p.inputs['Base Color'].default_value = (*base, 1)
    p.inputs['Roughness'].default_value = rough
    p.inputs['Metallic'].default_value = metal
    p.inputs['Coat Weight'].default_value = coat
    p.inputs['Subsurface Weight'].default_value = sss
    p.inputs['Sheen Weight'].default_value = sheen
    p.inputs['Transmission Weight'].default_value = transmission
    p.inputs['Alpha'].default_value = alpha
    if sss:
        p.inputs['Subsurface Radius'].default_value = (0.5, 0.25, 0.15)
    if emit:
        p.inputs['Emission Color'].default_value = (*emit, 1); p.inputs['Emission Strength'].default_value = strength
    if bump:
        n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = bump_scale; n.inputs['Detail'].default_value = 6
        b = nt.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value = bump
        nt.links.new(n.outputs['Fac'], b.inputs['Height']); nt.links.new(b.outputs['Normal'], p.inputs['Normal'])
    return m


def emissive(name, col, strength):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    e = nt.nodes.new('ShaderNodeEmission'); e.inputs['Color'].default_value = (*col, 1); e.inputs['Strength'].default_value = strength
    o = nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(e.outputs[0], o.inputs[0])
    return m


def image_mat(name, path, strength=1.0, emit=True, rough=0.5):
    """A material showing an image (UV-mapped): emissive for screens, plain for paper/posters."""
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; p = nt.nodes['Principled BSDF']
    tx = nt.nodes.new('ShaderNodeTexImage'); tx.image = bpy.data.images.load(path)
    if emit:
        nt.nodes.remove(p)
        e = nt.nodes.new('ShaderNodeEmission'); e.inputs['Strength'].default_value = strength
        nt.links.new(tx.outputs['Color'], e.inputs['Color']); nt.links.new(e.outputs[0], nt.nodes['Material Output'].inputs[0])
    else:
        p.inputs['Roughness'].default_value = rough
        nt.links.new(tx.outputs['Color'], p.inputs['Base Color'])
    return m


def checker_mat(name, c1, c2, scale=8.0, rough=0.3):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; p = nt.nodes['Principled BSDF']; p.inputs['Roughness'].default_value = rough
    ck = nt.nodes.new('ShaderNodeTexChecker'); ck.inputs['Scale'].default_value = scale
    ck.inputs['Color1'].default_value = (*c1, 1); ck.inputs['Color2'].default_value = (*c2, 1)
    tc = nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'], ck.inputs['Vector'])
    nt.links.new(ck.outputs['Color'], p.inputs['Base Color'])
    return m


# ------------------------------------------------------------------------------------------------ primitives
def _mesh_obj(name, me, m, loc, rot, parent, smooth=True):
    if smooth:
        for p in me.polygons: p.use_smooth = True
    o = link(bpy.data.objects.new(name, me)); o.location = loc; o.rotation_euler = rot
    if m: me.materials.append(m)
    if parent: o.parent = parent
    return o


def box(name, size, loc, m, bevel=0.0, rot=(0, 0, 0), parent=None, subsurf=0):
    me = bpy.data.meshes.new(name); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co.x *= size[0]; v.co.y *= size[1]; v.co.z *= size[2]
    bm.to_mesh(me); bm.free()
    o = _mesh_obj(name, me, m, loc, rot, parent, smooth=bool(bevel or subsurf))
    if bevel:
        b = o.modifiers.new('bev', 'BEVEL'); b.width = bevel; b.segments = 3; b.limit_method = 'ANGLE'
    if subsurf:
        o.modifiers.new('sub', 'SUBSURF').levels = subsurf; o.modifiers['sub'].render_levels = subsurf
    return o


def sphere(name, r, loc, m, scale=(1, 1, 1), parent=None, seg=(24, 16), rot=(0, 0, 0)):
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=seg[0], v_segments=seg[1], radius=r); bm.to_mesh(me); bm.free()
    o = _mesh_obj(name, me, m, loc, rot, parent); o.scale = scale
    return o


def cyl(name, r, depth, loc, m, rot=(0, 0, 0), verts=24, parent=None, r2=None):
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=verts, radius1=r, radius2=r if r2 is None else r2, depth=depth)
    bm.to_mesh(me); bm.free()
    return _mesh_obj(name, me, m, loc, rot, parent)


def capsule(name, r, length, m, parent=None, loc=(0, 0, 0), r2=None, rot=(0, 0, 0)):
    """A limb segment hanging DOWN from its origin: rounded tube of `length`, radius r (top) to r2 (bottom)."""
    r2 = r if r2 is None else r2
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=20, v_segments=14, radius=1.0)
    for v in bm.verts:   # top half keeps radius r at z=0; bottom half is pushed down to -length with radius r2
        x, y, z = v.co.x, v.co.y, v.co.z
        if z >= 0: v.co = (x * r, y * r, z * r)
        else: v.co = (x * r2, y * r2, -length + z * r2)
    bm.to_mesh(me); bm.free()
    return _mesh_obj(name, me, m, loc, rot, parent)


def text(name, body, size, loc, m, rot=(math.pi / 2, 0, 0), extrude=0.0, parent=None, font=None, align='CENTER'):
    cu = bpy.data.curves.new(name, 'FONT'); cu.body = body; cu.size = size
    if font: cu.font = font
    cu.align_x = align; cu.align_y = 'CENTER'; cu.extrude = extrude
    o = link(bpy.data.objects.new(name, cu)); o.location = loc; o.rotation_euler = rot; cu.materials.append(m)
    if parent: o.parent = parent
    return o


def plane_img(name, path, w, h, loc, rot=(math.pi / 2, 0, 0), parent=None, strength=1.0, emit=True):
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=0.5)
    for v in bm.verts: v.co.x *= w; v.co.y *= h
    uv = bm.loops.layers.uv.new()
    for f in bm.faces:
        for l in f.loops: l[uv].uv = (l.vert.co.x / w + 0.5, l.vert.co.y / h + 0.5)
    bm.to_mesh(me); bm.free()
    return _mesh_obj(name, me, image_mat(name + 'M', path, strength, emit), loc, rot, parent, smooth=False)


def light(name, kind, energy, loc, col=(1, 1, 1), size=0.5, rot=(0, 0, 0), parent=None, spot=None):
    ld = bpy.data.lights.new(name, kind); ld.energy = energy; ld.color = col
    if kind == 'AREA': ld.size = size; ld.shape = 'RECTANGLE'; ld.size_y = size * 0.5
    if kind in ('POINT', 'SPOT'): ld.shadow_soft_size = size
    if kind == 'SPOT' and spot: ld.spot_size = spot; ld.spot_blend = 0.4
    o = link(bpy.data.objects.new(name, ld)); o.location = loc; o.rotation_euler = rot
    if parent: o.parent = parent
    return o


def camera(name, lens=35, fstop=None):
    cd = bpy.data.cameras.new(name); cd.lens = lens; cd.sensor_fit = 'VERTICAL'; cd.sensor_height = 24
    cd.clip_start = 0.02
    if fstop: cd.dof.use_dof = True; cd.dof.aperture_fstop = fstop
    return link(bpy.data.objects.new(name, cd))


def aim(obj, target, roll=0.0):
    d = Vector(target) - obj.location
    q = d.to_track_quat('-Z', 'Y')
    e = q.to_euler()
    if roll: e.rotate_axis('Z', roll)
    obj.rotation_euler = e


# ------------------------------------------------------------------------------------------------ easing
def ease(x): return 0.0 if x <= 0 else 1.0 if x >= 1 else x * x * (3 - 2 * x)
def eout(x): return 0.0 if x <= 0 else 1.0 if x >= 1 else 1 - (1 - x) ** 3
def ein(x): return 0.0 if x <= 0 else 1.0 if x >= 1 else x ** 3
def seg(t, a, b): return max(0.0, min(1.0, (t - a) / (b - a)))
def lerp(a, b, k): return a + (b - a) * k
def nz(t, s): return math.sin(t * 1.7 + s) * 0.6 + math.sin(t * 3.1 + s * 2) * 0.3 + math.sin(t * 7.3 + s * 3) * 0.1


# ------------------------------------------------------------------------------------------------ characters
SKIN = {'brown': (0.36, 0.2, 0.12), 'light': (0.75, 0.52, 0.4), 'pale': (0.82, 0.62, 0.52), 'tan': (0.6, 0.38, 0.25)}


class Char:
    """Stylised character (big head, soft shapes). Parts hang off pivot empties so poses are rotations:
    root (feet), hips, chest, neck, head, shoulder_l/r -> elbow_l/r -> hand_l/r, hip_l/r -> knee_l/r.
    Face: eye_l/r (gaze), lid_l/r (0 open .. 1 shut), brow_l/r, mouth variants ('neutral', 'sad', 'open', 'smirk')."""

    def __init__(self, name, skin='brown', hair='curly', hair_col=(0.02, 0.015, 0.012), top=(0.3, 0.3, 0.32),
                 top_kind='hoodie', sleeves=None, pants=(0.12, 0.17, 0.28), shoes=(0.55, 0.55, 0.55), worn_shoes=False,
                 height=1.0, width=1.0, eye_col=(0.12, 0.06, 0.03), seed=1):
        R = random.Random(seed)
        self.name = name
        sk = mat(name + '_skin', SKIN.get(skin, skin) if isinstance(skin, str) else skin, 0.5, sss=0.18)
        topM = mat(name + '_top', top, 0.88, sheen=0.4, bump=0.15, bump_scale=180)
        slvM = mat(name + '_slv', sleeves, 0.85, sheen=0.3, bump=0.15, bump_scale=180) if sleeves else topM
        pantM = mat(name + '_pants', pants, 0.8, bump=0.2, bump_scale=220)
        shoeM = mat(name + '_shoe', shoes, 0.6 if not worn_shoes else 0.85, bump=0.3 if worn_shoes else 0.0, bump_scale=40)
        hairM = mat(name + '_hair', hair_col, 0.55, sheen=0.5)
        white = mat(name + '_eyew', (0.85, 0.84, 0.82), 0.15, coat=0.6)
        irisM = mat(name + '_iris', eye_col, 0.2, coat=0.8)
        black = mat(name + '_blk', (0.005, 0.005, 0.005), 0.2, coat=0.8)
        lipM = mat(name + '_lip', tuple(c * 0.62 for c in (SKIN.get(skin, skin) if isinstance(skin, str) else skin)), 0.45, sss=0.1)
        hs, ws = height, width
        self.root = empty(name)
        self.hips = empty(name + '_hips', (0, 0, 0.92 * hs), self.root)
        self.chest = empty(name + '_chest', (0, 0, 0.0), self.hips)
        # torso: soft hoodie / jacket shell, wider at the shoulders
        tor = box(name + '_torso', (0.42 * ws, 0.25, 0.6 * hs), (0, 0, 0.28 * hs), topM, bevel=0.09, subsurf=1, parent=self.chest)
        bm = bmesh.new(); bm.from_mesh(tor.data)
        for v in bm.verts:
            if v.co.z > 0.1: v.co.x *= 1.1
            elif v.co.z < -0.1: v.co.x *= 0.94
        bm.to_mesh(tor.data); bm.free()
        if top_kind == 'hoodie':
            hood = sphere(name + '_hood', 0.1, (0, 0.085, 0.55 * hs), topM, scale=(1.3, 0.75, 0.55), parent=self.chest)
            box(name + '_pocket', (0.24 * ws, 0.02, 0.12), (0, -0.125, 0.1 * hs), topM, bevel=0.02, parent=self.chest)
            for sx in (-0.035, 0.035):
                cyl(name + '_string', 0.004, 0.14, (sx, -0.125, 0.47 * hs), mat(name + '_str', (0.8, 0.8, 0.78), 0.7), parent=self.chest)
        elif top_kind == 'jacket':
            box(name + '_zip', (0.012, 0.01, 0.5 * hs), (0, -0.121, 0.27 * hs), mat(name + '_zipM', (0.6, 0.6, 0.58), 0.3, metal=0.8), parent=self.chest)
            cyl(name + '_collar', 0.08, 0.06, (0, -0.0, 0.56 * hs), topM, parent=self.chest, r2=0.09)
        # neck + head
        self.neck = empty(name + '_neck', (0, 0, 0.56 * hs), self.chest)
        cyl(name + '_neckM', 0.046, 0.12, (0, 0, 0.03), sk, parent=self.neck)
        self.head = empty(name + '_head', (0, 0, 0.17), self.neck)
        self.head.scale = (1.12, 1.12, 1.12)
        h = sphere(name + '_skull', 0.125, (0, 0, 0), sk, scale=(0.9, 0.95, 1.05), parent=self.head, seg=(48, 32))
        bm = bmesh.new(); bm.from_mesh(h.data)
        for v in bm.verts:   # narrower, longer chin: one smooth head, no seam
            if v.co.z < 0:
                k = -v.co.z / 0.125
                v.co.x *= 1 - 0.2 * k; v.co.y *= 1 - 0.1 * k; v.co.z *= 1.12
        bm.to_mesh(h.data); bm.free()
        sphere(name + '_nose', 0.017, (0, -0.118, -0.02), sk, scale=(0.8, 0.9, 1.2), parent=self.head)
        for sx in (-1, 1):
            sphere(name + '_ear', 0.03, (sx * 0.112, 0.0, -0.005), sk, scale=(0.4, 0.8, 1.1), parent=self.head)
        self.eye, self.lid, self.brow = {}, {}, {}
        for side, sx in (('l', -1), ('r', 1)):
            e = empty(f'{name}_eye_{side}', (sx * 0.042, -0.092, 0.012), self.head)
            sphere(f'{name}_eyeball_{side}', 0.024, (0, 0, 0), white, parent=e)
            sphere(f'{name}_iris_{side}', 0.0145, (0, -0.017, 0), irisM, scale=(1, 0.55, 1), parent=e)
            sphere(f'{name}_pupil_{side}', 0.0075, (0, -0.0225, 0), black, scale=(1, 0.5, 1), parent=e)
            self.eye[side] = e
            lid = empty(f'{name}_lidp_{side}', (sx * 0.042, -0.092, 0.012), self.head)
            lm = bpy.data.meshes.new('lid'); bm = bmesh.new()
            bmesh.ops.create_uvsphere(bm, u_segments=20, v_segments=12, radius=0.0262)
            bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < -0.002], context='VERTS'); bm.to_mesh(lm); bm.free()
            lo = _mesh_obj(f'{name}_lid_{side}', lm, sk, (0, 0, 0), (0, 0, 0), lid)
            self.lid[side] = lid
            b = empty(f'{name}_browp_{side}', (sx * 0.044, -0.104, 0.05), self.head)
            box(f'{name}_brow_{side}', (0.04, 0.008, 0.009), (0, 0.004, 0), hairM, bevel=0.004, parent=b, rot=(0.2, 0, 0))
            self.brow[side] = b
        # mouths (one shown at a time)
        self.mouths = {}
        def mouth(kind):
            cu = bpy.data.curves.new(name + '_m_' + kind, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 0.0034; cu.bevel_resolution = 2
            sp = cu.splines.new('BEZIER'); sp.bezier_points.add(2)
            curve = {'neutral': (0.0, 0.0), 'sad': (0.008, -0.01), 'smirk': (-0.004, 0.012), 'open': (0, 0)}[kind]
            pts = [(-0.03, curve[1] if kind != 'smirk' else 0.0), (0, curve[0]), (0.03, curve[1])]
            for i, (x, z) in enumerate(pts):
                bp = sp.bezier_points[i]; bp.co = (x, 0, z); bp.handle_left_type = bp.handle_right_type = 'AUTO'
            o = link(bpy.data.objects.new(name + '_mouth_' + kind, cu)); cu.materials.append(lipM)
            o.parent = self.head; o.location = (0, -0.112, -0.068)
            if kind == 'open':
                bpy.data.objects.remove(o)
                o = sphere(name + '_mouth_open', 0.022, (0, -0.104, -0.07), black, scale=(1.1, 0.4, 0.75), parent=self.head)
            self.mouths[kind] = o
        for k in ('neutral', 'sad', 'smirk', 'open'): mouth(k)
        # hair
        if hair == 'curly':
            for i in range(90):
                th = R.uniform(0, 2 * math.pi); ph = R.uniform(0, 1.15)
                if math.sin(th) < -0.35 and ph > 0.75: continue   # keep the forehead clear
                x, y, z = math.sin(ph) * math.cos(th), math.sin(ph) * math.sin(th), math.cos(ph)
                sphere(name + '_curl', R.uniform(0.026, 0.036), (x * 0.118, y * 0.12, 0.02 + z * 0.122), hairM, parent=self.head, seg=(10, 7))
        elif hair == 'buzz':   # short tight hair: many small bumps hugging the skull
            for i in range(160):
                th = R.uniform(0, 2 * math.pi); ph = R.uniform(0, 1.2)
                if math.sin(th) < -0.3 and ph > 0.8: continue
                x, y, z = math.sin(ph) * math.cos(th), math.sin(ph) * math.sin(th), math.cos(ph)
                sphere(name + '_bz', R.uniform(0.016, 0.022), (x * 0.117, y * 0.12, 0.012 + z * 0.124), hairM, parent=self.head, seg=(8, 6))
        elif hair == 'short':
            c = sphere(name + '_cap', 0.131, (0, 0.006, 0.012), hairM, scale=(0.92, 0.97, 1.03), parent=self.head)
            bm = bmesh.new(); bm.from_mesh(c.data)
            bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < 0.03 - 0.12 * max(0, v.co.y) / 0.131 and not (v.co.y > 0.04)], context='VERTS')
            bm.to_mesh(c.data); bm.free()
            sphere(name + '_top', 0.09, (0, -0.01, 0.1), hairM, scale=(1.1, 1.2, 0.45), parent=self.head)
        elif hair == 'swoop':
            sphere(name + '_cap', 0.13, (0, 0.008, 0.012), hairM, scale=(0.93, 0.98, 1.02), parent=self.head)
            for i in range(5):   # a quiff swept up and to the side at the front
                sphere(name + '_swoop', 0.045, (-0.05 + i * 0.026, -0.075 + i * 0.006, 0.105 + 0.02 * math.sin(i * 0.8)), hairM,
                       scale=(1.3, 0.9, 0.7), rot=(0.4, 0.2, -0.35), parent=self.head)
        # arms
        self.shoulder, self.elbow, self.hand = {}, {}, {}
        for side, sx in (('l', -1), ('r', 1)):
            sh = empty(f'{name}_sh_{side}', (sx * 0.215 * ws, 0, 0.5 * hs), self.chest)
            capsule(f'{name}_upper_{side}', 0.058, 0.27 * hs, slvM, parent=sh, r2=0.05)
            el = empty(f'{name}_el_{side}', (0, 0, -0.27 * hs), sh)
            capsule(f'{name}_fore_{side}', 0.05, 0.24 * hs, slvM, parent=el, r2=0.045)
            hd = empty(f'{name}_hand_{side}', (0, 0, -0.265 * hs), el)
            sphere(f'{name}_palm_{side}', 0.05, (0, 0, -0.035), sk, scale=(0.72, 0.5, 1.0), parent=hd)
            sphere(f'{name}_thumb_{side}', 0.016, (-sx * 0.025, -0.02, -0.02), sk, scale=(1, 1, 1.8), parent=hd)
            self.shoulder[side], self.elbow[side], self.hand[side] = sh, el, hd
        # legs
        self.hip, self.knee = {}, {}
        for side, sx in (('l', -1), ('r', 1)):
            hp = empty(f'{name}_hip_{side}', (sx * 0.1 * ws, 0, 0), self.hips)
            capsule(f'{name}_thigh_{side}', 0.085, 0.43 * hs, pantM, parent=hp, r2=0.065)
            kn = empty(f'{name}_kn_{side}', (0, 0, -0.43 * hs), hp)
            capsule(f'{name}_shin_{side}', 0.065, 0.41 * hs, pantM, parent=kn, r2=0.055)
            box(f'{name}_shoe_{side}', (0.125, 0.29, 0.1), (0, -0.06, -0.44 * hs), shoeM, bevel=0.04, parent=kn)
            box(f'{name}_sole_{side}', (0.127, 0.292, 0.025), (0, -0.06, -0.48 * hs), mat(name + '_sole', (0.85, 0.85, 0.82) if not worn_shoes else (0.3, 0.3, 0.28), 0.7), bevel=0.01, parent=kn)
            if worn_shoes:   # split toe + duct tape
                box(f'{name}_split_{side}', (0.11, 0.05, 0.024), (0, -0.19, -0.463 * hs), mat(name + '_gap', (0.0, 0.0, 0.0), 0.9), parent=kn, rot=(0.15, 0, 0))
                box(f'{name}_tape_{side}', (0.132, 0.06, 0.104), (0, -0.12, -0.44 * hs), mat(name + '_tapeM', (0.8, 0.8, 0.78), 0.25, metal=0.6), bevel=0.01, parent=kn)
            self.hip[side], self.knee[side] = hp, kn
        self.pose()

    # -------------------------------------------------------------------------------- pose / expression
    def pose(self, look=(0, 0), head=(0, 0, 0), chest=(0, 0, 0), arm_l=(0, 0.12, 0), arm_r=(0, -0.12, 0),
             elbow_l=0.15, elbow_r=0.15, leg_l=0.0, leg_r=0.0, knee_l=0.0, knee_r=0.0, blink=0.0,
             brows=0.0, brow_tilt=0.0, mouth='neutral', sit=0.0):
        """Angles in radians. look=(x, z) gaze offset; brows +up/-down; brow_tilt +sad (inner ends up) / -angry.
        sit 0..1 lowers the hips and bends the legs forward (sitting on something ~0.5 m high)."""
        self.chest.rotation_euler = chest
        self.head.rotation_euler = head
        for side, sx in (('l', -1), ('r', 1)):
            self.eye[side].rotation_euler = (look[1], 0, -look[0])
            self.lid[side].rotation_euler = (-1.45 + 1.4 * min(1.0, blink + 0.06), 0, 0)
            b = self.brow[side]; b.location.z = 0.05 + 0.012 * brows
            b.rotation_euler = (0, -sx * 0.35 * brow_tilt, 0)
        a = {'l': arm_l, 'r': arm_r}; e = {'l': elbow_l, 'r': elbow_r}
        for side in ('l', 'r'):
            self.shoulder[side].rotation_euler = a[side]
            self.elbow[side].rotation_euler = (e[side], 0, 0)
        self.hips.location.z = 0.92 - 0.42 * sit
        self.hip['l'].rotation_euler = (leg_l - 1.5 * sit, 0, 0); self.hip['r'].rotation_euler = (leg_r - 1.5 * sit, 0, 0)
        self.knee['l'].rotation_euler = (knee_l + 1.5 * sit, 0, 0); self.knee['r'].rotation_euler = (knee_r + 1.5 * sit, 0, 0)
        for k, o in self.mouths.items():
            o.scale = (1, 1, 1) if k == mouth else (0.0001, 0.0001, 0.0001)

    def key(self, f):
        objs = [self.root, self.hips, self.chest, self.head] + list(self.eye.values()) + list(self.lid.values()) + \
               list(self.brow.values()) + list(self.shoulder.values()) + list(self.elbow.values()) + \
               list(self.hip.values()) + list(self.knee.values())
        for o in objs:
            o.keyframe_insert('location', frame=f); o.keyframe_insert('rotation_euler', frame=f)
        for o in self.mouths.values():
            o.keyframe_insert('scale', frame=f)

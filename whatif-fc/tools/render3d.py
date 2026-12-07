"""Render an episode's Blender scene (episodes/<slug>/scene3d.py) to PNG frames.
  python3 tools/render3d.py episodes/<slug> stills 0.5 2.2 9.0      -> build/stills3d/s_<t>.png (quick look, no motion blur)
  python3 tools/render3d.py episodes/<slug> frames                  -> build/frames/f_####.png (resumes: skips existing)
Frame numbering: f = round(t * 30) + 1. Shots with step 2 render every other frame (episode.py holds the previous one).
scene3d.py must define SHOTS [(cam_name, t0, t1, step)], STILLS [(cam_name, t)], CAMS {name: camera}, CHARS, ANIMATED,
ENERGY (lights whose energy changes), HIDE_KEYED (objects whose hide_render changes) and state(t)."""
import sys, os, time, pathlib, runpy
ep = pathlib.Path(sys.argv[1]).resolve()
mode = sys.argv[2]
FPS = 30
g = runpy.run_path(str(ep / 'scene3d.py'))
import bpy
S = bpy.context.scene
SHOTS, STILLS, CAMS, state = g['SHOTS'], g.get('STILLS', []), g['CAMS'], g['state']


def cam_for(t):
    for name, a, b, step in SHOTS:
        if a <= t < b:
            return name
    for name, ts in STILLS:
        if abs(ts - t) < 1e-6:
            return name
    return SHOTS[-1][0]


if mode == 'stills':
    out = ep / 'build' / 'stills3d'; out.mkdir(parents=True, exist_ok=True)
    S.render.use_motion_blur = False
    for tt in sys.argv[3:]:
        t = float(tt)
        S.frame_set(round(t * FPS) + 1); state(t)
        S.camera = CAMS[cam_for(t)]
        S.render.filepath = str(out / f's_{t}.png')
        t0 = time.time(); bpy.ops.render.render(write_still=True)
        print('STILL', t, cam_for(t), round(time.time() - t0, 1), 's', flush=True)
    sys.exit(0)

# ------------------------------------------------------------------ frames: keyframe, bind cameras, render
want = []
for name, a, b, step in SHOTS:
    f0, f1 = round(a * FPS) + 1, round(b * FPS) + 1
    want += [(f, name) for f in range(f0, f1, step)]
for name, t in STILLS:
    want.append((round(t * FPS) + 1, name))
keyf = sorted({k for f, _ in want for k in (f - 1, f, f + 1) if k >= 1})
only = os.environ.get('ONLY')          # e.g. ONLY=10,30,290 renders just those frames (to test the animation)
if only:
    want = [(f, n) for f, n in want if str(f) in only.split(',')]
    keyf = sorted({k for f, _ in want for k in (f - 1, f, f + 1) if k >= 1})
pref = bpy.context.preferences.edit
CHARS, ANIM, ENERGY, HIDE = g['CHARS'], g['ANIMATED'], g.get('ENERGY', []), g.get('HIDE_KEYED', [])
rainmap = g.get('RAINMAP')
# Pass 1: run state(t) for every keyed frame with NO animation data yet and snapshot the values. (Keyframing while
# state() runs is wrong: state() may call view_layer.update(), which re-evaluates existing fcurves and overwrites what
# it just set, freezing every shot on its first pose.)
lin, const = [], []      # (datablock, property)
for o in ANIM:
    lin += [(o, 'location'), (o, 'rotation_euler')]
for c in CHARS:
    for o in [c.root, c.hips, c.chest, c.head] + list(c.eye.values()) + list(c.lid.values()) + list(c.brow.values()) + \
             list(c.shoulder.values()) + list(c.elbow.values()) + list(c.hip.values()) + list(c.knee.values()):
        lin += [(o, 'location'), (o, 'rotation_euler')]
    const += [(o, 'scale') for o in c.mouths.values()]
lin += [(l.data, 'energy') for l in ENERGY]
lin += [(cam.data.dof, 'focus_distance') for cam in CAMS.values() if cam.data.dof.use_dof]
lin += [(cam.data, 'lens') for cam in CAMS.values()]
if rainmap is not None:
    lin.append((rainmap.inputs['Location'], 'default_value'))
const += [(o, 'hide_render') for o in HIDE]
def snap(v):
    return tuple(v) if hasattr(v, '__len__') else v
t0 = time.time()
snaps = {}
for f in keyf:
    S.frame_current = f
    state((f - 1) / FPS)
    snaps[f] = ([snap(getattr(d, p)) for d, p in lin], [snap(getattr(d, p)) for d, p in const])
print('posed', len(keyf), 'frames in', round(time.time() - t0, 1), 's', flush=True)
# Pass 2: write the keyframes from the snapshots
for f in keyf:
    lv, cv = snaps[f]
    pref.keyframe_new_interpolation_type = 'LINEAR'
    for (d, p), v in zip(lin, lv):
        setattr(d, p, v); d.keyframe_insert(p, frame=f)
    pref.keyframe_new_interpolation_type = 'CONSTANT'
    for (d, p), v in zip(const, cv):
        setattr(d, p, v); d.keyframe_insert(p, frame=f)
print('keyed', len(keyf), 'frames in', round(time.time() - t0, 1), 's', flush=True)
out = ep / 'build' / ('frames_test' if only else 'frames'); out.mkdir(parents=True, exist_ok=True)
todo = [(f, n) for f, n in want if not (out / f'f_{f:04d}.png').exists()]
print('rendering', len(todo), 'of', len(want), 'frames', flush=True)
for i, (f, name) in enumerate(todo):
    S.frame_set(f)
    S.camera = CAMS[name]
    S.render.filepath = str(out / f'f_{f:04d}.png')
    t1 = time.time(); bpy.ops.render.render(write_still=True)
    print(f'FRAME {f} ({name}) {i + 1}/{len(todo)} {time.time() - t1:.1f}s', flush=True)
print('done', flush=True)

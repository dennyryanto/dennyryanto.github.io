"""Three candidate worlds for the portfolio's scenes, as test renders with Blender's Cycles.

Each world is one place and one light. The screen is a plain thin panel leaning on what is behind it; there is no
housing. Every shot is 16:10 with the screen inside the middle 4:5, so the same picture crops for a phone (the script
prints where the panel falls in the frame). Two screens are tried in each world: a phone screen and a wide one.

    pip install bpy (5.3, Python 3.13), then from this folder:
    python3 worlds.py OUT_DIR SCALE SAMPLES [shot ...]        full size: SCALE 1, SAMPLES 200
    the moodboard pictures: SCALE .66667, SAMPLES 72 (1600 by 1000)
    shots: day-phone day-wide dark-phone dark-wide raw-phone raw-wide pale-phone pale-wide gallery-phone gallery-wide galleryday-phone galleryday-wide hall-row hall-empty hallday-row hallday-empty green-phone green-wide
    rooms, one for each project: room-linkaja room-komunal room-kitchen room-crew room-medic room-suit room-fire room-dash
    room-desk room-cockpit room-brief room-shoe, and room-door room-doorday with no screen (2400 by 1500 at SCALE 1)
    wide cuts of the rooms for the landing's cascade: band-linkaja band-komunal band-kitchen band-crew band-dash (3600 by 1200
    at SCALE 1; the ones on the landing are SCALE .8, SAMPLES 64)

As in the kitchen and crew wall scenes, each shot is two passes: the scene with the screen as dark glass, then the
screen's own light alone, added on top, so the noise filter never touches the words on the screen. Units are 10 cm.
"""
import math, random, sys
from pathlib import Path
import bpy, bmesh
from bpy_extras.object_utils import world_to_camera_view
import numpy as np
from mathutils import Vector, noise
from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).parent.resolve()
OUT, SCALE, SAMPLES = Path(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
OUT.mkdir(parents=True, exist_ok=True)
SIZE = (2400, 1500)
# a band: the same room cut wide and short (3:1) for the landing's cascade, with the work right of the middle so the words have
# the wall on the left. shot band-<room>; each gives the lens, and how far the view is moved sideways and up (in frame widths)
BAND = (3600, 1200)
BANDS = {"kitchen": (56, -.17, 0), "crew": (60, -.22, -.05), "linkaja": (60, -.12, -.03), "komunal": (61, -.14, 0),
         "dash": (45, -.16, .017), "brief": (58, -.255, -.02), "shoe": (74, -.185, -.02), "cockpit": (61, -.20, 0),
         "chrona": (61, -.20, 0), "acme": (62, -.215, 0)}
# name: file, width, height (units), corner radius of the glass
SCREEN = {"phone": ("linkaja-home", .71, 1.536, .088), "wide": ("crew-wall", 2.4, 1.654, .0),
          "komunal": ("komunal-done", .71, 1.536, .088), "kitchen": ("kitchen-pass", 2.206, 1.654, .0),     # the flat pass screen, taken from the lab's own page at 1366 by 1024
          "medic": ("station-medic", 2.4, 1.654, .0), "suit": ("station-suit", 2.4, 1.654, .0),
          "fire": ("station-fire", 2.4, 1.654, .0),
          "dash": ("dash-table", 2.4, 1.8, .0), "desk": ("decision-desk", 3.2, 1.564, .0),
          "cockpit": ("cockpit-home", .71, 1.537, .088),
          # e-ink: no light of its own, ink on paper that the room lights (paper below); drawn by design/next/tools/eink.py
          "brief": ("brief-1", 2.0, 1.2, .0), "shoe": ("shoe-label", 1.3, .78, .0)}
PAPER = {"brief", "shoe"}
SCREEN["acme"] = ("acme-book", 1.58, 1.112, .118)          # Acme Deposito on a folding phone, half folded like a book: two halves, each half of the picture
SCREEN["cmagic"] = ("chrona-magic", .71, 1.581, .088)     # Chrona, its Today screen in a magic moment, from the mockup

bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene

# ---------------------------------------------------------------- materials
def nodes(name):
    m = bpy.data.materials.new(name); m.use_nodes = True
    return m, m.node_tree.nodes, m.node_tree.links

def solid(name, base, metal=0.0, rough=.5, coat=0.0, grain=0.0, scale=40.0, emit=None, spec=.5):
    """a plain surface; grain adds a fine noise to the height and a little to the roughness"""
    m, n, l = nodes(name); p = n["Principled BSDF"]
    p.inputs["Base Color"].default_value = (*base, 1); p.inputs["Metallic"].default_value = metal
    p.inputs["Roughness"].default_value = rough; p.inputs["Coat Weight"].default_value = coat; p.inputs["Coat Roughness"].default_value = .08
    p.inputs["Specular IOR Level"].default_value = spec
    if emit: p.inputs["Emission Color"].default_value = (*emit[0], 1); p.inputs["Emission Strength"].default_value = emit[1]
    if grain:
        c, nz, b = n.new("ShaderNodeTexCoord"), n.new("ShaderNodeTexNoise"), n.new("ShaderNodeBump")
        nz.inputs["Scale"].default_value = scale; nz.inputs["Detail"].default_value = 8; nz.inputs["Roughness"].default_value = .65
        b.inputs["Strength"].default_value = grain; b.inputs["Distance"].default_value = .01
        l.new(c.outputs["Object"], nz.inputs[0]); l.new(nz.outputs[0], b.inputs["Height"]); l.new(b.outputs[0], p.inputs["Normal"])
    return m

def glass(name, tint=(1, 1, 1), rough=0.0, shadow=(.8, .8, .8), absorb=None, ior=1.5):
    """glass that lets light through to what is behind it; absorb = (colour, density) smokes the inside"""
    m, n, l = nodes(name); n.remove(n["Principled BSDF"]); out = n["Material Output"]
    g, t, lp, mx = n.new("ShaderNodeBsdfGlass"), n.new("ShaderNodeBsdfTransparent"), n.new("ShaderNodeLightPath"), n.new("ShaderNodeMixShader")
    g.inputs["Color"].default_value = (*tint, 1); g.inputs["Roughness"].default_value = rough; g.inputs["IOR"].default_value = ior
    t.inputs["Color"].default_value = (*shadow, 1)
    l.new(lp.outputs["Is Shadow Ray"], mx.inputs[0]); l.new(g.outputs[0], mx.inputs[1]); l.new(t.outputs[0], mx.inputs[2]); l.new(mx.outputs[0], out.inputs["Surface"])
    if absorb:
        v = n.new("ShaderNodeVolumeAbsorption"); v.inputs["Color"].default_value = (*absorb[0], 1); v.inputs["Density"].default_value = absorb[1]
        l.new(v.outputs[0], out.inputs["Volume"])
    return m

def light(name, col, power):
    m, n, l = nodes(name); n.remove(n["Principled BSDF"]); e = n.new("ShaderNodeEmission")
    e.inputs[0].default_value = (*col, 1); e.inputs[1].default_value = power; l.new(e.outputs[0], n["Material Output"].inputs[0]); return m

# ---------------------------------------------------------------- pieces
def mesh(name, bm, mat, bevel=0.0, seg=3, parent=None, smooth=True, angle=30):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); S.collection.objects.link(o); me.materials.append(mat)
    if bevel:
        b = o.modifiers.new("b", "BEVEL"); b.width = bevel; b.segments = seg; b.limit_method = "ANGLE"; b.angle_limit = math.radians(angle); b.harden_normals = True
    if smooth:
        for f in me.polygons: f.use_smooth = True
        try: me.set_sharp_from_angle(angle=math.radians(angle))
        except Exception: pass
    o.parent = parent; return o

def box(x0, x1, y0, y1, z0, z1, mat, bevel=.01, seg=3, name="box", parent=None):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    for v in bm.verts: v.co = Vector((x0 if v.co.x < 0 else x1, y0 if v.co.y < 0 else y1, z0 if v.co.z < 0 else z1))
    return mesh(name, bm, mat, bevel, seg, parent)

def outline(w, h, r, n=12):
    """a rounded rectangle, counter-clockwise, centred"""
    if r <= 0: return [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)]
    pts = []
    for cx, cz, a0 in ((w / 2 - r, -h / 2 + r, -90), (w / 2 - r, h / 2 - r, 0), (-w / 2 + r, h / 2 - r, 90), (-w / 2 + r, -h / 2 + r, 180)):
        for i in range(n + 1):
            a = math.radians(a0 + 90 * i / n); pts.append((cx + r * math.cos(a), cz + r * math.sin(a)))
    return pts

def leaf(w, h, r, side, n=12):
    """half of a rounded rectangle, left (-1) or right (1): round at its outer corners, square at the fold (x = 0)"""
    return [(min(px, 0) if side < 0 else max(px, 0), pz) for px, pz in outline(w, h, r, n)]

def plate(w, h, r, y0, y1, mat, bevel=0.0, seg=3, name="plate", parent=None, z=0.0, x=0.0, side=0):
    """a rounded plate that stands in x and z, from y0 (front) to y1"""
    bm = bmesh.new(); f = bm.faces.new([bm.verts.new((px + x, y0, pz + z)) for px, pz in dict.fromkeys(leaf(w, h, r, side) if side else outline(w, h, r))])
    e = bmesh.ops.extrude_face_region(bm, geom=[f])
    for v in [g for g in e["geom"] if isinstance(g, bmesh.types.BMVert)]: v.co.y = y1
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return mesh(name, bm, mat, bevel, seg, parent)

def cylinder(p, r, depth, mat, axis="Y", bevel=.006, sides=48, parent=None):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=sides, radius1=r, radius2=r, depth=depth)
    o = mesh("cyl", bm, mat, bevel, 2, parent); o.location = p
    if axis == "Y": o.rotation_euler = (math.pi / 2, 0, 0)
    if axis == "X": o.rotation_euler = (0, math.pi / 2, 0)
    return o

def ring(p, R, r, mat, parent=None):
    bm = bmesh.new(); bmesh.ops.create_circle(bm, segments=96, radius=R)
    me = bpy.data.meshes.new("ring"); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new("ring", me); S.collection.objects.link(o)
    bpy.context.view_layer.objects.active = o; o.select_set(True); bpy.ops.object.convert(target="CURVE"); o.select_set(False)
    o.data.bevel_depth = r; o.data.bevel_resolution = 4; o.data.materials.append(mat)
    o.location = p; o.rotation_euler = (math.pi / 2, 0, 0); o.parent = parent; return o

def cut(o, tools, op="DIFFERENCE"):
    for t in tools:
        m = o.modifiers.new("c", "BOOLEAN"); m.operation = op; m.object = t; m.solver = "EXACT"; t.hide_render = True
        if "b" in o.modifiers: o.modifiers.move(len(o.modifiers) - 1, 0)

SCREENS = []
def screen(kind, y, z, parent=None, border=0.0, spill=1.2, side=0):
    """the screen's glass: dark glass to the camera in the first pass, its own light in the second"""
    shot, w, h, r = SCREEN[kind]
    if border: plate(w + 2 * border, h + 2 * border, .03, y + .0006, y + .02, GLASSBLACK, name="edge", parent=parent, z=z)
    bm = bmesh.new(); uv = bm.loops.layers.uv.new()
    f = bm.faces.new([bm.verts.new((px, y, pz + z)) for px, pz in dict.fromkeys(leaf(w, h, r, side) if side else outline(w, h, r))])
    for lp in f.loops: lp[uv].uv = (lp.vert.co.x / w + .5, (lp.vert.co.z - z) / h + .5)
    bm.normal_update()
    if f.normal.y > 0: f.normal_flip()
    m, n, l = nodes("screen"); n.clear()
    img, em, em2 = n.new("ShaderNodeTexImage"), n.new("ShaderNodeEmission"), n.new("ShaderNodeEmission")
    img.image = bpy.data.images.load(str(HERE / "screens" / f"{shot}.png")); img.interpolation = "Cubic"; img.extension = "EXTEND"
    g = n.new("ShaderNodeBsdfPrincipled"); g.inputs["Base Color"].default_value = (.002, .002, .002, 1); g.inputs["Roughness"].default_value = .08; g.inputs["Specular IOR Level"].default_value = .25
    lp, mx, out = n.new("ShaderNodeLightPath"), n.new("ShaderNodeMixShader"), n.new("ShaderNodeOutputMaterial")
    em2.inputs[1].default_value = spill
    for a in (em, em2): l.new(img.outputs[0], a.inputs[0])
    l.new(lp.outputs["Is Camera Ray"], mx.inputs[0]); l.new(em2.outputs[0], mx.inputs[1]); l.new(g.outputs[0], mx.inputs[2]); l.new(mx.outputs[0], out.inputs[0])
    o = mesh("screen", bm, m, parent=parent, smooth=False)
    SCREENS.append((o, m.node_tree, em, out)); return o

def paper(kind, y, z, parent=None):
    """an e-ink screen: a matt sheet with the picture printed on it, lit by the room like everything else"""
    shot, w, h, r = SCREEN[kind]
    bm = bmesh.new(); uv = bm.loops.layers.uv.new()
    f = bm.faces.new([bm.verts.new((px, y, pz + z)) for px, pz in ((-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2))])
    for lp in f.loops: lp[uv].uv = (lp.vert.co.x / w + .5, (lp.vert.co.z - z) / h + .5)
    bm.normal_update()
    if f.normal.y > 0: f.normal_flip()
    m, n, l = nodes("paper"); p = n["Principled BSDF"]; p.inputs["Roughness"].default_value = .6; p.inputs["Specular IOR Level"].default_value = .08
    img, mx = n.new("ShaderNodeTexImage"), n.new("ShaderNodeMix"); mx.data_type = "RGBA"
    img.image = bpy.data.images.load(str(HERE / "screens" / f"{shot}.png")); img.interpolation = "Cubic"; img.extension = "EXTEND"
    mx.inputs[6].default_value = (.009, .009, .010, 1); mx.inputs[7].default_value = (.60, .605, .58, 1)
    l.new(img.outputs[0], mx.inputs[0]); l.new(mx.outputs[2], p.inputs["Base Color"])
    return mesh("paper", bm, m, parent=parent, smooth=False)

def area(p, to, w, h, power, col=(1, 1, 1), spread=180):
    d = bpy.data.lights.new("a", "AREA"); d.shape = "RECTANGLE"; d.size, d.size_y, d.energy, d.color = w, h, power, col
    d.spread = math.radians(spread)
    o = bpy.data.objects.new("a", d); S.collection.objects.link(o); o.location = p
    o.rotation_euler = (Vector(to) - Vector(p)).to_track_quat("-Z", "Y").to_euler(); return o

def sun(direction, strength, col, angle=2.0):
    d = bpy.data.lights.new("sun", "SUN"); d.energy = strength; d.color = col; d.angle = math.radians(angle)
    o = bpy.data.objects.new("sun", d); S.collection.objects.link(o)
    o.rotation_euler = Vector(direction).to_track_quat("-Z", "Y").to_euler(); return o

def unseen(o, shadow=True):
    o.visible_camera = o.visible_glossy = o.visible_diffuse = o.visible_transmission = False; o.visible_shadow = shadow; return o

def empty(at=(0, 0, 0), rot=(0, 0, 0)):
    o = bpy.data.objects.new("unit", None); S.collection.objects.link(o); o.location = at; o.rotation_euler = rot; return o


def panel(kind, edge, lean=7.0, rest=0.0):
    """the screen as it is: a thin panel of glass with a fine metal edge, leaning back on whatever is behind it at y = rest"""
    _, w, h, r = SCREEN[kind]
    e, T = (.014, .085) if r else (.07, .1)
    W, H, th = w + 2 * e, h + 2 * e, math.radians(lean)
    root = empty((0, rest - H * math.sin(th) - .004, .002), (-th, 0, 0))
    if kind in PAPER:                                                             # e-ink sits in a plain white shell
        e, T = .05, .05; W, H = w + 2 * e, h + 2 * e; root.location.y = rest - H * math.sin(th) - .004
        plate(W, H, .055, -T, 0, solid("case", (.80, .795, .78), rough=.38, spec=.35), .014, 4, "panel", root, z=H / 2)
        plate(w + .014, h + .014, 0, -T - .001, -T + .02, solid("gap", (.10, .10, .098), rough=.8), name="gap", parent=root, z=H / 2)
        paper(kind, -T - .0022, H / 2, root)
        return root, Vector((0, root.location.y + H / 2 * math.sin(th) - T, H / 2 * math.cos(th))), H
    plate(W, H, r + e if r else .06, -T, 0, edge, .012, 3, "panel", root, z=H / 2)
    plate(W - .012, H - .012, r + e - .006 if r else .054, -T - .0015, -T + .01, GLASSBLACK, name="face", parent=root, z=H / 2)
    screen(kind, -T - .0022, H / 2, root)
    mid = Vector((0, root.location.y + H / 2 * math.sin(th) - T, H / 2 * math.cos(th)))
    return root, mid, H

def book(kind, edge, fold=24.0):
    """a plain folding phone standing on its lower edge, half folded: two leaves, each turned forward by fold degrees at the hinge"""
    _, w, h, r = SCREEN[kind]; e, T = .026, .048; W, H = w + 2 * e, h + 2 * e; root = empty()
    for side in (-1, 1):
        lf = empty((0, 0, 0), (0, 0, math.radians(-fold * side))); lf.parent = root
        plate(W, H, r + e, -T, 0, edge, .010, 3, "panel", lf, z=H / 2, side=side)
        plate(W - .012, H - .012, r + e - .006, -T - .0015, -T + .01, GLASSBLACK, name="face", parent=lf, z=H / 2, side=side)
        screen(kind, -T - .0022, H / 2, lf, side=side)
    cylinder((0, -.012, H / 2), .02, H - .03, edge, "Z", .004, 40, root)
    return root, Vector((0, -.2, H / 2)), H

def camera(kind, mid, side=-1.9):
    """the same view in every world: a little from the left, a little from above"""
    target = mid + Vector((0, 0, -.06)); dist = 10.4 if kind == "phone" else 15.6
    return dict(cam=target + Vector((side, -dist, .95)), to=target, lens=84, focus=mid, f=20)

def only(lights, root):
    """these lights touch the panel alone"""
    c = bpy.data.collections.new("panel"); roots = root if isinstance(root, (list, tuple)) else [root]
    for o in S.objects:
        if o.parent in roots: c.objects.link(o)
    for q in lights: q.light_linking.receiver_collection = c

# ================================================================ world one: Daylight
def day(kind):
    global GLASSBLACK
    ALU = solid("alu", (.80, .80, .81), metal=1, rough=.32, grain=.03, scale=300)
    PLASTER = solid("plaster", (.74, .70, .64), rough=.85, grain=.10, scale=60)
    HOLE = solid("hole", (.012, .012, .012), rough=.7)
    GLASSBLACK = solid("glassblack", (.004, .004, .005), rough=.08, spec=.3)
    m, n, l = nodes("frost"); p = n["Principled BSDF"]                 # frosted glass: milky, with a trace of green at the edge
    p.inputs["Base Color"].default_value = (.90, .96, .93, 1); p.inputs["Roughness"].default_value = .34; p.inputs["Transmission Weight"].default_value = .82
    t, lp, mx = n.new("ShaderNodeBsdfTransparent"), n.new("ShaderNodeLightPath"), n.new("ShaderNodeMixShader"); t.inputs["Color"].default_value = (.86, .93, .90, 1)
    l.new(lp.outputs["Is Shadow Ray"], mx.inputs[0]); l.new(p.outputs[0], mx.inputs[1]); l.new(t.outputs[0], mx.inputs[2]); l.new(mx.outputs[0], n["Material Output"].inputs["Surface"])
    FROST = m
    _, w, h, _ = SCREEN[kind]
    box(-40, 40, 0, .5, -30, 30, PLASTER, 0, name="wall")
    half = w / 2 + 1.35
    box(-half, half, -1.12, .05, -.075, 0, FROST, .012, 3, "shelf")                         # a thick shelf of frosted glass
    pane = plate(w + 1.1, h + 1.3, .16, -.05, 0, FROST, .01, 3, "pane", z=(h + 1.3) / 2, x=w * .5 + .32)   # a frosted pane leans on the wall
    pane.location = (0, -.17, 0); pane.rotation_euler = (math.radians(-3.2), 0, 0)
    root, mid, H = panel(kind, ALU, 7, -.13)
    d = Vector((.66, .50, -.56)).normalized()                         # the sun: from the left, low
    sun(d, 4.6, (1, .90, .76), .7)
    t = 9.0 / d.y; off = Vector((-d.x * t, 0, -d.z * t)); a = w / 2   # a window far behind the camera shapes the light
    patch = [(-a - 2.0, -4), (a + 9, -4), (a + 9, h + 2.4), (-a - .7, h + 2.4)]
    bm = bmesh.new(); inner = [bm.verts.new((x + off.x, -9, z + off.z)) for x, z in patch]
    outer = [bm.verts.new((x + off.x, -9, z + off.z)) for x, z in ((-60, -60), (60, -60), (60, 60), (-60, 60))]
    for i in range(4): bm.faces.new([outer[i], outer[(i + 1) % 4], inner[(i + 1) % 4], inner[i]])
    unseen(mesh("window", bm, HOLE, smooth=False))
    S.world.node_tree.nodes["Background"].inputs[0].default_value = (.80, .85, .97, 1); S.world.node_tree.nodes["Background"].inputs[1].default_value = .36
    area((5, -9, 3), (0, 0, 1), 8, 6, 120, (.92, .95, 1))             # the room answering the sun, from the right
    return dict(camera(kind, mid), expo=1.0, bloom=.0)

# ================================================================ world two: Dark glass
def dark(kind):
    global GLASSBLACK
    SMOKE = glass("smoke", (.70, .67, .64), rough=0, shadow=(.6, .58, .56))
    GRAPHITE = solid("graphite", (.035, .035, .04), metal=.6, rough=.42, grain=.03, scale=200)
    STEEL = solid("steel", (.62, .62, .64), metal=1, rough=.24)
    BENCH = solid("bench", (.012, .012, .013), rough=.13, spec=.6, grain=.01, scale=14)
    DEEP = solid("deep", (.20, .19, .18), rough=.8, grain=.06, scale=30)
    WASH = light("wash", (1, .70, .42), 13)
    WARM = light("warm", (1, .72, .44), 16)
    GLASSBLACK = solid("glassblack", (.004, .004, .005), rough=.08, spec=.3)
    _, w, h, _ = SCREEN[kind]
    box(-60, 60, -60, 1.6, -3, 0, BENCH, 0, name="bench")             # polished black stone under everything
    seam, pitch, gap = -(w / 2 + .85), 3.6 if kind == "phone" else 4.6, .03
    for k in range(-5, 6):                                            # a wall of smoked glass sheets; warm light stands in the seams
        x = seam + k * pitch
        box(x + gap / 2, x + pitch - gap / 2, 0, .08, .015, 9, SMOKE, .008, 2, "sheet")
        box(x - .01, x + .01, .26, .28, .05, 9, WARM, 0, name="line")
        box(x - .07, x + .07, .36, 1.12, 0, 9, GRAPHITE, .01, name="post")
        box(x - .05, x + .05, 1.14, 1.16, .05, 9, WASH, 0, name="wash")              # and washes the wall behind
    for z, y in ((.55, .8), (1.75, .62), (2.95, .8)): box(-30, 30, y, y + .09, z - .045, z + .045, GRAPHITE, .008, name="rail")
    for z in (1.18, 1.3): cylinder((0, .5, z), .034, 60, STEEL, "X", 0)   # two pipes run behind the glass
    box(-60, 60, 1.3, 1.5, 0, 9, DEEP, 0, name="back")
    root, mid, H = panel(kind, GRAPHITE, 7, 0)
    S.world.node_tree.nodes["Background"].inputs[1].default_value = 0
    rims = [area((-1.0, -1.0, 7.5), (0, -.2, 1.0), 6, .6, 260, (1, .93, .86), 90),
            area((6.5, -2.6, 1.6), (0, -.2, 1.0), .4, 4.2, 110, (.86, .92, 1), 90),
            area((-6.5, -4, 2.0), (0, -.2, 1.0), .4, 4.2, 60, (1, .95, .9), 90)]
    only(rims, root)
    return dict(camera(kind, mid), expo=1.0, bloom=.55)

# ================================================================ world two, second take: dark glass in a concrete room
def cast(name, lo, hi, rough=.8, pits=.55, cloud=.9):
    """cast concrete: a cloudy tone, a fine grain and air holes; every cast piece comes out a little different"""
    m, n, l = nodes(name); p = n["Principled BSDF"]; p.inputs["Roughness"].default_value = rough; p.inputs["Specular IOR Level"].default_value = .35
    co, info, add = n.new("ShaderNodeTexCoord"), n.new("ShaderNodeObjectInfo"), n.new("ShaderNodeVectorMath")
    sc = n.new("ShaderNodeVectorMath"); sc.operation = "SCALE"; sc.inputs["Scale"].default_value = 40
    l.new(info.outputs["Random"], sc.inputs[0]); l.new(co.outputs["Object"], add.inputs[0]); l.new(sc.outputs[0], add.inputs[1])
    big, fine, vor = n.new("ShaderNodeTexNoise"), n.new("ShaderNodeTexNoise"), n.new("ShaderNodeTexVoronoi")
    big.inputs["Scale"].default_value = cloud; big.inputs["Detail"].default_value = 7; big.inputs["Roughness"].default_value = .62
    fine.inputs["Scale"].default_value = 70; fine.inputs["Detail"].default_value = 8; fine.inputs["Roughness"].default_value = .7
    vor.inputs["Scale"].default_value = 7.5
    for t in (big, fine, vor): l.new(add.outputs[0], t.inputs["Vector"])
    ramp = n.new("ShaderNodeValToRGB"); ramp.color_ramp.elements[0].position = .32; ramp.color_ramp.elements[1].position = .72
    ramp.color_ramp.elements[0].color = (*lo, 1); ramp.color_ramp.elements[1].color = (*hi, 1)
    tone, hsv = n.new("ShaderNodeMapRange"), n.new("ShaderNodeHueSaturation")
    tone.inputs["To Min"].default_value = .84; tone.inputs["To Max"].default_value = 1.16
    l.new(big.outputs[0], ramp.inputs[0]); l.new(info.outputs["Random"], tone.inputs["Value"]); l.new(ramp.outputs[0], hsv.inputs["Color"])
    l.new(tone.outputs[0], hsv.inputs["Value"]); l.new(hsv.outputs[0], p.inputs["Base Color"])
    # air holes: a pit in about one cell in four
    hole = n.new("ShaderNodeMapRange"); hole.inputs["From Max"].default_value = .11
    pick, dig, keep = n.new("ShaderNodeMath"), n.new("ShaderNodeMath"), n.new("ShaderNodeMath")
    pick.operation = "GREATER_THAN"; pick.inputs[1].default_value = .62; dig.operation = "MULTIPLY"; keep.operation = "SUBTRACT"; keep.inputs[0].default_value = 1
    inv = n.new("ShaderNodeMath"); inv.operation = "SUBTRACT"; inv.inputs[0].default_value = 1
    l.new(vor.outputs["Distance"], hole.inputs["Value"]); l.new(hole.outputs[0], inv.inputs[1]); l.new(vor.outputs["Color"], pick.inputs[0])
    l.new(pick.outputs[0], dig.inputs[0]); l.new(inv.outputs[0], dig.inputs[1]); l.new(dig.outputs[0], keep.inputs[1])
    b1, b2 = n.new("ShaderNodeBump"), n.new("ShaderNodeBump")
    b1.inputs["Strength"].default_value = pits; b1.inputs["Distance"].default_value = .05; b2.inputs["Strength"].default_value = .16; b2.inputs["Distance"].default_value = .01
    l.new(keep.outputs[0], b1.inputs["Height"]); l.new(fine.outputs[0], b2.inputs["Height"]); l.new(b1.outputs[0], b2.inputs["Normal"]); l.new(b2.outputs[0], p.inputs["Normal"])
    return m

def raw(kind, lit=False, bare=False):
    """lit = the same room by day: sun from the left, sky in the slot.
    bare = the room alone, as a gallery: no slot, no rods, no glass sheet; the glass is drawn live on the page instead"""
    global GLASSBLACK
    WALL = cast("concrete", (.30, .29, .275), (.50, .49, .47)) if lit else cast("concrete", (.085, .082, .078), (.19, .185, .175))
    PLINTH = (cast("plinth", (.20, .196, .188), (.34, .335, .32), rough=.34, pits=.12, cloud=.5) if lit else
              cast("plinth", (.05, .049, .047), (.10, .098, .094), rough=.30, pits=.12, cloud=.5))   # the floor is honed, so it holds a soft mirror
    SMOKE = glass("smoke", (.72, .71, .69), rough=0, shadow=(.66, .65, .63)) if lit else glass("smoke", (.60, .58, .56), rough=0, shadow=(.55, .53, .51))
    ROD = glass("rod", (.95, .96, .95), rough=.02, shadow=(.9, .9, .9))
    GRAPHITE = solid("graphite", (.035, .035, .04), metal=.6, rough=.42, grain=.03, scale=200)
    WARM, BACK = (light("warm", (.9, .95, 1), 2.5), light("back", (.86, .92, 1), 5)) if lit else (light("warm", (1, .68, .40), 14), light("back", (1, .62, .34), .5))
    GLASSBLACK = solid("glassblack", (.004, .004, .005), rough=.08, spec=.3)
    _, w, h, _ = SCREEN[kind]; wide = kind == "wide"
    box(-60, 60, -60, 1.7, -4, 0, PLINTH, 0, name="floor")            # a honed concrete floor
    sc = -(w / 2 + (1.25 if wide else 1.0)); a, b = sc - .4, sc + .4  # a slot in the wall, floor to ceiling
    seam = round(h * .56, 2); D = 1.7                                  # the wall is cast in lifts and bays; the joints and tie holes show
    bays = [(-60, a - 8.8), (a - 8.8, a - 4.4), (a - 4.4, a), (b, b + 4.4), (b + 4.4, b + 8.8), (b + 8.8, 60)]
    if bare: bays = [(-60, b - 8.8), (b - 8.8, b - 4.4), (b - 4.4, b), (b, b + 4.4), (b + 4.4, b + 8.8), (b + 8.8, 60)]
    for x0, x1 in bays:
        for z0, z1 in ((0, seam), (seam, 9.5)):
            pc = box(x0, x1, 0, D, z0, z1, WALL, .012, 2, "cast")
            inset, up = (1.1, 1.05 if wide else .82) if bare else (.7, .62)      # in the bare room the tie holes sit above the screen, two to a bay
            ties = [cylinder((x, 0, z0 + up), .09, .4, WALL, "Y", 0, 32) for x in (x0 + inset, x1 - inset) if -9 < x < 9 and z0 > 0]
            if ties: cut(pc, ties)
    n = 0 if bare else 8                                               # the slot is closed with glass rods; a warm light stands behind them
    for k in range(n): cylinder((a + (k + .5) * .8 / n, .5, 4.6), .8 / n / 2 - .001, 9.6, ROD, "Z", 0, 28)
    if not bare:
        box(sc - .05, sc + .05, 1.15, 1.2, 0, 9.5, WARM, 0, name="line")
        box(a - .2, b + .2, D, D + .1, 0, 9.5, BACK, 0, name="backing")
    e = .014 if kind == "phone" else .07; Hp = h + 2 * e               # a sheet of smoked glass leans on the wall; the panel leans on the glass
    hs, th, T = h + (.34 if wide else .30), math.radians(3.0), .1
    x0, x1 = -(w / 2 + .36), w / 2 + (1.55 if wide else 1.15)
    if bare: root, mid, H = panel(kind, GRAPHITE, 7, 0)
    else:
        sheet = plate(x1 - x0, hs, 0, -T, 0, SMOKE, .01, 2, "sheet", z=hs / 2, x=(x0 + x1) / 2)
        sy = -hs * math.sin(th) - .012; sheet.location = (0, sy, 0); sheet.rotation_euler = (-th, 0, 0)
        root, mid, H = panel(kind, GRAPHITE, 7, sy - T + Hp * math.cos(math.radians(7)) * math.tan(th))
    if lit:
        d = Vector((.70, .46, -.55)).normalized(); sun(d, 4.4, (1, .90, .76), .8)     # low sun from the left, cut by a window we never see
        t = 9.0 / d.y; off = Vector((-d.x * t, 0, -d.z * t)); q = w / 2
        patch = [(-q - 3.3, -4), (q + 9, -4), (q + 9, h + 2.6), (-q - 2.0, h + 2.6)]
        if bare: patch = [(-q - 2.3, -4), (q + 9, -4), (q + 9, h + 2.6), (-q - 1.0, h + 2.6)]     # the sun's edge crosses the wall
        bm = bmesh.new(); inner = [bm.verts.new((x + off.x, -9, z + off.z)) for x, z in patch]
        outer = [bm.verts.new((x + off.x, -9, z + off.z)) for x, z in ((-60, -60), (60, -60), (60, 60), (-60, 60))]
        for i in range(4): bm.faces.new([outer[i], outer[(i + 1) % 4], inner[(i + 1) % 4], inner[i]])
        unseen(mesh("window", bm, solid("hole", (.012, .012, .012), rough=.7), smooth=False))
        S.world.node_tree.nodes["Background"].inputs[0].default_value = (.80, .85, .97, 1); S.world.node_tree.nodes["Background"].inputs[1].default_value = .38
        area((5, -9, 3), (0, 0, 1), 8, 6, 110, (.92, .95, 1))
        return dict(camera(kind, mid), expo=1.0, bloom=.0)
    S.world.node_tree.nodes["Background"].inputs[1].default_value = 0
    rake = area((b + .15, -.42, 2.0), (b + 7, -.05, 1.3), .25, 4.4, 420, (1, .74, .48), 120)   # the slot's light rakes along the wall
    rake.visible_glossy = False
    area((0, -.9, 8.2), (0, -.05, 0), 30, .35, 300, (.9, .94, 1), 34)       # a hidden strip in the ceiling grazes the wall
    area((7, -11, 5), (0, 0, 1), 8, 6, 22, (.82, .90, 1))                  # the rest of the room, barely
    rims = [area((-1.0, -1.0, 7.5), (0, -.2, 1.0), 6, .6, 240, (1, .93, .86), 90),
            area((6.5, -2.6, 1.6), (0, -.2, 1.0), .4, 4.2, 100, (.86, .92, 1), 90),
            area((-6.5, -4, 2.0), (0, -.2, 1.0), .4, 4.2, 60, (1, .95, .9), 90)]
    only(rims, root)
    return dict(camera(kind, mid), expo=1.0, bloom=.5)

def hall(kind, lit=False):
    """the gallery wall for a landing page: row = four works leaning in a row, with wall above them for a headline; empty = the wall alone"""
    global GLASSBLACK
    WALL = cast("concrete", (.30, .29, .275), (.50, .49, .47)) if lit else cast("concrete", (.085, .082, .078), (.19, .185, .175))
    FLOOR = (cast("plinth", (.20, .196, .188), (.34, .335, .32), rough=.34, pits=.12, cloud=.5) if lit else
             cast("plinth", (.05, .049, .047), (.10, .098, .094), rough=.30, pits=.12, cloud=.5))
    GRAPHITE = solid("graphite", (.035, .035, .04), metal=.6, rough=.42, grain=.03, scale=200)
    GLASSBLACK = solid("glassblack", (.004, .004, .005), rough=.08, spec=.3)
    row = kind == "row"
    box(-80, 80, -80, 1.7, -4, 0, FLOOR, 0, name="floor")
    seam, D, pitch = .93, 1.7, 4.4
    for i in range(-16, 16):
        x0 = i * pitch + 1.3; x1 = x0 + pitch
        for z0, z1 in ((0, seam), (seam, 4.3), (4.3, 10.3)):                 # three lifts; the tie holes sit high, under the upper joint,
            pc = box(x0, x1, 0, D, z0, z1, WALL, .012, 2, "cast")            # so the wall between them and the works stays clear for a headline
            ties = [cylinder((x, 0, 3.7), .09, .4, WALL, "Y", 0, 32) for x in (x0 + 1.1, x1 - 1.1) if abs(x) < 24 and z0 == seam]
            if ties: cut(pc, ties)
    kinds = ["komunal", "phone", "kitchen", "wide"] if row else []
    gap = .95; total = sum(SCREEN[k][1] for k in kinds) + gap * (len(kinds) - 1); x = -total / 2; roots = []
    for k in kinds:
        root, mid, H = panel(k, GRAPHITE, 7, 0); root.location.x = x + SCREEN[k][1] / 2; roots.append(root); x += SCREEN[k][1] + gap
    half = total / 2 if row else 1.2
    target = Vector((0, -.2, 1.9 if row else 2.0)); dist = 27.0 if row else 20.0
    cam = dict(cam=target + Vector((-3.4 if row else -1.9, -dist, 1.3)), to=target, lens=84, focus=Vector((0, -.25, .9)), f=28)
    if lit:
        d = Vector((.70, .46, -.55)).normalized(); sun(d, 4.4, (1, .90, .76), .8)
        t = 9.0 / d.y; off = Vector((-d.x * t, 0, -d.z * t))
        patch = [(-half - 2.6, -40), (half + 30, -40), (half + 30, 16), (-half + 1.6, 16)]
        bm = bmesh.new(); inner = [bm.verts.new((px + off.x, -9, pz + off.z)) for px, pz in patch]
        outer = [bm.verts.new((px + off.x, -9, pz + off.z)) for px, pz in ((-90, -90), (90, -90), (90, 90), (-90, 90))]
        for i in range(4): bm.faces.new([outer[i], outer[(i + 1) % 4], inner[(i + 1) % 4], inner[i]])
        unseen(mesh("window", bm, solid("hole", (.012, .012, .012), rough=.7), smooth=False))
        S.world.node_tree.nodes["Background"].inputs[0].default_value = (.80, .85, .97, 1); S.world.node_tree.nodes["Background"].inputs[1].default_value = .38
        area((5, -9, 3), (0, 0, 1), 8, 6, 110, (.92, .95, 1))
        return dict(cam, expo=1.0, bloom=.0)
    S.world.node_tree.nodes["Background"].inputs[1].default_value = 0
    L = -half - 1.3
    rake = area((L, -.5, 2.6), (L + 9, -.05, 1.8), .3, 5.6, 900 if row else 420, (1, .74, .48), 120)   # one warm light rakes along the wall from the left
    rake.visible_glossy = False
    area((0, -.9, 9.4), (0, -.05, 0), 44, .35, 420, (.9, .94, 1), 34)
    area((7, -14, 6), (0, 0, 1), 10, 7, 40, (.82, .90, 1))
    if roots:
        rims = [area((0, -1.0, 7.5), (0, -.2, 1.0), 14, .6, 520, (1, .93, .86), 90),
                area((half + 3, -2.6, 1.6), (0, -.2, 1.0), .4, 4.2, 160, (.86, .92, 1), 90),
                area((-half - 3, -4, 2.0), (0, -.2, 1.0), .4, 4.2, 100, (1, .95, .9), 90)]
        only(rims, roots)
    return dict(cam, expo=1.0, bloom=.4)

# ================================================================ one room for each project
def window(d, patch, far=90):
    """the sun reaches the wall only inside this patch (x and z on the wall), as if cut by a window we never see"""
    t = 9.0 / d.y; off = Vector((-d.x * t, 0, -d.z * t))
    bm = bmesh.new(); inner = [bm.verts.new((px + off.x, -9, pz + off.z)) for px, pz in patch]
    outer = [bm.verts.new((px + off.x, -9, pz + off.z)) for px, pz in ((-far, -far), (far, -far), (far, far), (-far, far))]
    for i in range(4): bm.faces.new([outer[i], outer[(i + 1) % 4], inner[(i + 1) % 4], inner[i]])
    unseen(mesh("window", bm, solid("hole", (.012, .012, .012), rough=.7), smooth=False))

# another view of a room that is already built: the room, then what the camera does differently. "shift" moves the view sideways
# and up by that share of the frame without turning it (the kitchen's niche goes right, so a headline has the wall on the left);
# "off", "to" and "lens" stand the camera somewhere else
VIEWS = {"kitchenside": ("kitchen", dict(shift=(-.2, 0))), "dashside": ("dash", dict(shift=(-.12, 0))),
         "deskside": ("desk", dict(shift=(-.2, 0))), "cockpitside": ("cockpit", dict(shift=(-.13, 0))),
         "chronaside": ("chrona", dict(shift=(-.13, 0))), "acmeside": ("acme", dict(shift=(-.17, .01)))}
ROOMS = {  # scene: the screen it shows, and whether it is day
    "linkaja": ("phone", True), "komunal": ("komunal", True), "kitchen": ("kitchen", False), "crew": ("wide", False),
    "medic": ("medic", False), "suit": ("suit", False),                           # the same long wall as crew, the camera moves
    "fire": ("fire", False),                                                      # the crew wall in an alarm: same spot, same camera, the warm light turned low
    "door": (None, False), "doorday": (None, True),
    "dash": ("dash", False), "desk": ("desk", False), "cockpit": ("cockpit", False), "brief": ("brief", True), "shoe": ("shoe", False), "chrona": ("cmagic", True), "acme": ("acme", False),   # on the table, on the bench, against the pier
    # places with no work in them yet, to show the set: where each remaining project will stand
    "bench": (None, True), "pier": (None, True), "steps": (None, True), "table": (None, True), "recesses": (None, True),
    "doorstep": (None, True)}
PLACES = {  # an empty place: what the camera looks at, where it stands from there, and its lens
    "bench": ((-.4, -3.4, .5), (8.5, -13.5, 3.4), 50), "pier": ((.2, -3.6, 2.0), (-3.6, -13, -.2), 62),
    "steps": ((1.0, -1.3, 1.5), (-6.0, -11, 1.0), 62), "table": ((0, -1.0, 1.25), (3.4, -12, 1.2), 70),
    "recesses": ((.3, 0, 2.05), (5.5, -10, .3), 70), "doorstep": ((3.9, -1.5, 1.7), (-6.0, -13, .2), 62)}

def room(kind):
    """the same cast concrete for every project, but each one gets its own place in it and its own camera:
    linkaja = on a ledge, seen from the right and a little from below; komunal = in a corner, seen from the left and above;
    kitchen = in a niche with its own light, seen square on; crew = on the floor, seen low along the wall;
    medic, suit = the same long wall as crew, from the right and above, and close and square on;
    dash = on the table under one warm lamp, seen from the right and above; desk = on the seat of a long bench, leaning on its
    back, in a band of moonlight, seen low from the left; cockpit = against the pier, a warm light on the wall behind it,
    seen from the right and near the floor;
    acme = half open on broad steps, under a warm lamp;
    bench, pier, steps, table, recesses, doorstep = places with no work in them yet;
    door, doorday = no work at all: the wall and a doorway of light, for a landing page"""
    global GLASSBLACK
    k, lit = ROOMS[kind]
    WALL = cast("concrete", (.30, .29, .275), (.50, .49, .47)) if lit else cast("concrete", (.085, .082, .078), (.19, .185, .175))
    FLOOR = (cast("plinth", (.20, .196, .188), (.34, .335, .32), rough=.34, pits=.12, cloud=.5) if lit else
             cast("plinth", (.05, .049, .047), (.10, .098, .094), rough=.30, pits=.12, cloud=.5))
    GRAPHITE = solid("graphite", (.035, .035, .04), metal=.6, rough=.42, grain=.03, scale=200)
    GLASSBLACK = solid("glassblack", (.004, .004, .005), rough=.08, spec=.3)
    door = kind.startswith("door")
    box(-80, 80, -80, 30 if door else 1.7, -4, 0, FLOOR, 0, name="floor")
    seam, D, pitch = .93, 1.7, 4.4
    shift = -1.2 if door else {"kitchen": -2.2, "recesses": -2.2, "pier": 2.6, "dash": 2.2, "desk": .4, "cockpit": 2.9, "brief": -1.6, "shoe": 2.7}.get(kind, 1.3)      # where the joints fall
    tools = []                                                                    # holes in the wall: the tool, its x range, its top
    if kind == "kitchen": tools = [(box(-1.7, 1.7, -.2, 1.1, 1.0, 3.3, WALL, 0, name="niche"), -1.7, 1.7, 3.3)]   # a niche: sill, back and head
    if door: tools = [(box(3.2, 5.6, -.2, D + .2, -.1, 7.0, WALL, 0, name="doorway"), 3.2, 5.6, 7.0)]
    if kind == "recesses":                                                        # a row of small recesses, one for each small thing
        tools = [(box(c - .5, c + .5, -.2, .7, 1.55, 2.55, WALL, 0, name="recess"), c - .5, c + .5, 2.55) for c in (-3.2, -1.6, 0, 1.6, 3.2)]
    for i in range(-16, 16):
        x0 = i * pitch + shift; x1 = x0 + pitch
        for z0, z1 in ((0, seam), (seam, 4.3), (4.3, 10.3)):
            pc = box(x0, x1, 0, D, z0, z1, WALL, .012, 2, "cast")
            ties = [cylinder((x, 0, 3.7), .09, .4, WALL, "Y", 0, 32) for x in (x0 + 1.1, x1 - 1.1) if abs(x) < 24 and z0 == seam]
            hit = [t for t, xa, xb, top in tools if x0 < xb and x1 > xa and z0 < top and (door or z1 > .95)]        # a door is cut down to the floor
            if ties or hit: cut(pc, ties + hit)
    rest, up, x, lean = 0.0, 0.0, 0.0, 7
    if kind == "linkaja":                                                         # a ledge runs along the wall
        for i in range(-8, 8): box(i * pitch + shift, (i + 1) * pitch + shift, -1.5, 0, 0, .9, WALL, .012, 2, "ledge")
        up = .9
    if kind == "komunal":                                                         # a second wall meets the first
        for j in range(0, 12):
            for z0, z1 in ((0, seam), (seam, 4.3), (4.3, 10.3)):
                pc = box(1.35, 1.35 + D, -(j + 1) * pitch, -j * pitch, z0, z1, WALL, .012, 2, "side")
                if z0 == seam: cut(pc, [cylinder((1.35, -j * pitch - y, 3.7), .09, .4, WALL, "X", 0, 32) for y in (1.1, 3.3)])
        x = .1
    if kind == "kitchen": rest, up = 1.1, 1.0
    if kind in ("bench", "desk"):                                                 # a long bench with a back, cast out of the floor
        end = -3.1 if kind == "desk" else -4.6                                    # the desk's bench is shorter, so its end is in the picture
        box(end, 4.6, -4.6, -2.6, 0, .5, WALL, .012, 2, "seat"); box(end, 4.6, -2.95, -2.6, .5, 1.15, WALL, .012, 2, "back")
    if kind in ("pier", "cockpit"): box(-.6, .8, -4.4, -3.0, 0, 10.3, WALL, .012, 2, "pier")   # a pier standing free of the wall
    if kind == "steps":                                                           # a flight of steps climbing along the wall
        for i in range(12): box(-2.2 + i * .78, 40, -2.6, 0, i * .26, (i + 1) * .26, WALL, .008, 2, "step")
    if kind in ("table", "dash"):                                                 # a table: a slab on two blades
        box(-2.3, 2.3, -2.0, -.12, .98, 1.12, WALL, .012, 2, "top")
        for a in (-1.95, 1.8): box(a, a + .15, -1.9, -.25, 0, .98, WALL, .008, 2, "leg")
    if kind == "dash": up = 1.12                                                  # on the table top, leaning back to the wall
    if kind == "desk":                                                            # on the seat, leaning on the top edge of the bench's back
        lean, up = 12, .5
        rest = -2.95 + (SCREEN[k][2] + .14) * math.sin(math.radians(lean)) - (1.15 - up) * math.tan(math.radians(lean))
    if kind == "cockpit": rest, x = -4.4, .1                                      # on the floor, against the face of the pier
    if kind == "shoe":                                                            # a ledge along the wall; the label stands on it like the phones do
        box(-30, 30, -1.5, -.01, .5, .9, WALL, .014, 2, "ledge"); up, lean = .9, 9
    if kind == "brief":                                                           # a low block beside a bed that is not in the picture
        box(-1.75, 1.75, -1.9, -.03, 0, 1.3, WALL, .014, 2, "block"); up, lean = 1.3, 9
    if kind == "chrona":                                                          # a free-standing block in front of the wall, the phone leaning on the wall behind it
        box(-1.5, 1.5, -1.5, -.03, 0, .72, WALL, .014, 2, "block"); up, lean = .72, 9
    root = mid = None; w = 2.4
    if kind == "acme":                                                            # broad steps along the wall; the phone stands open on one of them
        for i in range(6): box(-2.35 + i * 3.7, 40, -3.4, 0, i * .42, (i + 1) * .42, WALL, .012, 2, "step")
        rest, up, x = -1.7, .42, -.35
    if k:
        root, mid, H = book(k, GRAPHITE) if kind == "acme" else panel(k, GRAPHITE, lean, rest)
        if kind == "acme": root.location.y, mid.y = rest, mid.y + rest
        root.location.x = x; root.location.z += up; mid = mid + Vector((x, 0, up)); w = SCREEN[k][1]
    cams = {"linkaja": ((5.4, -9.0, -.55), 70), "komunal": ((-5.0, -8.6, 1.9), 70), "kitchen": ((2.4, -13.5, .7), 84), "crew": ((-9.5, -12.5, -.62), 62),
            "medic": ((6.2, -8.6, 2.0), 70), "suit": ((-1.6, -11.5, -.1), 84),
            "dash": ((5.4, -10.6, 2.7), 70), "desk": ((-6.4, -12.0, 1.3), 62), "cockpit": ((4.0, -8.9, .55), 70),
            "brief": ((-4.6, -9.4, 1.5), 90), "chrona": ((4.6, -8.8, 1.1), 80), "acme": ((-2.6, -9.6, 1.5), 84), "shoe": ((3.7, -8.4, 1.15), 104)}
    cams["fire"] = cams["crew"]
    if k:
        off, lens = cams[kind]; target = mid + Vector((0, 0, .1 if kind == "crew" else 0))
        if kind in ("crew", "fire"): target = mid + Vector((1.2, 0, .55))                   # the wall runs away to the right
        if kind == "komunal": target = mid + Vector((-.5, 0, .1))
        if kind == "linkaja": target = mid + Vector((-.6, 0, .25))
        if kind == "brief": target = mid + Vector((.1, 0, .12))
        if kind == "chrona": target = mid + Vector((0, 0, .1))
        if kind == "shoe": target = mid + Vector((-.12, 0, .10))
        if kind == "suit": target = mid + Vector((-1.1, 0, .2))                   # the panel sits right of centre, the label goes left
        cam = dict(cam=target + Vector(off), to=target, lens=lens, focus=mid, f=40)
    elif kind in PLACES:
        to, off, lens = PLACES[kind]; target = Vector(to); cam = dict(cam=target + Vector(off), to=target, lens=lens, focus=target, f=56)
    else:
        target = Vector((1.2, -.2, 3.0)); cam = dict(cam=target + Vector((-2.4, -22, -.8)), to=target, lens=62, focus=Vector((3, 0, 2)), f=56)
    bg = S.world.node_tree.nodes["Background"]
    if lit:
        bg.inputs[0].default_value = (.80, .85, .97, 1); bg.inputs[1].default_value = .38
        if door:                                                                  # the sun comes over the wall and through the doorway
            sun(Vector((-.30, -.58, -.76)).normalized(), 4.2, (1, .90, .76), .8); bg.inputs[1].default_value = .55
            area((0, -16, 7), (0, 0, 2), 12, 8, 160, (.92, .95, 1))
            return dict(cam, expo=1.0, bloom=.0)
        if kind == "linkaja":                                                     # sun from the right
            d = Vector((-.66, .48, -.58)).normalized(); sun(d, 4.4, (1, .90, .76), .8)
            window(d, [(-40, -40), (40, -40), (40, 3.05), (-40, 3.75)])       # a lintel cuts the sun: a band of light along the ledge
            area((-5, -9, 3), (0, 0, 1), 8, 6, 110, (.92, .95, 1))
        elif kind == "brief":                                                     # early sun from the left, through a window with one bar
            d = Vector((.74, .44, -.40)).normalized(); sun(d, 5.6, (1, .85, .66), .6)
            window(d, [(-1.5, -40), (3.3, -40), (3.3, 3.25), (-1.5, 3.25)]); t = 9.0 / d.y
            unseen(box(1.62 - d.x * t, 1.78 - d.x * t, -9.02, -8.98, -9 - d.z * t, 9 - d.z * t, GRAPHITE, 0, name="bar"))
            area((-6, -9, 3), (0, 0, 1), 8, 6, 120, (.90, .94, 1))
        elif kind == "chrona":                                                    # late sun, low from the left, so the phone throws a long shadow along the wall
            d = Vector((.80, .44, -.33)).normalized(); sun(d, 5.4, (1, .80, .58), .7)
            window(d, [(-1.2, -40), (2.6, -40), (2.6, 3.5), (-1.2, 3.5)])
            area((-6, -9, 4), (0, 0, 1.4), 8, 6, 80, (.88, .93, 1))
        else:
            d = Vector((.70, .46, -.55)).normalized(); sun(d, 4.4, (1, .90, .76), .8)
            window(d, [(-1.9, -40), (40, -40), (40, 16), (-.7, 16)])
            area((-6, -9, 3), (0, 0, 1), 8, 6, 110, (.92, .95, 1))
        return dict(cam, expo=1.0, bloom=.0)
    bg.inputs[1].default_value = 0
    warm = (1, .74, .48)
    strip = {"dash": 120, "desk": 140, "cockpit": 110, "shoe": 150, "acme": 90}.get(kind, 420 if not door else 520)
    area((0, -.9, 9.4), (0, -.05, 0), 44, .35, strip, (.9, .94, 1), 34)      # a hidden strip in the ceiling grazes the wall
    area((7, -14, 6), (0, 0, 1), 10, 7, 40, (.82, .90, 1))
    if kind == "kitchen":
        area((0, .12, 3.24), (0, .75, 1.0), 3.0, .16, 300, warm, 150)             # the niche has its own light, hidden behind its head
    if kind in ("crew", "medic", "suit", "fire"):
        R, way = {"crew": (w / 2 + 1.5, -1), "medic": (-w / 2 - 5.0, 1), "suit": (w / 2 + 5.2, -1), "fire": (w / 2 + 1.5, -1)}[kind]   # where the warm light stands, and which way it rakes
        rake = area((R, -.5, 2.6), (R + 9 * way, -.05, 1.8), .3, 5.6, 180 if kind == "fire" else 700, warm, 120); rake.visible_glossy = False
    if kind == "dash":                                                            # one warm lamp we never see, hung over the table
        d = bpy.data.lights.new("lamp", "SPOT"); d.energy, d.color = 2600, warm
        d.spot_size, d.spot_blend, d.shadow_soft_size = math.radians(46), .7, .25
        o = bpy.data.objects.new("lamp", d); S.collection.objects.link(o); o.location = (-.2, -1.7, 7.4)
        o.rotation_euler = (Vector((0, -.35, 1.6)) - o.location).to_track_quat("-Z", "Y").to_euler()
    if kind == "shoe":                                                            # one warm lamp over the shelf, and a cool breath on the label
        d = bpy.data.lights.new("lamp", "SPOT"); d.energy, d.color = 1300, warm
        d.spot_size, d.spot_blend, d.shadow_soft_size = math.radians(50), .8, .3
        o = bpy.data.objects.new("lamp", d); S.collection.objects.link(o); o.location = (-2.6, -3.0, 6.6)
        o.rotation_euler = (Vector((.1, -.3, 1.2)) - o.location).to_track_quat("-Z", "Y").to_euler()
        area((-4.5, -9, 3.0), (0, -.2, 1.3), 3, 2, 190, (.90, .94, 1))
    if kind == "acme":                                                            # a warm lamp over the steps, and its wash low on the wall behind the phone
        d = bpy.data.lights.new("lamp", "SPOT"); d.energy, d.color = 1500, (1, .66, .36)
        d.spot_size, d.spot_blend, d.shadow_soft_size = math.radians(50), .85, .3
        o = bpy.data.objects.new("lamp", d); S.collection.objects.link(o); o.location = (2.6, -3.6, 7.0)
        o.rotation_euler = (Vector((-.3, -.9, .6)) - o.location).to_track_quat("-Z", "Y").to_euler()
        area((x, rest + .5, .62), (x, 0, 1.5), 1.1, .3, 90, (1, .66, .36), 150)       # hidden behind the phone, so its dark edge stands clear of the wall
        area((-9, -8, 4), (-2, -1, 0), 5, 4, 130, (1, .84, .68))                     # the near end of the steps is not left black
    if kind == "desk":                                                            # moonlight through a high opening: one cool slanting band
        d = Vector((.45, .60, -.66)).normalized(); sun(d, 2.6, (.60, .74, 1), 1.0)
        window(d, [(.2, -9), (4.4, -9), (6.6, 4.4), (2.4, 4.4)])
    if kind == "cockpit":                                                         # a warm light stands hidden behind the pier and lights the wall
        area((.1, -2.85, 1.3), (.1, 0, 2.0), 1.0, 2.2, 190, warm, 160)
        area((-5, -11, 4), (.1, -4.4, 1.0), 4, 4, 75, (.80, .88, 1))              # and a breath of cool light on the pier's face
    if door:
        GLOW = light("glow", warm, 1.1); box(1.2, 7.6, 9.0, 9.1, 0, 9.0, GLOW, 0, name="beyond")   # a lit wall in the next room
        area((4.4, 2.6, 5.2), (4.4, -7, 0), 2.0, 3.0, 1100, warm, 100)                              # and its light, falling through the doorway
    if root and kind in ("dash", "desk", "cockpit"):                              # the same three rims, carried to where the panel stands
        y = rest if kind != "dash" else 0
        only([area((x - 1.0, y - 1.0, 7.5 + up), (x, y - .2, 1.0 + up), 6, .6, 200, (1, .93, .86), 90),
              area((x + 6.5, y - 2.6, 1.6 + up), (x, y - .2, 1.0 + up), .4, 4.2, 80, (.86, .92, 1), 90),
              area((x - 6.5, y - 4, 2.0 + up), (x, y - .2, 1.0 + up), .4, 4.2, 50, (1, .95, .9), 90)], root)
    elif root and kind != "shoe":
        rims = [area((x - 1.0, -1.0 + rest, 7.5 + up), (x, -.2 + rest, 1.0 + up), 6, .6, 240, (1, .93, .86), 90),
                area((x + 6.5, -2.6, 1.6 + up), (x, -.2, 1.0 + up), .4, 4.2, 100, (.86, .92, 1), 90),
                area((x - 6.5, -4, 2.0 + up), (x, -.2, 1.0 + up), .4, 4.2, 60, (1, .95, .9), 90)]
        only(rims, root)
    return dict(cam, expo=1.0, bloom=.4)


# ================================================================ world three: Greenhouse
def garden(path, seed=11):
    """what the frosted panes show: a garden out of focus, drawn in layers, near leaves sharper than far ones"""
    Wd, Ht = 4000, 2500; rnd = random.Random(seed)
    sky = np.zeros((Ht, Wd, 3), np.float32); t = np.linspace(0, 1, Ht)[:, None]
    for c, (a, b) in enumerate(((.95, .86), (.97, .93), (.95, .80))): sky[..., c] = a + (b - a) * t ** 1.2
    im = Image.fromarray((sky * 255).astype(np.uint8)).convert("RGBA")
    def leaf(s, col, alpha):
        """a pointed leaf, s long"""
        L = Image.new("RGBA", (int(s * 2.2), int(s * 2.2)), (0, 0, 0, 0)); d = ImageDraw.Draw(L); c = s * 1.1; k = .30 + .14 * rnd.random()
        pts = [(c + s * math.cos(a) * 1.0, c + s * k * math.sin(a) * (1 - .35 * math.cos(a))) for a in [i * math.pi / 14 for i in range(28)]]
        d.polygon(pts, fill=col + (alpha,)); return L.rotate(rnd.random() * 360, resample=Image.BICUBIC)
    def layer(count, ys, sizes, cols, blur, bias=.8):
        L = Image.new("RGBA", (Wd, Ht), (0, 0, 0, 0))
        for _ in range(count):
            x, y = rnd.random() * Wd, Ht * (ys[0] + (ys[1] - ys[0]) * rnd.random() ** bias); s = sizes[0] + (sizes[1] - sizes[0]) * rnd.random()
            L.alpha_composite(leaf(s, cols[rnd.randrange(len(cols))], int(150 + 100 * rnd.random())), (int(x - s * 1.1), int(y - s * 1.1)))
        return L.filter(ImageFilter.GaussianBlur(blur))
    deep = [(34, 66, 54), (44, 80, 60), (30, 58, 52)]
    far = [(70, 108, 80), (88, 124, 88), (60, 96, 78)]
    mid = [(120, 150, 96), (148, 170, 108), (98, 136, 90)]
    pale = [(206, 216, 170), (226, 228, 196), (240, 236, 214)]
    near = [(26, 52, 40), (34, 62, 44), (22, 46, 38)]
    im.alpha_composite(layer(260, (.50, 1.08), (260, 520), deep, 130, 1.0))
    im.alpha_composite(layer(300, (.30, 1.02), (200, 420), far, 100))
    im.alpha_composite(layer(260, (.42, 1.0), (110, 240), mid, 56))
    im.alpha_composite(layer(40, (.30, .7), (70, 130), pale, 60))
    for x0, y0, ang0, n in ((.20, .47, .75, 10), (.10, .84, -.25, 8), (.83, .44, 2.45, 10), (.93, .88, 3.5, 8)):   # branches that touch the glass
        L = Image.new("RGBA", (Wd, Ht), (0, 0, 0, 0)); x, y, ang = x0 * Wd, y0 * Ht, ang0
        for i in range(n):
            x += math.cos(ang) * 88; y += math.sin(ang) * 88; ang += (rnd.random() - .5) * .5
            for side in (-1, 1):
                s = 84 + 50 * rnd.random(); lf = Image.new("RGBA", (int(s * 2.2), int(s * 2.2)), (0, 0, 0, 0)); c = s * 1.1
                pts = [(c + s * math.cos(a), c + s * .34 * math.sin(a) * (1 - .35 * math.cos(a))) for a in [k * math.pi / 14 for k in range(28)]]
                ImageDraw.Draw(lf).polygon(pts, fill=near[rnd.randrange(3)] + (200,)); lf = lf.rotate(-math.degrees(ang + side * 1.0), resample=Image.BICUBIC)
                L.alpha_composite(lf, (int(x + math.cos(ang + side * 1.0) * s * .8 - c), int(y + math.sin(ang + side * 1.0) * s * .8 - c)))
        im.alpha_composite(L.filter(ImageFilter.GaussianBlur(6 + 5 * rnd.random())))
    im.convert("RGB").save(path)

def green(kind):
    global GLASSBLACK
    BRONZE = solid("bronze", (.16, .13, .10), metal=1, rough=.4, grain=.03, scale=200)
    GLASSBLACK = solid("glassblack", (.004, .004, .005), rough=.08, spec=.3)
    m, n, l = nodes("stone"); p = n["Principled BSDF"]                 # pale limestone: soft clouds of tone, fine pits
    c, big, fine, ramp, b = n.new("ShaderNodeTexCoord"), n.new("ShaderNodeTexNoise"), n.new("ShaderNodeTexNoise"), n.new("ShaderNodeValToRGB"), n.new("ShaderNodeBump")
    big.inputs["Scale"].default_value = 1.6; big.inputs["Detail"].default_value = 6; fine.inputs["Scale"].default_value = 130; fine.inputs["Detail"].default_value = 6
    ramp.color_ramp.elements[0].position = .3; ramp.color_ramp.elements[0].color = (.63, .59, .52, 1)
    ramp.color_ramp.elements[1].position = .75; ramp.color_ramp.elements[1].color = (.78, .75, .68, 1)
    b.inputs["Strength"].default_value = .05; b.inputs["Distance"].default_value = .01
    l.new(c.outputs["Object"], big.inputs[0]); l.new(c.outputs["Object"], fine.inputs[0]); l.new(big.outputs[0], ramp.inputs[0]); l.new(ramp.outputs[0], p.inputs["Base Color"])
    l.new(fine.outputs[0], b.inputs["Height"]); l.new(b.outputs[0], p.inputs["Normal"]); p.inputs["Roughness"].default_value = .46
    STONE = m
    m, n, l = nodes("water"); p = n["Principled BSDF"]                 # still, shallow water over dark stone
    c, nz, b = n.new("ShaderNodeTexCoord"), n.new("ShaderNodeTexNoise"), n.new("ShaderNodeBump")
    nz.inputs["Scale"].default_value = .8; nz.inputs["Detail"].default_value = 2; b.inputs["Strength"].default_value = .09; b.inputs["Distance"].default_value = .1
    l.new(c.outputs["Object"], nz.inputs[0]); l.new(nz.outputs[0], b.inputs["Height"]); l.new(b.outputs[0], p.inputs["Normal"])
    p.inputs["Base Color"].default_value = (.018, .03, .026, 1); p.inputs["Roughness"].default_value = .06; p.inputs["Specular IOR Level"].default_value = .7
    WATER = m
    g = OUT / "garden.png"; garden(g)
    m, n, l = nodes("pane"); p = n["Principled BSDF"]                  # frosted glass with the garden's light in it
    img = n.new("ShaderNodeTexImage"); img.image = bpy.data.images.load(str(g)); img.extension = "EXTEND"
    l.new(img.outputs[0], p.inputs["Emission Color"]); p.inputs["Emission Strength"].default_value = 1.25
    p.inputs["Base Color"].default_value = (.02, .02, .02, 1); p.inputs["Roughness"].default_value = .3; p.inputs["Specular IOR Level"].default_value = .3
    PANE = m
    m, n, l = nodes("leaf"); n.remove(n["Principled BSDF"])            # leaves overhead, only as shadow
    c, nz, ramp, t, dk, mx = n.new("ShaderNodeTexCoord"), n.new("ShaderNodeTexNoise"), n.new("ShaderNodeValToRGB"), n.new("ShaderNodeBsdfTransparent"), n.new("ShaderNodeBsdfDiffuse"), n.new("ShaderNodeMixShader")
    nz.inputs["Scale"].default_value = 1.15; nz.inputs["Detail"].default_value = 2.5; nz.inputs["Roughness"].default_value = .55
    ramp.color_ramp.elements[0].position = .47; ramp.color_ramp.elements[1].position = .53; dk.inputs[0].default_value = (0, 0, 0, 1)
    l.new(c.outputs["Object"], nz.inputs[0]); l.new(nz.outputs[0], ramp.inputs[0]); l.new(ramp.outputs[0], mx.inputs[0]); l.new(dk.outputs[0], mx.inputs[1]); l.new(t.outputs[0], mx.inputs[2])
    l.new(mx.outputs[0], n["Material Output"].inputs[0]); LEAF = m
    _, w, h, _ = SCREEN[kind]
    box(-80, 80, -80, .2, -.6, -.2, WATER, 0, name="water")
    box(-40, 40, -1.05, .3, -.7, 0, STONE, .025, 3, "ledge")          # a ledge of pale stone at the foot of the glass
    bm = bmesh.new(); uv = bm.loops.layers.uv.new()                    # the wall of frosted panes
    f = bm.faces.new([bm.verts.new(q) for q in ((-14, 0, 0), (14, 0, 0), (14, 0, 9), (-14, 0, 9))])
    for lp in f.loops: lp[uv].uv = ((lp.vert.co.x + 3.6) / 7.2, lp.vert.co.z / 4.5)
    bm.normal_update()
    if f.normal.y > 0: f.normal_flip()
    mesh("panes", bm, PANE, smooth=False)
    first = -(w / 2 + .85)
    for k in range(-5, 6): box(first + k * 2.7 - .018, first + k * 2.7 + .018, -.09, 0, 0, 9.2, BRONZE, .004)
    box(-24, 24, -.07, 0, 0, .035, BRONZE, .004)
    root, mid, H = panel(kind, BRONZE, 7, -.09 if kind == "wide" else 0)
    for x, y, s, z in ((w / 2 + .95, -.5, .2, 0), (w / 2 + 1.42, -.72, .1, 0), (-w / 2 - 1.5, -2.1, .3, -.2)):   # a few river stones
        bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=64, v_segments=32, radius=1)
        for v in bm.verts:
            q = v.co.copy(); k = 1 + .08 * noise.noise(q * 1.3 + Vector((x, y, 0))); v.co = Vector((q.x * s * 1.4 * k, q.y * s * k, q.z * s * .6 * k))
        o = mesh("pebble", bm, STONE); o.location = (x, y, z + s * .5); o.rotation_euler = (0, 0, x * 2.1)
    S.world.node_tree.nodes["Background"].inputs[0].default_value = (.80, .90, .86, 1); S.world.node_tree.nodes["Background"].inputs[1].default_value = .32
    d = Vector((.48, .52, -.71)).normalized()
    sun(d, 4.2, (1, .93, .80), 1.2)
    canopy = box(-30, 30, -30, 30, -.01, 0, LEAF, 0, name="canopy"); unseen(canopy); canopy.location = Vector((0, -.5, .6)) - d * 3.2
    area((-5, -9, 4), (0, 0, 1.0), 9, 6, 150, (1, .97, .92))           # soft light from the room side
    return dict(camera(kind, mid), expo=1.0, bloom=.2)

WORLDS = {"day": day, "dark": dark, "raw": raw, "pale": lambda kind: raw(kind, True), "gallery": lambda kind: raw(kind, False, True), "galleryday": lambda kind: raw(kind, True, True), "hall": hall, "hallday": lambda kind: hall(kind, True), "room": room, "green": green}

# ---------------------------------------------------------------- one shot
def blur(ch, px):
    q = np.asarray(Image.fromarray(ch).resize((max(ch.shape[1] // 4, 1), max(ch.shape[0] // 4, 1)), Image.BOX)); g = max(px * SCALE / 4, .5)
    t = np.arange(-int(3 * g) - 1, int(3 * g) + 2); k = np.exp(-t ** 2 / (2 * g * g)); k = (k / k.sum()).astype(np.float32); n = len(k) // 2
    for ax in (0, 1): q = np.apply_along_axis(lambda v: np.convolve(np.pad(v, n, "edge"), k, "valid"), ax, q)
    return np.asarray(Image.fromarray(q.astype(np.float32)).resize((ch.shape[1], ch.shape[0]), Image.BICUBIC))

def render(name):
    global SCREENS
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    SCREENS = []
    S.world = S.world or bpy.data.worlds.new("w"); S.world.use_nodes = True
    world, kind = name.split("-")
    band = world == "band"
    kind, view = VIEWS.get(kind, (kind, {}))
    c = WORLDS["room" if band else world](kind)
    if "to" in view: c = dict(c, to=Vector(view["to"]), cam=Vector(view["to"]) + Vector(view["off"]), lens=view["lens"])
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); S.collection.objects.link(cam); S.camera = cam
    cam.location = c["cam"]; cam.rotation_euler = (Vector(c["to"]) - Vector(c["cam"])).to_track_quat("-Z", "Y").to_euler()
    cam.data.lens = c["lens"]; cam.data.sensor_fit = "HORIZONTAL"; cam.data.sensor_width = 36; cam.data.clip_end = 400
    size = BAND if band else SIZE
    if band: cam.data.lens, cam.data.shift_x, cam.data.shift_y = BANDS[kind]
    if "shift" in view: cam.data.shift_x, cam.data.shift_y = view["shift"]
    cam.data.dof.use_dof = True; cam.data.dof.aperture_fstop = c["f"] / 10
    bpy.context.view_layer.update()
    cam.data.dof.focus_distance = (cam.matrix_world.inverted() @ Vector(c["focus"])).z * -1
    r = S.render; r.engine = "CYCLES"; r.resolution_x, r.resolution_y = int(size[0] * SCALE), int(size[1] * SCALE); r.resolution_percentage = 100
    bpy.context.view_layer.update()
    pns = [o for o in S.objects if o.name.startswith("panel") and o.type == "MESH"]
    pts = [world_to_camera_view(S, cam, pn.matrix_world @ Vector(q)) for pn in pns for q in pn.bound_box] or [Vector((0, 0, 0))]
    print("panel", name, "x %.3f to %.3f, y %.3f to %.3f" % (min(q.x for q in pts), max(q.x for q in pts), min(q.y for q in pts), max(q.y for q in pts)), flush=True)
    for pn in pns if len(pns) > 1 else []:
        q = [world_to_camera_view(S, cam, pn.matrix_world @ Vector(c)) for c in pn.bound_box]
        print("  each x %.3f to %.3f, top %.3f, foot %.3f" % (min(v.x for v in q), max(v.x for v in q), 1 - max(v.y for v in q), 1 - min(v.y for v in q)), flush=True)
    r.image_settings.file_format = "OPEN_EXR"; r.image_settings.color_depth = "16"; r.image_settings.color_mode = "RGB"
    S.view_settings.view_transform = "Standard"; S.view_settings.look = "None"
    S.cycles.device = "CPU"; S.cycles.samples = SAMPLES; S.cycles.use_adaptive_sampling = True; S.cycles.adaptive_threshold = .015
    S.cycles.use_denoising = True; S.cycles.denoiser = "OPENIMAGEDENOISE"; S.cycles.max_bounces = 10; S.cycles.transmission_bounces = 10
    S.cycles.transparent_max_bounces = 12; S.cycles.sample_clamp_indirect = 6; S.cycles.caustics_reflective = False; S.cycles.caustics_refractive = False
    a, b = OUT / f"{name}-scene.exr", OUT / f"{name}-light.exr"
    r.filepath = str(a); bpy.ops.render.render(write_still=True)
    # second pass: the screen's own light and nothing else
    for scr, nt, em, out in SCREENS: nt.links.new(em.outputs[0], out.inputs[0])
    keep = {s[0].name for s in SCREENS}
    black = light("black", (0, 0, 0), 0)
    for ob in S.objects:
        if ob.type in {"MESH", "CURVE"} and ob.name not in keep:
            if not ob.material_slots: ob.data.materials.append(black)
            for sl in ob.material_slots: sl.link = "OBJECT"; sl.material = black
        if ob.type == "LIGHT": ob.hide_render = True
    S.world.node_tree.nodes["Background"].inputs[1].default_value = 0
    S.cycles.use_denoising = False; S.cycles.max_bounces = 0; S.cycles.use_adaptive_sampling = False; S.cycles.samples = 48 if SCALE < .6 else 128
    r.filepath = str(b); bpy.ops.render.render(write_still=True)
    def linear(path):
        im = bpy.data.images.load(str(path)); px = np.empty(len(im.pixels), np.float32); im.pixels.foreach_get(px)
        return px.reshape(im.size[1], im.size[0], -1)[::-1, :, :3]
    A, B = linear(a) * c["expo"], linear(b)
    A = A * (1 + A / 16) / (1 + A)                                     # a soft shoulder for the scene; the screen stays as drawn
    A = A * 1.22
    if c["bloom"]:
        hot = np.clip(A + B - .75, 0, 3).astype(np.float32)
        A = A + c["bloom"] * sum(k * np.stack([blur(hot[..., q].copy(), px) for q in range(3)], -1) for k, px in ((.10, 30), (.08, 120)))
    v = np.clip(A + B, 0, 1); v = np.where(v <= .0031308, v * 12.92, 1.055 * v ** (1 / 2.4) - .055)
    v = v + (np.random.default_rng(3).random(v.shape) - .5) / 255
    Image.fromarray((np.clip(v, 0, 1) * 255 + .5).astype(np.uint8)).save(OUT / f"{name}.png")
    a.unlink(); b.unlink(); print("done", name, "mean", float(v.mean()), flush=True)

for n in sys.argv[4:] or ["day-phone", "day-wide", "dark-phone", "dark-wide", "green-phone", "green-wide"]: render(n)

"""Drawing kit: characters, props and text for the Healthbridge story videos."""
import math, functools, os, numpy as np, cairocffi as C
from PIL import Image, ImageDraw, ImageFont
W, H, FPS = 1080, 1920, 30
def hx(s, a=1.0): s = s.lstrip('#'); return tuple(int(s[i:i+2], 16)/255 for i in (0, 2, 4)) + (a,)
NAVY, CYAN, MARI, RED, GREEN, WHITE, INK, MUT = map(hx, ('14233a', '16c8e0', 'ffb15c', 'e23d38', '16a062', 'ffffff', '22304a', '5f7484'))
SKIN, SKIN2 = hx('e0a57c'), hx('c98c64')
clamp = lambda x, a=0., b=1.: a if x < a else b if x > b else x
def eo(x): x = clamp(x); return 1-(1-x)**3
def eio(x): x = clamp(x); return x*x*(3-2*x)
def back(x, k=1.9): x = clamp(x); return 1+(k+1)*(x-1)**3+k*(x-1)**2
def lerp(a, b, t): return a+(b-a)*t
def mix(a, b, t): return tuple(lerp(p, q, t) for p, q in zip(a, b))
def shade(c, k): return tuple(clamp(v*k) for v in c[:3])+(c[3],)

# a size of exactly 0 stops cairo with an error, so pop-in animations start at a very small size instead
_scale = C.Context.scale; _nz = lambda v: v if abs(v) > 1e-3 else 1e-3
def _safe_scale(self, sx, sy=None): _scale(self, _nz(sx), _nz(sx if sy is None else sy))
C.Context.scale = _safe_scale
# ---- basics
def col(c, k): c.set_source_rgba(*k)
def rr(c, x, y, w, h, r):
    r = min(r, w/2, h/2); c.new_sub_path(); c.arc(x+w-r, y+r, r, -math.pi/2, 0); c.arc(x+w-r, y+h-r, r, 0, math.pi/2); c.arc(x+r, y+h-r, r, math.pi/2, math.pi); c.arc(x+r, y+r, r, math.pi, 1.5*math.pi); c.close_path()
def box(c, x, y, w, h, r, k): rr(c, x, y, w, h, r); col(c, k); c.fill()
def ell(c, x, y, rx, ry, k=None, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(max(rx, .01), max(ry, .01)); c.new_sub_path(); c.arc(0, 0, 1, 0, 2*math.pi); c.restore()
    if k: col(c, k); c.fill()
def line(c, pts, w, k, cap=C.LINE_CAP_ROUND):
    c.set_line_width(w); c.set_line_cap(cap); c.set_line_join(C.LINE_JOIN_ROUND); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; col(c, k); c.stroke()
def poly(c, pts, k): c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); col(c, k); c.fill()
def grad(c, x0, y0, x1, y1, stops):
    g = C.LinearGradient(x0, y0, x1, y1); [g.add_color_stop_rgba(o, *k) for o, k in stops]; c.set_source(g)
def glow(c, x, y, r, k, a=.5):
    g = C.RadialGradient(x, y, 0, x, y, r); g.add_color_stop_rgba(0, *k[:3], a); g.add_color_stop_rgba(1, *k[:3], 0); c.set_source(g); c.rectangle(x-r, y-r, 2*r, 2*r); c.fill()
def shadow_box(c, x, y, w, h, r, d=14, a=.05):
    for i in range(5): box(c, x-i*3, y+d-i*2, w+i*6, h+i*5, r+i*3, (0.05, .08, .16, a))

# ---- text (PIL shaping, cached as cairo surfaces)
LANG = 'en'   # set by engine.py before anything is drawn
HERE = os.path.dirname(os.path.abspath(__file__))
def fpath(b=True):
    if LANG == 'ar': return HERE+'/fonts/cairo-%s.ttf' % ('bold' if b else 'med')
    if LANG == 'bn': return HERE+'/fonts/notobengali-%s.ttf' % ('bold' if b else 'med')
    if LANG == 'ru': return '/usr/share/fonts/opentype/inter/Inter-%s.otf' % ('ExtraBold' if b else 'SemiBold')
    return '/usr/share/fonts/truetype/google-fonts/Poppins-%s.ttf' % ('Bold' if b else 'Medium')
@functools.lru_cache(None)
def font(size, b=True, latin=False): return ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-%s.ttf' % ('Bold' if b else 'Medium') if latin else fpath(b), size)
@functools.lru_cache(4000)
def tsurf(s, size, k, b=True, latin=False, stroke=0, sk=None):
    f = font(size, b, latin); d = 'rtl' if (LANG == 'ar' and not latin) else 'ltr'; probe = ImageDraw.Draw(Image.new('L', (4, 4)))
    x0, y0, x1, y1 = probe.textbbox((0, 0), s, font=f, direction=d, stroke_width=stroke, anchor='ls'); asc = int(size*1.15); desc = int(size*.55); w = int(x1-x0)+12
    im = Image.new('RGBA', (w, asc+desc+2*stroke)); dr = ImageDraw.Draw(im); q = lambda c: tuple(int(v*255) for v in c)
    dr.text((6-x0, asc+stroke), s, font=f, fill=q(k), direction=d, stroke_width=stroke, stroke_fill=q(sk) if sk else None, anchor='ls')
    a = np.array(im).astype(np.float32); al = a[..., 3:4]/255; a[..., :3] *= al; o = a[..., [2, 1, 0, 3]].astype(np.uint8).copy()
    su = C.ImageSurface.create_for_data(bytearray(o.tobytes()), C.FORMAT_ARGB32, w, o.shape[0], w*4); return su, w, o.shape[0], asc+stroke
def twidth(s, size, b=True, latin=False): return tsurf(s, size, INK, b, latin)[1]-12
def text(c, s, x, y, size, k=INK, b=True, anchor='m', latin=False, stroke=0, sk=None, maxw=None, alpha=1., sc=1.):
    """y is the optical middle of the text."""
    size = int(size)
    if maxw:
        while twidth(s, size, b, latin) > maxw and size > 12: size -= 2
    su, w, h, base = tsurf(s, size, k, b, latin, stroke, sk); mid = base-size*(.35 if latin else {'ar': .27, 'bn': .30, 'ru': .36}.get(LANG, .35))
    c.save(); c.translate(x, y); c.scale(sc, sc); ox = {'m': -w/2, 'l': -6, 'r': -w+6}[anchor]; c.set_source_surface(su, ox, -mid); c.get_source().set_filter(C.FILTER_GOOD); c.paint_with_alpha(alpha); c.restore()

# ---- characters
WHO = {
 'son':    dict(top='e8a33a', leg='34466b', skin=hx('dba07a'), hair=hx('2a211f')),
 'father': dict(top='7c93b5', leg='4a4f5e', skin=hx('d39a75'), hair=hx('d9dbe0')),
 'mother': dict(top='b2577a', leg='6d3b55', skin=hx('e3ad88'), hair=hx('2f8f92')),
 'guide':  dict(top='17818f', leg='22304a', skin=hx('dca27c'), hair=hx('33231f')),
 'officer': dict(top='4a6fa5', leg='22304a', skin=hx('c98f68'), hair=hx('2a211f')),
}
def ik(sx, sy, hx_, hy_, l1, l2, side):
    dx, dy = hx_-sx, hy_-sy; d = clamp(math.hypot(dx, dy), 20, l1+l2-1); a = math.atan2(dy, dx); q = math.acos(clamp((l1*l1+d*d-l2*l2)/(2*l1*d), -1, 1))
    e = max(((sx+l1*math.cos(a+b*q), sy+l1*math.sin(a+b*q)) for b in (-1, 1)), key=lambda p: side*p[0]+.35*p[1])   # elbow points outward
    return e, (sx+d*math.cos(a), sy+d*math.sin(a))
def arm(c, sx, sy, hand, bend, p, shirt, w=54, long=True):
    e, h = ik(sx, sy, hand[0], hand[1], 150, 145, bend)
    line(c, [(sx, sy), e], w, shirt); m = (lerp(e[0], h[0], .72), lerp(e[1], h[1], .72))
    line(c, [m, h], w*.62, p['skin']); line(c, [e, m], w*.9, shade(shirt, .93)); ell(c, h[0], h[1], 31, 30, p['skin'])
    a = math.atan2(h[1]-e[1], h[0]-e[0]); return h, a
def person(c, who, x, y, s, t, mood=0., talk=0., hands=None, sit=False, look=(0, 0), shock=0., seed=0, tilt=0., thumbs=False, palm=False, legs=True, wide=0., point=False):
    """x,y = hips. mood -1..1, talk 0..1 mouth opening, hands = ((lx,ly),(rx,ry)) relative to the hips."""
    p = WHO[who]; top = hx(p['top']); leg = hx(p['leg']); c.save(); c.translate(x, y); c.scale(s, s)
    br = math.sin(t*2.1+seed)*4; bob = math.sin(t*2.6+seed*1.7)*3+talk*4
    if legs:
        if not sit:
            ell(c, 0, 388, 150, 20, (0, 0, 0, .14))
            for q in (-1, 1):
                line(c, [(q*40, -10), (q*46, 340)], 70, shade(leg, .9 if q < 0 else 1)); rr(c, q*46-38+q*10, 338, 84, 46, 22); col(c, hx('2b2b34')); c.fill()
        else:
            for q in (-1, 1):
                line(c, [(q*42, -6), (q*74, 70)], 78, shade(leg, 1.06)); line(c, [(q*74, 70), (q*72, 300)], 66, shade(leg, .9 if q < 0 else 1)); rr(c, q*72-40+q*8, 296, 86, 46, 22); col(c, hx('2b2b34')); c.fill()
    hl, hr = hands or ((-120, -40), (120, -40)); lx = [(-100, -262+br), (100, -262+br)]
    # torso
    def torso():
        c.new_path(); c.move_to(-88, 24); c.curve_to(-96, -120, -118, -200, -112, -262+br); c.curve_to(-104, -304+br, -60, -312+br, 0, -312+br); c.curve_to(60, -312+br, 104, -304+br, 112, -262+br); c.curve_to(118, -200, 96, -120, 88, 24); c.curve_to(40, 40, -40, 40, -88, 24); c.close_path()
    torso(); grad(c, -110, 0, 110, 0, [(0, shade(top, .9)), (.5, top), (1, shade(top, 1.06))]); c.fill()
    line(c, [(0, -330+br), (0, -300+br)], 62, shade(p['skin'], .86))
    if who == 'guide':
        poly(c, [(-46, -312+br), (46, -312+br), (0, -170+br)], WHITE); poly(c, [(-50, -314+br), (-84, -286+br), (-30, -130), (0, -168+br)], hx('0f6471')); poly(c, [(50, -314+br), (84, -286+br), (30, -130), (0, -168+br)], hx('0f6471'))
        box(c, 34, -196+br, 46, 46, 12, NAVY); box(c, 43, -186+br, 7, 27, 2, CYAN); box(c, 64, -186+br, 7, 27, 2, CYAN); c.arc_negative(57, -168+br, 14, -.3, math.pi+.3); c.set_line_width(4); col(c, MARI); c.stroke()
        for yy in (-90, -40): ell(c, 0, yy, 7, 7, hx('0f6471'))
    elif who == 'son':
        poly(c, [(-44, -314+br), (44, -314+br), (0, -262+br)], shade(p['skin'], .92)); line(c, [(-46, -314+br), (0, -256+br), (46, -314+br)], 16, shade(top, .8)); line(c, [(0, -250+br), (0, 20)], 5, shade(top, .85))
        for yy in (-200, -130, -60): ell(c, 0, yy, 6, 6, shade(top, .7))
    elif who == 'father':
        poly(c, [(-34, -314+br), (34, -314+br), (0, -240+br)], hx('f4f1ea')); line(c, [(-40, -314+br), (0, -230+br), (0, 20)], 8, shade(top, .8)); line(c, [(40, -314+br), (0, -230+br)], 8, shade(top, .8))
    elif who == 'officer':
        poly(c, [(-40, -314+br), (40, -314+br), (0, -250+br)], WHITE); poly(c, [(-15, -262+br), (15, -262+br), (22, -100), (0, -70), (-22, -100)], NAVY)
        for q in (-1, 1): box(c, q*78-26, -292+br, 52, 18, 6, NAVY); box(c, q*78-18, -286+br, 36, 5, 2, MARI)
        box(c, 38, -200+br, 50, 34, 6, MARI)
    # head
    hy = -412+br*1.2+bob; c.save(); c.translate(0, hy+90); c.rotate(tilt+math.sin(t*1.3+seed)*.018); c.translate(0, -90)
    sk = p['skin']; hair = p['hair']
    if who == 'guide':
        c.new_path(); c.move_to(-96, -30); c.curve_to(-118, 60, -112, 130, -84, 146); c.curve_to(-40, 160, 40, 160, 84, 146); c.curve_to(112, 130, 118, 60, 96, -30); c.close_path(); col(c, shade(hair, .85)); c.fill()
    if who == 'mother':
        ell(c, 0, 8, 122, 136, hair); c.move_to(-112, 60); c.curve_to(-140, 150, -90, 190, 0, 188); c.curve_to(90, 190, 140, 150, 112, 60); c.close_path(); col(c, hair); c.fill()
    for q in (-1, 1): ell(c, q*88, 8, 17, 23, shade(sk, .9))
    c.new_path(); c.move_to(-88, -20); c.curve_to(-92, 60, -56, 106, 0, 108); c.curve_to(56, 106, 92, 60, 88, -20); c.curve_to(88, -92, 48, -108, 0, -108); c.curve_to(-48, -108, -88, -92, -88, -20); c.close_path(); path = c.copy_path(); col(c, sk); c.fill()
    if who == 'son':
        c.save(); c.append_path(path); c.clip(); c.move_to(-100, 10); c.curve_to(-80, 34, -66, 40, -44, 36); c.curve_to(-20, 24, 20, 24, 44, 36); c.curve_to(66, 40, 80, 34, 100, 10); c.line_to(100, 120); c.line_to(-100, 120); c.close_path(); col(c, mix(hair, sk, .12)); c.fill(); c.restore()
        c.move_to(-94, -4); c.curve_to(-108, -110, -50, -140, 14, -132); c.curve_to(80, -136, 108, -84, 94, -4); c.curve_to(86, -40, 78, -56, 60, -64); c.curve_to(20, -50, -30, -58, -58, -74); c.curve_to(-80, -56, -86, -30, -94, -4); c.close_path(); col(c, hair); c.fill()
    if who == 'father':
        c.move_to(-94, 6); c.curve_to(-112, -90, -70, -124, 0, -124); c.curve_to(70, -124, 112, -90, 94, 6); c.curve_to(84, -40, 74, -70, 40, -78); c.curve_to(10, -84, -10, -84, -40, -78); c.curve_to(-74, -70, -84, -40, -94, 6); c.close_path(); col(c, hair); c.fill()
    if who == 'guide':
        c.move_to(-96, 20); c.curve_to(-116, -100, -50, -136, 6, -132); c.curve_to(70, -134, 116, -90, 96, 20); c.curve_to(92, -30, 76, -66, 26, -84); c.curve_to(-10, -52, -60, -44, -84, -30); c.curve_to(-92, -10, -92, 6, -96, 20); c.close_path(); col(c, hair); c.fill()
        for q in (-1, 1): ell(c, q*90, 40, 7, 9, MARI)
    if who == 'mother':
        c.move_to(-92, 6); c.curve_to(-104, -100, -50, -126, 0, -126); c.curve_to(50, -126, 104, -100, 92, 6); c.curve_to(80, -60, 48, -78, 0, -80); c.curve_to(-48, -78, -80, -60, -92, 6); c.close_path(); col(c, shade(hair, 1.08)); c.fill()
    if who == 'officer':
        for q in (-1, 1): box(c, q*88-11, -44, 22, 52, 9, hair)
        c.move_to(-98, -52); c.curve_to(-150, -128, -92, -166, 0, -166); c.curve_to(92, -166, 150, -128, 98, -52); c.close_path(); col(c, hx('2b4a7a')); c.fill(); box(c, -100, -76, 200, 30, 8, NAVY); ell(c, 0, -106, 21, 21, MARI); c.move_to(-88, -48); c.curve_to(-60, -78+34, 60, -78+34, 88, -48); c.curve_to(60, -22, -60, -22, -88, -48); c.close_path(); col(c, hx('0d1a2b')); c.fill()
    # face
    bl = (t*.93+seed*.37) % 3.1; cl = 1-.95*max(0, 1-abs(bl-.09)/.09) if shock < .5 else 1
    ew, eh = 19+5*shock, (22+9*shock)*cl
    for q in (-1, 1):
        ell(c, q*35, -8, ew, max(eh, 2.2), WHITE if cl > .25 else shade(sk, .6))
        if cl > .25: ell(c, q*35+look[0]*8, -8+look[1]*8, 11-3*shock, min(eh*.72, 13-3*shock), hx('2b1c18')); ell(c, q*35+look[0]*8+4, -13+look[1]*8, 3.6, 3.6, WHITE)
        by = -46-14*shock-4*max(mood, 0); an = -10*min(mood, 0)-6*shock
        line(c, [(q*56, by+an*.9), (q*34, by-5-an*.2), (q*18, by-an*.9)], 9, shade(hair, .75) if who not in ('mother',) else hx('3a2620'))
    if who == 'father':
        for q in (-1, 1): ell(c, q*35, -6, 29, 27); c.set_line_width(5); col(c, hx('3d4352')); c.stroke()
        line(c, [(-7, -8), (7, -8)], 5, hx('3d4352'))
    c.move_to(-3, 8); c.curve_to(10, 20, 12, 26, -6, 28); c.set_line_width(5); col(c, shade(sk, .76)); c.stroke()
    if who == 'father':
        c.move_to(0, 42); c.curve_to(-20, 28, -48, 40, -54, 58); c.curve_to(-30, 62, -10, 58, 0, 52); c.curve_to(10, 58, 30, 62, 54, 58); c.curve_to(48, 40, 20, 28, 0, 42); c.close_path(); col(c, shade(hair, .92)); c.fill()
    for q in (-1, 1): ell(c, q*58, 34, 15, 9, (.92, .4, .35, .16))
    my = 62 if who != 'father' else 70; o = max(talk, .85*shock); mw = lerp(30, 21, o)+wide*6; cv = 15*mood*(1-.55*o)
    if o > .07:
        hh = 7+26*o; c.new_path(); c.move_to(-mw, my-cv*.4); c.curve_to(-mw*.5, my-6, mw*.5, my-6, mw, my-cv*.4); c.curve_to(mw*.9, my+hh, -mw*.9, my+hh, -mw, my-cv*.4); c.close_path(); pth = c.copy_path(); col(c, hx('6e1f28')); c.fill()
        c.save(); c.append_path(pth); c.clip(); box(c, -mw, my-10, 2*mw, 13, 3, WHITE); ell(c, 0, my+hh*.95, mw*.7, hh*.42, hx('e0686c')); c.restore()
        if who == 'guide': c.append_path(pth); c.set_line_width(5); col(c, hx('b8494f')); c.stroke()
    else:
        c.move_to(-mw, my-cv*.5); c.curve_to(-mw*.4, my+cv, mw*.4, my+cv, mw, my-cv*.5); c.set_line_width(8); c.set_line_cap(C.LINE_CAP_ROUND); col(c, hx('b8494f') if who == 'guide' else shade(sk, .45)); c.stroke()
    if shock > .4:
        for q in (0, 1): u = (t*1.3+q*.5) % 1; ell(c, 92+10*q, -60+u*70, 7, 11, (.45, .78, .95, (1-u)*.9))
    c.restore()
    h1, a1 = arm(c, *lx[0], hl, -1, p, shade(top, .86)); h2, a2 = arm(c, *lx[1], hr, 1, p, top)
    if thumbs:
        for (h, q) in ((h2, 1),): line(c, [(h[0]-6*q, h[1]-8), (h[0]-8*q, h[1]-44)], 19, p['skin']); [line(c, [(h[0]-8, h[1]-10+i*13), (h[0]+18*q, h[1]-10+i*13)], 13, shade(p['skin'], .95)) for i in range(3)]
    if palm:
        h = h2
        for i, a in enumerate((-2.15, -1.8, -1.5, -1.18, -.3)): line(c, [h, (h[0]+math.cos(a)*(54 if i < 4 else 44), h[1]+math.sin(a)*(54 if i < 4 else 44))], 17, p['skin'])
    if point:
        for h, q, tgt in ((h1, -1, hl), (h2, 1, hr)):
            if tgt[1] < -250 and not (palm and q > 0): line(c, [h, (h[0]-q*6, h[1]-62)], 18, p['skin']); line(c, [h, (h[0]-q*30, h[1]-24)], 17, p['skin']); [line(c, [(h[0]-10, h[1]+2+i*12), (h[0]+14, h[1]+2+i*12)], 12, shade(p['skin'], .93)) for i in range(2)]
    c.restore(); g = lambda h: (x+h[0]*s, y+h[1]*s); return g(h1), g(h2)

# ---- props
def paper(c, x, y, w, h, rot=0., title=None, rows=(), total=None, tk=NAVY, head=CYAN, marks=None, sc=1., fold=True):
    """centre x,y. rows = labels; marks = list of None|'ok'|'q' with pop amounts."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(sc, sc); X, Y = -w/2, -h/2; shadow_box(c, X, Y, w, h, 14, 16, .045)
    f = w*.13 if fold else 0; c.move_to(X, Y); c.line_to(X+w-f, Y); c.line_to(X+w, Y+f); c.line_to(X+w, Y+h); c.line_to(X, Y+h); c.close_path(); col(c, hx('fffefb')); c.fill()
    if fold: poly(c, [(X+w-f, Y), (X+w-f, Y+f), (X+w, Y+f)], hx('dfe5ea'))
    box(c, X, Y, w*.045, h, 0, head); y0 = Y+h*.12; rt = LANG == 'ar'; m = w*.12; a, b = (X+w-m*.8, X+m) if rt else (X+m, X+w-m*.8); A, B = ('r', 'l') if rt else ('l', 'r')
    if title: text(c, title, (a if not (rt and fold) else a-f*.55), y0, w*.092, tk, True, A, maxw=w*.66)
    n = max(len(rows), 1); avail = h*(.60 if total is not None else .74); rh = avail/n
    for i, r in enumerate(rows):
        yy = Y+h*.24+rh*(i+.5)
        if r: text(c, r, a, yy, w*.072, INK, False, A, maxw=w*.58)
        else: q = w*(.52 if i % 2 else .42); box(c, a-(q if rt else 0), yy-w*.018, q, w*.036, w*.018, hx('dbe2e8'))
        mk = marks[i] if marks else None
        if mk and mk[1] > 0:
            g = back(mk[1]); mx = b+(w*.03 if rt else -w*.03)
            if mk[0] == 'ok': tick(c, mx, yy, w*.055*g, GREEN)
            else: text(c, '؟' if rt else '?', mx, yy, w*.13, RED, sc=g)
        else: q = w*.15; box(c, b if rt else b-q, yy-w*.018, q, w*.036, w*.018, hx('dbe2e8'))
        line(c, [(X+m*.8, yy+rh*.5), (X+w-m*.8, yy+rh*.5)], 2, hx('e8edf1'))
    if total is not None:
        th = h*.12; box(c, X+w*.09, Y+h*.86-th/2, w*.84, th, 12, NAVY); text(c, total[0], a-(w*.03 if rt else -w*.03), Y+h*.86, w*.08, WHITE, True, A, maxw=w*.36); text(c, total[1], b+(w*.03 if rt else -w*.03), Y+h*.86, w*.085, total[2] if len(total) > 2 else MARI, True, B, latin=True, maxw=w*.4)
    c.restore()
def tick(c, x, y, r, k, w=None): line(c, [(x-r, y+r*.05), (x-r*.25, y+r*.75), (x+r*1.05, y-r*.8)], w or r*.5, k)
def badge(c, x, y, s, k, sc=1., rot=0., size=54, fg=WHITE, pad=34):
    if sc <= 0: return
    w = twidth(s, size)+2*pad; h = size*1.65; c.save(); c.translate(x, y); c.rotate(rot); c.scale(sc, sc); shadow_box(c, -w/2, -h/2, w, h, h*.35, 10, .05); box(c, -w/2, -h/2, w, h, h*.35, k); text(c, s, 0, 0, size, fg); c.restore()
def coin(c, x, y, r, t=0): q = abs(math.cos(t)); ell(c, x, y, r*max(q, .12), r, hx('d98f1f')); ell(c, x, y, r*.84*max(q, .1), r*.84, hx('ffcf5a')); (q > .4) and text(c, '₹', x, y, r*1.05, hx('b97412'), latin=True, sc=1)
def cloud(c, x, y, s, a=.95):
    for dx, dy, r in ((-60, 8, 38), (-18, -14, 52), (34, -4, 44), (74, 12, 30)): ell(c, x+dx*s, y+dy*s, r*s, r*s, (1, 1, 1, a))
    box(c, x-96*s, y+8*s, 198*s, 36*s, 18*s, (1, 1, 1, a))
def plane(c, x, y, s, rot=0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); poly(c, [(-20, 0), (-90, 96), (-52, 96), (52, 4)], hx('9fb3c8')); poly(c, [(-150, -6), (-196, -76), (-160, -76), (-112, -10)], CYAN)
    c.move_to(-170, 0); c.curve_to(-120, -44, 90, -46, 150, -16); c.curve_to(178, 0, 160, 22, 120, 28); c.curve_to(20, 40, -110, 36, -170, 0); c.close_path(); col(c, WHITE); c.fill(); c.move_to(118, -29); c.curve_to(140, -24, 152, -16, 156, -8); c.line_to(122, -8); c.close_path(); col(c, hx('5b7a99')); c.fill()
    [ell(c, -80+i*30, -8, 7, 8, hx('7fa3c4')) for i in range(6)]; poly(c, [(-10, 8), (-70, 80), (-30, 80), (66, 14)], hx('c9d6e3')); c.restore()
def logo(c, x, y, sz):
    c.save(); c.translate(x, y); s = sz/480; c.scale(s, s); box(c, 0, 0, 480, 480, 120, NAVY); box(c, 90, 100, 70, 280, 18, CYAN); box(c, 320, 100, 70, 280, 18, CYAN); c.move_to(118, 222); c.curve_to(190, 140, 290, 140, 362, 222); c.set_line_width(28); c.set_line_cap(C.LINE_CAP_ROUND); col(c, MARI); c.stroke(); ell(c, 240, 250, 40, 40, hx('e8fcff')); c.restore()
def hospital(c, x, y, s, k, grow=1., n=4):
    if grow <= 0: return
    c.save(); c.translate(x, y); c.scale(s, s*grow); w, h = 260, 90*n+60; box(c, -w/2, -h, w, h, 14, k); box(c, w/2-60, -h, 60, h, 10, shade(k, .9)); box(c, -w/2-10, -h-18, w+20, 26, 8, shade(k, .8))
    for r in range(n):
        for q in range(3): box(c, -w/2+30+q*74, -h+36+r*86+(60 if r == 0 and False else 0), 46, 48, 7, hx('d9f3fa') if (r+q) % 3 else hx('ffe6a8'))
    box(c, -38, -72, 76, 72, 8, hx('3a5674')); line(c, [(0, -70), (0, 0)], 4, hx('d9f3fa')); box(c, -40, -h-92, 80, 80, 16, WHITE); box(c, -9, -h-80, 18, 56, 4, RED); box(c, -28, -h-61, 56, 18, 4, RED); c.restore()

def suitcase(c, x, y, s, k=RED, rot=0., t=0, bulge=0.):
    """x,y = bottom centre."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); line(c, [(-38, -262), (-38, -318), (38, -318), (38, -262)], 13, NAVY); [ell(c, q*66, -8, 15, 15, NAVY) for q in (-1, 1)]
    c.move_to(-92, -22); c.curve_to(-100-bulge, -110, -100-bulge, -180, -92, -262); c.curve_to(-40, -272-bulge*.4, 40, -272-bulge*.4, 92, -262); c.curve_to(100+bulge, -180, 100+bulge, -110, 92, -22); c.close_path(); col(c, k); c.fill()
    [line(c, [(i*36, -245), (i*36, -40)], 9, shade(k, .82)) for i in (-1, 0, 1)]; box(c, -78, -160, 34, 44, 6, MARI); c.restore()
def tins(c, x, y, s, n=4, t=0, wob=0.):
    """A family's stack of food tins. x,y = bottom centre."""
    c.save(); c.translate(x, y); c.scale(s, s)
    for i in range(n):
        dx = math.sin(t*4+i*.5)*wob*i; k = (hx('dfe6ec'), hx('ffb15c'), hx('dfe6ec'), hx('7cc7b5'))[i % 4]; yy = -i*58; box(c, dx-78, yy-54, 156, 54, 14, k); box(c, dx-78, yy-54, 156, 13, 6, shade(k, 1.12)); box(c, dx-84, yy-10, 168, 10, 5, shade(k, .78)); box(c, dx-60, yy-34, 22, 14, 5, (1, 1, 1, .6))
    dx = math.sin(t*4+n*.5)*wob*n; box(c, dx-80, -n*58-14, 160, 24, 12, hx('c2ccd6')); line(c, [(dx-26, -n*58-14), (dx-22, -n*58-40), (dx+22, -n*58-40), (dx+26, -n*58-14)], 10, hx('8b9fb2')); c.restore()
def passport(c, x, y, s, k=NAVY, label=None, rot=0.):
    """Closed passport, 300 x 410, centre x,y."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); shadow_box(c, -150, -205, 300, 410, 24, 14); box(c, -150, -205, 300, 410, 24, k); box(c, -150, -205, 26, 410, 12, shade(k, .75)); g = hx('ffcf5a'); c.set_line_width(8); col(c, g)
    for rx in (72, 34): c.save(); c.translate(8, -30); c.scale(rx/72, 1); c.new_sub_path(); c.arc(0, 0, 72, 0, 6.2832); c.restore(); c.stroke()
    line(c, [(-64, -30), (80, -30)], 7, g); line(c, [(-52, -68), (68, -68)], 6, g); line(c, [(-52, 8), (68, 8)], 6, g); label and text(c, label, 8, 118, 46, g, maxw=230); c.restore()
def umbrella(c, x, y, r, k, q=1., label=None, pole=300, fs=None):
    """x,y = middle of the canopy's lower edge, q = how far it is open (0..1)."""
    c.save(); c.translate(x, y); line(c, [(0, -r*.5), (0, pole)], 13, hx('6b4129')); c.new_sub_path(); c.arc_negative(-20, pole, 20, 0, math.pi*-1.0) if False else None; c.new_path(); c.scale(max(q, .06), 1+.25*(1-q)); n = 5; w = 2*r/n
    line(c, [(0, -r*.62), (0, -r*.62-26)], 12, NAVY); c.move_to(-r, 0); c.curve_to(-r*.92, -r*.86, r*.92, -r*.86, r, 0)
    for i in range(n): c.curve_to(r-w*(i+.25), -r*.12, r-w*(i+.75), -r*.12, r-w*(i+1), 0)
    c.close_path(); pth = c.copy_path(); col(c, k); c.fill(); c.save(); c.append_path(pth); c.clip()
    for i in (-1, 1): c.move_to(0, -r*.7); c.curve_to(i*r*.32, -r*.5, i*r*.55, -r*.2, i*w*1.5, 0); c.line_to(i*w*.5, 0); c.curve_to(i*r*.18, -r*.25, i*r*.08, -r*.5, 0, -r*.7); c.close_path(); col(c, shade(k, .86)); c.fill()
    c.restore(); label and q > .5 and text(c, label, 0, -r*.33, fs or r*.34, WHITE, maxw=r*1.25, stroke=5, sk=shade(k, .6)); c.restore()
def bird(c, x, y, s, t, fly=0., d=1, k='7a8fb0'):
    c.save(); c.translate(x, y); c.scale(s*d, s); k = hx(k); poly(c, [(-40, -4), (-86, -22), (-80, 12)], shade(k, .8)); ell(c, 0, 0, 50, 38, k); ell(c, 10, 12, 34, 22, hx('e9eef5')); ell(c, 40, -30, 27, 26, k); poly(c, [(62, -36), (92, -26), (62, -18)], MARI); ell(c, 47, -35, 9, 9, WHITE); ell(c, 49, -35, 5, 5, NAVY)
    if fly > .1: a = math.sin(t*22)*.9*fly; c.save(); c.translate(-6, -12); c.rotate(a-.6); ell(c, -10, -34, 20, 44, shade(k, .7)); c.restore()
    else: ell(c, -10, -2, 30, 18, shade(k, .75), .3); [line(c, [(q, 34), (q, 54)], 5, MARI) for q in (-6, 12)]
    c.restore()

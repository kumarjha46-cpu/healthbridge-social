"""Healthbridge story engine.
python3 engine.py stories/<slug> <lang> still [t1,t2,...]   -> contact sheet  $HB_WORK/<slug>/still_<lang>.jpg
python3 engine.py stories/<slug> <lang> render              -> $HB_WORK/<slug>/<lang>.mp4 (needs voice.py run first)
A story = story.json (words, timing) + scenes.py (drawing). scenes.py runs inside this file's namespace, so it can use everything here and in kit.py."""
import sys, json, math, subprocess, os, numpy as np, cv2, soundfile as sf
import kit; from kit import *
STORY, LG, MODE = sys.argv[1].rstrip('/'), sys.argv[2], sys.argv[3]; kit.LANG = LG; AR = LG == 'ar'; LATD = LG not in ('ar', 'bn'); SR = 44100
J = json.load(open(STORY+'/story.json')); OUT = os.environ.get('HB_WORK', '/home/claude/hb_work')+'/'+J['slug']; LINES = J['lines'][LG]; S = J['labels'][LG]; NL = len(LINES)
_dig = {'ar': '٠١٢٣٤٥٦٧٨٩', 'bn': '০১২৩৪৫৬৭৮৯'}.get(LG)
num = lambda n: ''.join(_dig[int(d)] if d.isdigit() else d for d in str(n)) if _dig else str(n)
QM = '؟' if AR else '?'
# ---------- timeline: T[i], E[i] = start and end of spoken line i; SC = [(scene name, start)]
V = [sf.read(f'{OUT}/voice/{LG}_{i:02d}.wav')[0].astype(np.float32) for i in range(NL)]
T, E = [], []; q = .1
for v, g in zip(V, J['gaps']): T.append(q); q += len(v)/SR; E.append(q); q += g
END = q; NF = int(END*FPS); SC = [(n, 0 if k == 0 else T[k]+d) for n, k, d in J['scenes']]
# mouth of the presenter follows the voice from line guide_from on
env = np.zeros(NF+60)
for i in range(J['guide_from'], NL):
    n = SR//FPS; v = V[i]
    for k in range(len(v)//n): env[min(NF+59, int(T[i]*FPS)+k)] = float(np.sqrt(np.mean(v[k*n:(k+1)*n]**2)))
env = np.clip(env/.17, 0, 1)**.75; env = np.maximum(env*.75, np.convolve(env, [.25, .5, .25], 'same')*.95)
talk = lambda t: float(env[min(len(env)-1, max(0, int(t*FPS)))])
wide = lambda t: math.sin(t*23)*.5+math.sin(t*9)*.5
# ---------- captions (word by word)
CAPY = {int(k): v for k, v in J.get('caption_y', {}).items()}; NOCAP = set(J.get('no_caption', []))
CAP = []
for i, l in enumerate(LINES):
    ws = l.split(' '); ch, cur = [], []; lim = {'ar': 18, 'bn': 17, 'ru': 17}.get(LG, 15)
    for w in ws:
        cur.append(w)
        if len(cur) == 3 or len(' '.join(cur)) > lim or w[-1] in '.!?؟,،।': ch.append(cur); cur = []
    if cur: ch.append(cur)
    wt = [len(w)+1.5+(3 if w[-1] in '.!?؟।' else 1.5 if w[-1] in ',،' else 0) for w in ws]; tot = sum(wt); tt = T[i]; k = 0
    for c_ in ch:
        st = []
        for w in c_: st.append(tt); tt += wt[k]/tot*(E[i]-T[i]); k += 1
        CAP.append([i, [w.strip('.,،।') for w in c_], st, tt])
for a, b in zip(CAP, CAP[1:]): a[3] = min(b[2][0], a[3]+.45)
def captions(c, t):
    for i, ws, st, en in CAP:
        if not (st[0]-.03 <= t < en) or i in NOCAP: continue
        y = CAPY.get(i, 1530); size = {'ar': 74, 'bn': 76, 'ru': 70}.get(LG, 78); gap = size*.42; w = [twidth(x, size) for x in ws]; tot = sum(w)+gap*(len(ws)-1)
        if tot > 960: size = int(size*960/tot); gap = size*.42; w = [twidth(x, size) for x in ws]; tot = sum(w)+gap*(len(ws)-1)
        x = W/2+tot/2 if AR else W/2-tot/2; pop = .8+.2*back((t-st[0]+.03)/.16)
        c.save(); c.translate(W/2, y); c.scale(pop, pop); c.translate(-W/2, -y)
        for j, (s, ww) in enumerate(zip(ws, w)):
            on = t >= st[j]-.02 and (j == len(ws)-1 or t < st[j+1]-.02); cx = x-ww/2 if AR else x+ww/2
            text(c, s, cx, y, size, hx('ffd23f') if on else WHITE, stroke=11, sk=hx('14233a'), sc=1.07 if on else 1); x += -(ww+gap) if AR else ww+gap
        c.restore(); return
# ---------- backgrounds (cached)
def cached(fn):
    st = {}
    def g(*a):
        if a not in st: su = C.ImageSurface(C.FORMAT_ARGB32, W, H); fn(C.Context(su), *a); st[a] = su
        return st[a]
    return g
def put(c, su): c.set_source_surface(su, 0, 0); c.paint()
@cached
def bg_room(c):
    grad(c, 0, 0, 0, 1400, [(0, hx('ffe3c2')), (1, hx('ffd0a6'))]); c.paint()
    for i in range(0, 1080, 90): line(c, [(i, 0), (i, 1380)], 2, (1, 1, 1, .18), C.LINE_CAP_BUTT)
    shadow_box(c, 90, 470, 360, 420, 20); box(c, 90, 470, 360, 420, 20, hx('fffaf2')); c.save(); rr(c, 112, 492, 316, 376, 10); c.clip(); grad(c, 0, 490, 0, 870, [(0, hx('6db8e8')), (.7, hx('ffd9a0')), (1, hx('ffb884'))]); c.paint(); ell(c, 340, 740, 44, 44, hx('fff0c4'))
    for x, w, h in ((112, 60, 120), (168, 44, 170), (214, 70, 100), (286, 50, 150), (338, 60, 90), (396, 40, 130)): box(c, x, 868-h, w, h+10, 4, hx('b98a86'))
    ell(c, 249, 768, 34, 30, hx('b98a86')); line(c, [(249, 745), (249, 712)], 5, hx('b98a86')); c.restore(); line(c, [(270, 492), (270, 868)], 10, hx('fffaf2')); line(c, [(112, 680), (428, 680)], 10, hx('fffaf2'))
    for q in (0, 1): X = 60 if not q else 430; c.move_to(X, 440); c.curve_to(X+20, 600, X-10, 800, X+6, 940); c.line_to(X+64, 940); c.curve_to(X+50, 800, X+80, 600, X+58, 440); c.close_path(); col(c, hx('d9744f')); c.fill()
    box(c, 40, 428, 470, 20, 10, hx('8a5a3c'))
    for x, y, w, h, k in ((640, 520, 150, 190, '9fc6b8'), (830, 480, 170, 130, 'f0b660')): shadow_box(c, x, y, w, h, 8, 8); box(c, x, y, w, h, 8, hx('7a4c33')); box(c, x+12, y+12, w-24, h-24, 4, hx(k)); ell(c, x+w/2, y+h*.62, w*.24, h*.18, (1, 1, 1, .5))
    grad(c, 0, 1390, 0, 1920, [(0, hx('b9774d')), (1, hx('8f5636'))]); c.rectangle(0, 1390, W, 530); c.fill(); box(c, 0, 1378, W, 18, 0, hx('fff3e2'))
    ell(c, 540, 1600, 560, 150, hx('c9513f')); ell(c, 540, 1600, 510, 128, hx('e9c27c')); ell(c, 540, 1600, 470, 112, hx('b9423a')); [ell(c, 540+420*math.cos(a), 1600+96*math.sin(a), 14, 8, hx('e9c27c')) for a in np.linspace(0, 6.283, 25)]
@cached
def bg_sofa(c):
    k = hx('3f7f8c'); box(c, 60, 1090, 960, 330, 60, shade(k, .85)); box(c, 40, 1180, 130, 260, 50, k); box(c, 910, 1180, 130, 260, 50, k); box(c, 150, 1270, 385, 150, 34, shade(k, 1.12)); box(c, 545, 1270, 385, 150, 34, shade(k, 1.12)); [box(c, x, 1430, 40, 40, 8, hx('5b3826')) for x in (110, 930)]
@cached
def bg_hall(c, danger):
    a, b = (hx('d8eef5'), hx('b9dbe8')) if not danger else (hx('f7cfc4'), hx('e39a90')); grad(c, 0, 0, 0, 1400, [(0, a), (1, b)]); c.paint(); box(c, 0, 980, W, 26, 0, (.09, .5, .56, .55)); box(c, 0, 1012, W, 8, 0, (.09, .5, .56, .35))
    for x in (30, 850): shadow_box(c, x, 420, 200, 560, 10, 8); box(c, x, 420, 200, 560, 10, WHITE); box(c, x+16, 440, 168, 540, 6, hx('9cc7d6')); box(c, x+50, 490, 100, 150, 8, hx('dff4fa')); ell(c, x+160, 720, 9, 9, WHITE)
    grad(c, 0, 1390, 0, 1920, [(0, hx('cfd9e2')), (1, hx('a7b7c5'))]); c.rectangle(0, 1390, W, 530); c.fill(); [line(c, [(540+(x-540)*.8, 1390), (540+(x-540)*2.2, 1920)], 3, (1, 1, 1, .45)) for x in range(-300, 1500, 160)]; [line(c, [(0, y), (W, y)], 3, (1, 1, 1, .45)) for y in (1450, 1540, 1670, 1850)]
@cached
def bg_studio(c):
    grad(c, 0, 0, 0, H, [(0, hx('c9f3f4')), (.55, hx('e9fbf7')), (1, hx('ffe9cf'))]); c.paint(); ell(c, 100, 260, 340, 340, (1, 1, 1, .35)); ell(c, 1010, 900, 300, 300, (1, 1, 1, .35)); ell(c, 540, 2020, 900, 420, hx('9fe0e0'))
@cached
def bg_sky(c):
    grad(c, 0, 0, 0, 1000, [(0, hx('5cbcf0')), (1, hx('d8f3fb'))]); c.paint(); glow(c, 900, 210, 360, hx('fff2b0'), .9); ell(c, 900, 210, 74, 74, hx('ffe07a'))
    for x, y, r, k in ((160, 1180, 420, '8fd3a0'), (840, 1200, 480, '7cc890')): ell(c, x, y, r, 400, hx(k))
    ell(c, 540, 1900, 1100, 960, hx('63b67c')); ell(c, 540, 2000, 1100, 900, hx('57a870'))
@cached
def bg_airport(c, sign):
    grad(c, 0, 0, 0, 1400, [(0, hx('e8f1f7')), (1, hx('cfe0ec'))]); c.paint(); c.save(); c.rectangle(0, 470, W, 640); c.clip(); grad(c, 0, 470, 0, 1110, [(0, hx('6cc3f0')), (.8, hx('e4f6fc'))]); c.paint(); [cloud(c, x, y, s) for x, y, s in ((170, 640, .9), (610, 580, .7), (930, 690, 1.))]; box(c, 0, 1010, W, 110, 0, hx('9fb7a8')); box(c, 0, 1050, W, 80, 0, hx('8797a6')); [box(c, x, 1074, 90, 10, 3, WHITE) for x in range(30, W, 190)]; c.restore()
    for x in range(0, W+1, 270): box(c, x-9, 470, 18, 650, 0, hx('f6fafc'))
    box(c, 0, 458, W, 20, 0, hx('f6fafc')); box(c, 0, 1104, W, 26, 0, hx('f6fafc')); box(c, 0, 1130, W, 270, 0, hx('b9cfdf')); grad(c, 0, 1390, 0, 1920, [(0, hx('d9e2ea')), (1, hx('a9b9c8'))]); c.rectangle(0, 1390, W, 530); c.fill(); [line(c, [(540+(x-540)*.8, 1390), (540+(x-540)*2.2, 1920)], 3, (1, 1, 1, .5)) for x in range(-300, 1500, 160)]; [line(c, [(0, y), (W, y)], 3, (1, 1, 1, .5)) for y in (1450, 1540, 1670, 1850)]
    if sign: w = max(twidth(sign, 44)+150, 330); [line(c, [(540+q*w*.32, 420), (540+q*w*.32, 490)], 8, MUT) for q in (-1, 1)]; box(c, 540-w/2, 484, w, 84, 14, hx('ffd23f')); text(c, sign, 540+(-38 if AR else 38), 526, 44, NAVY); plane(c, 540+(1 if AR else -1)*(w/2-62), 526, .22, -.35)
@cached
def bg_cabin(c):
    grad(c, 0, 0, 0, H, [(0, hx('f4f8fb')), (.7, hx('dbe6ee')), (1, hx('b9c9d6'))]); c.paint(); box(c, -20, 200, W+40, 240, 40, WHITE); box(c, -20, 410, W+40, 34, 12, hx('c6d5e0')); [line(c, [(x, 215), (x, 405)], 5, hx('d5e0e8')) for x in (0, 360, 720, 1080)]; [box(c, x+130, 372, 100, 18, 9, hx('b4c5d2')) for x in (0, 360, 720)]
    box(c, 0, 1440, W, 480, 0, hx('4d6f8f')); [box(c, 0, y, W, 14, 0, hx('5b7ea0')) for y in range(1470, 1920, 60)]
def rays(c, x, y, t, k, a=.12, n=14):
    c.save(); c.translate(x, y); c.rotate(t*.18)
    for i in range(n): c.rotate(2*math.pi/n); poly(c, [(0, 0), (1700, -110), (1700, 110)], (*k[:3], a))
    c.restore()
def dust(c, t, n=14, k=WHITE, a=.5):
    for i in range(n): u = (i*.618+t*.03*(1+i % 3)) % 1; ell(c, (i*137.5+30*math.sin(t+i)) % W, H*(1-u), 4+i % 4, 4+i % 4, (*k[:3], a*math.sin(math.pi*u)))
def stick(c, h, ground): line(c, [(h[0], h[1]-14), (h[0]+16, ground)], 13, hx('6b4129')); line(c, [(h[0]-26, h[1]-12), (h[0]+8, h[1]-16)], 17, hx('6b4129'))
def zoom(c, s, x=W/2, y=H/2, dx=0, dy=0): c.translate(x+dx, y+dy); c.scale(s, s); c.translate(-x, -y)
def shake(t, t0, a, d=.45):
    u = t-t0; return (a*(1-u/d)*math.sin(u*70), a*(1-u/d)*math.cos(u*57)) if 0 <= u < d else (0, 0)
# ---------- picture library: icons, props, panels, standard scenes
ICON = ['knee', 'icu', 'pill', 'cal']
def icon(c, k, x, y, s, t=0):
    c.save(); c.translate(x, y); c.scale(s, s)
    if k == 'knee': c.rectangle(-60, -58, 120, 116); c.clip(); bone(c, 0, -34, 48, 1); bone(c, 0, 38, 48, -1); box(c, -36, -9, 72, 11, 5, hx('8195a8')); box(c, -36, 5, 72, 9, 4, CYAN)
    if k == 'icu': box(c, -52, -40, 104, 74, 12, NAVY); ecg(c, -44, -3, 88, 22, t, GREEN if False else hx('5ff0a0'), 5); box(c, -8, 34, 16, 18, 2, MUT); box(c, -28, 50, 56, 8, 4, MUT)
    if k == 'pill': capsule(c, -12, -8, 44, .7, RED, WHITE); capsule(c, 26, 22, 36, -.5, CYAN, hx('fff1d8'))
    if k == 'cal': box(c, -46, -42, 92, 90, 12, WHITE); box(c, -46, -42, 92, 28, 10, RED); text(c, '+'+num(3), 0, 20, 46, NAVY, latin=LATD); [line(c, [(q*22, -50), (q*22, -34)], 8, NAVY) for q in (-1, 1)]
    c.restore()
def bone(c, x, y, r, q):
    k = hx('f6ead2'); kk = hx('e4d2b0'); c.save(); c.translate(x, y); c.scale(1, q); c.move_to(-r*.36, -r*1.5); c.line_to(r*.36, -r*1.5); c.curve_to(r*.36, -r*.2, r*.62, r*.1, r*.66, r*.5); c.curve_to(r*.62, r*.95, r*.12, r*.9, 0, r*.62); c.curve_to(-r*.12, r*.9, -r*.62, r*.95, -r*.66, r*.5); c.curve_to(-r*.62, r*.1, -r*.36, -r*.2, -r*.36, -r*1.5); c.close_path(); grad(c, -r*.6, 0, r*.6, 0, [(0, k), (1, kk)]); c.fill(); c.restore()
def ecg(c, x, y, w, h, t, k, lw=6):
    pts = []
    for i in range(61):
        u = i/60; p = (u*2-t*.9) % 1; v = 0
        if .40 < p < .46: v = -(p-.40)/.06*.4
        elif .46 <= p < .50: v = -.4+(p-.46)/.04*1.9
        elif .50 <= p < .55: v = 1.5-(p-.50)/.05*2.1
        elif .55 <= p < .60: v = -.6+(p-.55)/.05*.6
        pts.append((x+u*w, y-v*h*.6))
    line(c, pts, lw, k)
def capsule(c, x, y, r, rot, a, b):
    c.save(); c.translate(x, y); c.rotate(rot); rr(c, -r, -r*.42, 2*r, r*.84, r*.42); c.save(); c.clip(); c.rectangle(-r, -r, r, 2*r); col(c, a); c.fill(); c.rectangle(0, -r, r, 2*r); col(c, b); c.fill(); c.rectangle(-r, -r*.3, 2*r, r*.16); col(c, (1, 1, 1, .45)); c.fill(); c.restore(); c.restore()
def calendar(c, x, y, s, n, fl, k=RED, lab=None):
    c.save(); c.translate(x, y); c.scale(s, s); shadow_box(c, -95, -100, 190, 210, 22); box(c, -95, -100, 190, 210, 22, WHITE); box(c, -95, -100, 190, 58, 22, k); box(c, -95, -66, 190, 24, 0, k); [line(c, [(q*45, -118), (q*45, -84)], 13, NAVY) for q in (-1, 1)]
    c.save(); c.translate(0, -42); c.scale(1, max(.06, abs(math.cos(fl*math.pi)))); text(c, str(n), 0, 62, 104, NAVY, latin=LATD); c.restore(); lab and text(c, lab, 0, 92, 30, MUT, False); c.restore()
def toggles(c, t, a, lab, y, b):
    q = back((t-a-.9)/.3)
    if q <= 0: return
    ok = int((t-a)*2.4) % 2 == 0; w = twidth(lab, 62)+200; c.save(); c.translate(0, y); c.scale(q, q); shadow_box(c, -w/2, -56, w, 112, 56, 12); box(c, -w/2, -56, w, 112, 56, WHITE); d = 1 if AR else -1; text(c, lab, d*(w/2-44), 0, 62, NAVY, True, 'r' if AR else 'l'); x = -d*(w/2-72); ell(c, x, 0, 42, 42, GREEN if ok else RED)
    if ok: tick(c, x, 0, 20, WHITE, 10)
    else: line(c, [(x-15, -15), (x+15, 15)], 10, WHITE); line(c, [(x+15, -15), (x-15, 15)], 10, WHITE)
    c.restore()
FR = {}
def guide(c, x, y, s, t, hands, mood=.8, look=(0, 0), palm=False, legs=False, tilt=0., thumbs=False): return person(c, 'guide', x, y, s, t, mood, talk(t), hands, look=look, palm=palm, legs=legs, tilt=tilt, wide=wide(t), thumbs=thumbs, point=True)
def panels(c, t, PAN, PF, numbered=4):
    """Presenter below a big rounded picture panel. PF = list of draw functions f(c, t, start, end), PAN = their start times plus the end time.
    Each picture is drawn around (0, 0), about 948 x 788."""
    n = len(PF); put(c, bg_studio()); dust(c, t); i = max(k for k in range(n) if t >= PAN[k]); a, b = PAN[i], PAN[i+1]; e = clamp((t-a)/.2); o = clamp((b-t)/.12) if i < n-1 else 1; sx = min(math.sin(e*math.pi/2), math.sin(o*math.pi/2)) if i or o < 1 else 1; pulse = math.sin(t*5)*12
    pose = [((-150, -80), (190, -390+pulse)), ((-190, -390+pulse), (150, -80)), ((-150, -80), (190, -390+pulse)), ((-190, -390+pulse), (150, -80)), ((-200, -330+pulse), (200, -330-pulse))][i % 4 if i < n-1 or n < 5 else 4]
    guide(c, 540, 1985, 1.22, t, pose, look=(.4 if i % 2 == 0 and i < 4 else -.4 if i < 4 else 0, -.6*(1 if (t*.7) % 2 > 1.2 else 0)), tilt=.04*(1 if i % 2 == 0 else -1))
    c.save(); c.translate(540, 605); c.scale(max(sx, .02), 1); shadow_box(c, -492, -412, 984, 824, 60, 22); box(c, -492, -412, 984, 824, 60, WHITE); c.save(); rr(c, -474, -394, 948, 788, 46); c.clip(); PF[i](c, t, a, b); c.restore()
    if i < numbered: q = back((t-a-.08)/.3); d = -1; ell(c, d*418, -352, 82*q, 82*q, WHITE); ell(c, d*418, -352, 70*q, 70*q, RED); q > .3 and text(c, num(i+1), d*418, -352, 92*q, WHITE)
    c.restore()
def endcard(c, t):
    """Standard last scene (scene name 'I', last line). Labels: send, send2, disc."""
    u = t-SC[-1][1]; put(c, bg_studio()); rays(c, 540, 900, t, MARI, .12); dust(c, t, 18, hx('ffd23f'), .8); wv = lambda s: ((168+18*math.sin(t*9+s)), -415)
    PL_ = clamp((t-T[-1]-.5)/1.3)
    if 0 < PL_ < 1: x, y = lerp(540, 900, PL_), 1200-1100*PL_+0*u; c.save(); c.translate(x, y); c.rotate(-1.15+.2*math.sin(PL_*9)); c.scale(1.5, 1.5); poly(c, [(-70, -40), (80, 0), (-70, 40), (-40, 0)], WHITE); poly(c, [(-40, 0), (80, 0), (-70, 40)], hx('a9c9dc')); c.restore()
    c.save(); c.rectangle(0, 0, W, 1500); c.clip(); e = [back((u-.3-.08*i)/.4, 1.3) for i in range(4)]; person(c, 'father', 185, 1230+(1-e[1])*900, .86, t, 1, hands=((-150, -405+14*math.sin(t*8)), (70, -60)), seed=2); person(c, 'mother', 405, 1240+(1-e[2])*900, .86, t, 1, hands=((-70, -90), (70, -90)), seed=3); person(c, 'son', 630, 1205+(1-e[3])*900, .92, t, 1, hands=((-90, -60), (90, -60)), seed=1); guide(c, 860, 1225+(1-e[0])*900, 1.0, t, ((-120, -50), wv(0)), palm=True, mood=1); c.restore()
    q = eo((u-.1)/.4); c.save(); c.translate(0, -(1-q)*400); shadow_box(c, 130, 190, 820, 200, 50, 16); box(c, 130, 190, 820, 200, 50, WHITE); logo(c, 214, 222, 136); text(c, 'Healthbridge', 378, 272, 78, NAVY, True, 'l', latin=True); text(c, 'I N T E R N A T I O N A L', 382, 340, 30, MUT, False, 'l', latin=True, maxw=560); c.restore()
    q = back((u-.02)/.32, 1.1); c.save(); c.translate(540, 1470+(1-q)*700); shadow_box(c, -490, -240, 980, 450, 56, 20, .07); box(c, -490, -240, 980, 450, 56, NAVY); text(c, S['send'], 0, -170, 66, hx('ffd23f'), maxw=880); text(c, S['send2'], 0, -84, 56, WHITE, maxw=880); p = 1+.025*math.sin(t*6); c.save(); c.translate(0, 40); c.scale(p, p); box(c, -430, -56, 860, 112, 56, hx('1faf5e')); text(c, 'WhatsApp  +91 87961 77360', 0, 0, 54, WHITE, latin=True, maxw=780); c.restore(); text(c, S['disc'], 0, 150, 32, hx('b9c9d6'), False, maxw=880); c.restore()
def wipe(c, t):
    for n, s in SC[1:]:
        if n in J.get('no_wipe', []): continue
        u = (t-s)/.36+.5
        if 0 < u < 1:
            for i, k in enumerate((CYAN, WHITE, MARI, NAVY)): x = lerp(-700, W+700, clamp(u*1.35-.35+i*.0+.09*(3-i)-.05)); hw = 330 if i < 3 else 420; poly(c, [(x-hw+160, 0), (x+hw+160, 0), (x+hw-160, H), (x-hw-160, H)], k)
SU = C.ImageSurface(C.FORMAT_ARGB32, W, H)
def frame(t):
    c = C.Context(SU); FR['vhs'] = False; n = [x for x in SC if t >= x[1]][-1][0]; c.set_source_rgb(1, 1, 1); c.paint(); SCN[n](c, t); captions(c, t); wipe(c, t); SU.flush()
    f = np.frombuffer(SU.get_data(), np.uint8).reshape(H, W, 4)
    f = cv2.cvtColor(f, cv2.COLOR_BGRA2RGB)
    if FR['vhs']:
        rg = np.random.default_rng(int(t*30)); cut = 1000
        for _ in range(7): y = int(rg.integers(0, cut)); h = int(rg.integers(10, 60)); f[y:min(cut, y+h)] = np.roll(f[y:min(cut, y+h)], int(rg.integers(-70, 70)), 1)
        f[:cut:4] = (f[:cut:4]*.8).astype(np.uint8)
    return f

# ---------- sound: scenes.py fills MUSIC = [(start, end, 'soft'|'tense'|'pop')] and FX = [(name, time, gain, *args)]
rng = np.random.default_rng(5); tt_ = lambda d: np.arange(int(d*SR))/SR; hz = lambda m: 440*2**((m-69)/12); lp = lambda x, n: np.convolve(x, np.ones(n)/n, 'same'); noise = lambda x: rng.normal(0, 1, len(x))
def add(b, a, t, g=1.): i = int(max(0, t)*SR); a = np.asarray(a, np.float32)[:max(0, len(b)-i)]; b[i:i+len(a)] += a*g
def mar(m, d=.7): f = hz(m); x = tt_(d); return (np.sin(2*np.pi*f*x)*np.exp(-x*6)+.4*np.sin(2*np.pi*3.93*f*x)*np.exp(-x*22)+.18*np.sin(4*np.pi*f*x)*np.exp(-x*9))*np.minimum(1, x*500)
def bass(m, d=.42): f = hz(m); x = tt_(d); return np.tanh(1.6*(np.sin(2*np.pi*f*x)+.3*np.sin(4*np.pi*f*x)))*np.exp(-x*4.5)*np.minimum(1, x*200)
def kick(): x = tt_(.22); return np.sin(2*np.pi*(48*x+(1-np.exp(-x*34))*3.6))*np.exp(-x*15)
def hat(): x = tt_(.05); n = noise(x); return (n-lp(n, 5))*np.exp(-x*85)
def clap(): x = tt_(.14); n = noise(x); return (lp(n, 3)-lp(n, 24))*(np.exp(-x*32)+.6*np.exp(-np.abs(x-.012)*220))
def chord(ms, d): x = tt_(d); return sum(np.sin(2*np.pi*hz(m)*x+.3*np.sin(2*np.pi*5*x))+.3*np.sin(4*np.pi*hz(m)*x) for m in ms)*np.minimum(1, x*8)*np.minimum(1, (d-x)*6)
def s_pop(f=520): x = tt_(.13); return np.sin(2*np.pi*(f*x+900*x*x))*np.exp(-x*30)
def s_whoosh(d=.42): x = tt_(d); n = noise(x); return (lp(n, 7)-lp(n, 60))*np.sin(np.pi*x/d)**2*1.6
def s_thud(): x = tt_(.25); return np.sin(2*np.pi*(95*x-120*x*x))*np.exp(-x*17)+.35*lp(noise(x), 9)*np.exp(-x*45)
def s_ding(m=88): x = tt_(.9); return (np.sin(2*np.pi*hz(m)*x)+.5*np.sin(2*np.pi*hz(m)*2.76*x)*np.exp(-x*7))*np.exp(-x*5)
def s_cash(): o = np.zeros(int(.8*SR)); add(o, s_ding(91), .07, .8); add(o, s_ding(95), .13, .7); x = tt_(.09); n = noise(x); add(o, (n-lp(n, 4))*np.exp(-x*45), 0, .7); return o
def s_wah(m=58, d=.26): x = tt_(d); f = hz(m)*(1-.03*x/d); y = sum(np.sin(2*np.pi*np.cumsum(f)/SR*k)/k for k in range(1, 7)); return lp(y, 14)*np.minimum(1, x*25)*np.minimum(1, (d-x)*12)*(.75+.25*np.sin(2*np.pi*5.5*x))
def s_paper(d=.5): x = tt_(d); return lp(noise(x), 4)*(.5+.5*np.sign(np.sin(2*np.pi*26*x)))*np.sin(np.pi*x/d)
def s_scratch(): x = tt_(.22); n = noise(x); return np.sin(2*np.pi*(300*x+1800*x*x))*np.exp(-x*6)*.5+(n-lp(n, 5))*np.exp(-x*9)*.4
def s_rewind(d=1.): x = tt_(d); f = 700+900*np.abs(np.sin(2*np.pi*3.1*x))+500*x; n = noise(x); return (np.sin(2*np.pi*np.cumsum(f)/SR)*(.6+.4*np.sin(2*np.pi*34*x))*.5+.3*(n-lp(n, 6)))*np.minimum(1, x*20)*np.minimum(1, (d-x)*15)
def s_plane(d=1.6): x = tt_(d); return lp(noise(x), 40)*np.sin(np.pi*x/d)**2*3
def s_bell(): return s_ding(79)+.6*s_ding(86)
MAJ = [(36, [60, 64, 67]), (43, [59, 62, 67]), (45, [60, 64, 69]), (41, [60, 65, 69])]; MIN = [(45, [57, 60, 64]), (41, [57, 60, 65]), (38, [57, 62, 65]), (40, [56, 59, 64])]
def section(mu, t0, t1, style, bpm=112):
    b = 60/bpm; k = 0; t = t0; prog = MIN if style == 'tense' else MAJ
    while t < t1-.05:
        root, ms = prog[(k//8) % 4]; s = k % 8
        if style == 'soft':
            if s in (0, 3, 5, 6): add(mu, mar(ms[(k*2) % 3]+12), t, .5)
            if s in (0, 4): add(mu, bass(root), t, .55)
            if s % 2: add(mu, hat(), t, .16)
        if style == 'tense':
            add(mu, mar(ms[s % 3], .25), t, .5)
            if s in (0, 3, 4, 7): add(mu, bass(root, .25), t, .6)
            if s in (0, 4): add(mu, kick(), t, .5)
        if style == 'pop':
            if s in (0, 4, 5): add(mu, kick(), t, .75)
            if s in (2, 6): add(mu, clap(), t, .55)
            add(mu, hat(), t, .22 if s % 2 else .12)
            if s in (0, 3, 6): add(mu, bass(root), t, .62)
            if s in (0, 2, 3, 5, 7): add(mu, mar(ms[(k*3) % 3]+12), t, .42)
            if s == 0: add(mu, chord(ms, b*4), t, .07)
        k += 1; t += b/2
def soundtrack(path):
    N = int((END+1)*SR); vo, mu, fx = [np.zeros(N, np.float32) for _ in range(3)]
    for v, t in zip(V, T): add(vo, v, t)
    for m in MUSIC: section(mu, *m)
    add(mu, chord([48, 60, 64, 67, 72], 1.4), END-1.35, .12); [add(mu, mar(m), END-1.35+i*.07, .5) for i, m in enumerate((72, 76, 79, 84))]
    for n, s in SC[1:]: add(fx, s_whoosh(), s-.21, .5)
    for n, t, g, *a in FX: add(fx, globals()['s_'+n](*a), t, g)
    e = np.convolve(np.abs(vo)[::50], np.ones(106)/106, 'same').repeat(50)[:N]; e = np.pad(e, (0, N-len(e))); mu *= 1-.5*np.clip(e/.06, 0, 1)
    x = (vo*.95+fx*.42+mu*.26)[:int(END*SR)]; f = int(.35*SR); x[-f:] *= np.linspace(1, 0, f); x = np.tanh(x*1.05)/np.tanh(1.05); x /= max(1, np.abs(x).max()/.93); sf.write(path, x, SR)

# ---------- the story
SCN, MUSIC, FX = {}, [], []
exec(compile(open(STORY+'/scenes.py').read(), STORY+'/scenes.py', 'exec'), globals())
def part(a, b):
    f0, f1 = NF*a//b, NF*(a+1)//b; tmp = f'{OUT}/{LG}_p{a}.tmp.mp4'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '23', '-profile:v', 'high', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    for n in range(f0, f1): p.stdin.write(frame(n/FPS).tobytes())
    p.stdin.close(); assert p.wait() == 0; os.rename(tmp, f'{OUT}/{LG}_p{a}.mp4')
if __name__ == '__main__':
    if MODE == 'still':
        ts = [float(x) for x in sys.argv[4].split(',')] if len(sys.argv) > 4 else [0]+[min(END-.1, x) for i in range(NL) for x in (T[i]+.25*(E[i]-T[i]), E[i]+.05)]
        fs = [cv2.resize(frame(x), (288, 512), interpolation=cv2.INTER_AREA) for x in ts]; n = 10
        while len(fs) % n: fs.append(np.zeros_like(fs[0]))
        cv2.imwrite(f'{OUT}/still_{LG}.jpg', cv2.cvtColor(np.vstack([np.hstack(fs[i:i+n]) for i in range(0, len(fs), n)]), cv2.COLOR_RGB2BGR), [1, 86]); print(LG, 'length', round(END, 1), 'scenes', [(n, round(s, 1)) for n, s in SC])
    elif MODE.startswith('part'): part(int(MODE[4:]), 2)
    else:
        soundtrack(f'{OUT}/{LG}.wav'); ps = [subprocess.Popen([sys.executable, __file__, STORY, LG, f'part{a}']) for a in (0, 1)]; assert all(p.wait() == 0 for p in ps)
        open(f'{OUT}/{LG}.txt', 'w').write(''.join(f"file '{OUT}/{LG}_p{a}.mp4'\n" for a in (0, 1)))
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{OUT}/{LG}.txt', '-i', f'{OUT}/{LG}.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', f'{OUT}/{LG}.mp4'], check=True); print('DONE', f'{OUT}/{LG}.mp4', round(END, 1), 's', round(os.path.getsize(f'{OUT}/{LG}.mp4')/1e6, 1), 'MB')

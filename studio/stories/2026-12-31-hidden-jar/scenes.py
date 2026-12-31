# Dad hides a jar of herbs from the surgeon. The jar is a character with its own face, arms and legs. See story.json for the words.
SCS = dict(SC); QS = -1 if AR else 1; WHO['cousin'] = dict(top='5d4a86', leg='2a3348', skin=hx('c08a62'), hair=hx('2a211f'), style='son')
MX = lambda x: W-x if AR else x          # mirrors a screen position for Arabic
DX = lambda x: -x if AR else x           # mirrors a distance
at = lambda i, k: lerp(T[i], E[i], k)    # moment k (0..1) inside line i
def _starts(i, marks): ws = LINES[i].split(' '); st = [x for ch in CAP if ch[0] == i for x in ch[2]]; return [st[0]]+[st[k+1] for k in range(len(ws)-1) if ws[k][-1] in marks]
sent = lambda i: _starts(i, '.!?؟।')     # start of every sentence in line i
bits = lambda i: _starts(i, '.!?؟।,،')   # start of every part between commas too
HANDS = lambda l, r: ((l, r) if not AR else ((-r[0], r[1]), (-l[0], l[1])))   # hands written for left-to-right, mirrored for Arabic
def ill(c, k=(.13, .19, .29, .85), y=1690): text(c, S['ill'], 540, y, 36, k, False)
def lab(c, x, y, s, k, q=1., size=56, maxw=400, rot=0., fg=WHITE, pad=28): q > 0 and badge(c, x, y, s, k, q, rot, int(size*min(1, maxw/max(1, twidth(s, size)))), fg, pad)
def cross(c, x, y, r, k, w=None): line(c, [(x-r, y-r), (x+r, y+r)], w or r*.5, k); line(c, [(x+r, y-r), (x-r, y+r)], w or r*.5, k)
def bez(a, m, b, n=22): return [((1-u)**2*a[0]+2*u*(1-u)*m[0]+u*u*b[0], (1-u)**2*a[1]+2*u*(1-u)*m[1]+u*u*b[1]) for u in np.linspace(0, 1, n)]
def ring(c, x, y, rx, ry, w, k): ell(c, x, y, rx, ry); c.set_line_width(w); col(c, k); c.stroke()
def burst(c, x, y, r0, r1, n, w, k, ph=0.): [line(c, [(x+math.cos(z)*r0, y+math.sin(z)*r0), (x+math.cos(z)*r1, y+math.sin(z)*r1)], w, k) for z in np.linspace(ph, ph+6.283, n+1)[:-1]]
def headpos(x, y, s, t, seed=0, tk=0.): br = math.sin(t*2.1+seed)*4; return x, y+(-412+br*1.2+math.sin(t*2.6+seed*1.7)*3+tk*4)*s
def confetti(c, t, a, n=22, y0=350, h=800):
    for i in range(n): u = t*.45+i*.137; x, y = (i*173+60+30*math.sin(t*3+i)) % W, y0+(u % 1)*h; c.save(); c.translate(x, y); c.rotate(t*4+i); box(c, -9, -6, 18, 12, 3, (*hx(('ffd23f', 'e23d38', '16c8e0', '5cc7a0', 'f29bc0')[i % 5])[:3], a*math.sin((u % 1)*math.pi))); c.restore()
def header(c, t, t0, s, n=None, k=NAVY):
    """Title strip of a step, drops in from above."""
    e = back((t-t0-.02)/.32, 1.3); c.save(); c.translate(0, -(1-e)*420); shadow_box(c, 80, 176, 920, 150, 75, 14, .06); box(c, 80, 176, 920, 150, 75, k)
    if n: x = MX(155); r = 86+4*math.sin(t*6); ell(c, x, 251, r, r, WHITE); ell(c, x, 251, r-12, r-12, RED); text(c, num(n), x, 251, 100, WHITE); text(c, s, 540+DX(68), 251, 68, WHITE, maxw=690)
    else: text(c, s, 540, 251, 72, WHITE, maxw=820)
    c.restore()
# ---------------------------------------------------------------- props of this story
def leaf(c, x, y, r, rot, k):
    c.save(); c.translate(x, y); c.rotate(rot); c.move_to(0, r); c.curve_to(-r*.95, r*.3, -r*.6, -r*.7, 0, -r); c.curve_to(r*.6, -r*.7, r*.95, r*.3, 0, r); c.close_path(); col(c, k); c.fill(); line(c, [(0, r*1.25), (0, -r*.6)], max(r*.12, 2), shade(k, .7)); c.restore()
def eyes(c, x, y, r, t=0., look=(0, 0), shock=0., mood=.5, seed=0, brow=True, mouth=True, tk=0.):
    """A little face for things: two eyes, brows and a mouth."""
    bl = (t*.8+seed*.53) % 2.7; cl = 1 if shock > .5 else 1-.93*max(0, 1-abs(bl-.09)/.09)
    for q in (-1, 1):
        ell(c, x+q*r*1.12, y, r*(1+.12*shock), r*cl*(1+.2*shock), WHITE); ring(c, x+q*r*1.12, y, r*(1+.12*shock), r*cl*(1+.2*shock), r*.13, (.08, .14, .23, .55)); cl > .3 and (ell(c, x+q*r*1.12+look[0]*r*.38, y+look[1]*r*.38, r*(.55-.16*shock), r*(.55-.16*shock), NAVY), ell(c, x+q*r*1.12+look[0]*r*.38+r*.17, y+look[1]*r*.38-r*.2, r*.17, r*.17, WHITE))
        if brow: an = -mood*.0+(.35 if mood < 0 else -.05); line(c, [(x+q*r*1.75, y-r*(1.45+.4*shock)+(r*an if mood < 0 else 0)), (x+q*r*.55, y-r*(1.6+.5*shock)-(r*an if mood < 0 else 0))], r*.27, NAVY)
    if mouth:
        my = y+r*1.75; o = max(tk, .8*shock)
        if o > .1: ell(c, x, my, r*.5, r*(.18+.5*o), hx('6e1f28')); ell(c, x, my+r*.28*o, r*.32, r*.2*o, hx('e0686c'))
        else: line(c, bez((x-r*.62, my-r*.2*mood), (x, my+r*.62*mood), (x+r*.62, my-r*.2*mood), 10), r*.24, NAVY)
def limbs(c, w, t, step, k=NAVY, shoe=RED, h=46):
    for q in (-1, 1): a = 30*math.sin(t*14+(0 if q < 0 else math.pi))*step; line(c, [(q*w, -h), (q*w+a, -8)], 13, k); ell(c, q*w+a+7*q, -7, 25, 13, shoe)
def hand_(c, a, b, k=NAVY): m = ((a[0]+b[0])/2, (a[1]+b[1])/2+18); line(c, bez(a, m, b, 10), 12, k); ell(c, *b, 17, 17, WHITE); ring(c, *b, 17, 17, 4, k)
def jar(c, x, y, s, t, mood=.6, look=(0, 0), shock=0., hands=None, rot=0., step=0., legs=True, halo=0., wings=0., tk=0., shades=False, sq=0., face=True, arms=True):
    """The jar of herbal powder. x,y = feet. sq squashes it."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s*(1+.25*sq), s*(1-.3*sq)); b = 4*math.sin(t*6)*(1-shock); g = hx('7fae4e')
    if wings: f = math.sin(t*13)*.35*wings; [(c.save(), c.scale(q, 1), c.translate(66, -140+b), c.rotate(-.45+f), [ell(c, 52+i*20, -18+i*24, 62-i*12, 22, (1, 1, 1, .96), -.35+i*.25) for i in range(3)], c.restore()) for q in (-1, 1)]
    legs and limbs(c, 30, t, step); hl, hr = hands or ((-116, -92+6*math.sin(t*5)), (116, -92-6*math.sin(t*5)))
    rr(c, -80, -212+b, 160, 172, 36); col(c, (.88, .97, .98, .93)); c.fill(); c.save(); rr(c, -72, -204+b, 144, 156, 30); c.clip(); yy = -176+b; c.move_to(-90, yy+5*math.sin(t*5)); c.curve_to(-30, yy-12, 30, yy+12, 90, yy-5*math.sin(t*5)); c.line_to(90, 0); c.line_to(-90, 0); c.close_path(); col(c, g); c.fill(); [ell(c, -64+((i*47) % 130), -160+((i*31) % 110)+b, 4, 4, shade(g, .78)) for i in range(16)]; c.restore()
    line(c, bez((-62, -186+b), (-70, -130+b), (-60, -74+b)), 8, (1, 1, 1, .75)); rr(c, -80, -212+b, 160, 172, 36); c.set_line_width(6); col(c, hx('5f8f86')); c.stroke()
    box(c, -48, -88+b, 96, 40, 9, hx('fff6dd')); leaf(c, 0, -69+b, 15, 1.2, hx('2f9a58'))
    c.move_to(-88, -204+b); [c.line_to(-88+i*17.6, (-190 if i % 2 else -204)+b) for i in range(1, 11)]; c.curve_to(92, -236+b, 66, -258+b, 0, -258+b); c.curve_to(-66, -258+b, -92, -236+b, -88, -204+b); c.close_path(); pth = c.copy_path(); col(c, RED); c.fill(); c.save(); c.append_path(pth); c.clip(); [box(c, -88+i*32, -262+b, 14, 80, 0, (1, 1, 1, .45)) for i in range(6)]; [box(c, -95, -254+i*24+b, 190, 11, 0, (1, 1, 1, .45)) for i in range(3)]; c.restore(); line(c, [(-76, -216+b), (76, -216+b)], 9, hx('d9a441'))
    if face:
        eyes(c, 0, -152+b, 25, t, look, shock, mood, tk=tk)
        if shades: [box(c, q*28-27, -172+b, 54, 38, 13, NAVY) for q in (-1, 1)]; line(c, [(-60, -160+b), (60, -160+b)], 7, NAVY); [line(c, [(q*28-12, -160+b), (q*28+2, -146+b)], 5, (1, 1, 1, .6)) for q in (-1, 1)]
    if arms: hand_(c, (-78, -122+b), hl); hand_(c, (78, -122+b), hr)
    halo and ring(c, 0, -292+b, 66, 17, 12, (1, .82, .25, halo)); c.restore()
def med(c, k, x, y, s, t, look=(0, 0), shock=0., mood=.7, step=0., rot=0., hands=None, tk=0., legs=True, faces=True):
    """Medicines with faces. k: 0 tablets, 1 drops, 2 inhaler, 3 injection, 4 vitamins, 5 painkillers (blister), 6 bunch of herbs. x,y = feet, about 250 tall."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); b = 4*math.sin(t*6+k); legs and limbs(c, 26, t+k*.1, step, shoe=(RED, CYAN, MARI, GREEN, RED, hx('5b7ee0'), hx('8a5a3c'))[k]); hl, hr = hands or ((-108, -96+8*math.sin(t*6+k)), (108, -96-8*math.sin(t*6+k))); ey = -130+b; aw = 66
    if k == 0: box(c, -66, -196+b, 132, 156, 24, hx('f0913a')); box(c, -74, -244+b, 148, 58, 14, WHITE); [line(c, [(q, -236+b), (q, -196+b)], 5, hx('d5dee6')) for q in range(-56, 60, 16)]; box(c, -66, -92+b, 132, 38, 0, WHITE); capsule(c, 0, -73+b, 26, 0, RED, CYAN)
    if k == 1: box(c, -60, -170+b, 120, 130, 30, hx('4f9fe0')); box(c, -30, -200+b, 60, 36, 8, WHITE); ell(c, 0, -222+b, 26, 34, RED); box(c, -46, -84+b, 92, 34, 8, WHITE); drop(c, 0, -66+b, 12, hx('2f7fd0')); ey = -130+b; aw = 60
    if k == 2: box(c, -34, -250+b, 68, 80, 12, hx('b9c7d3')); rr(c, -56, -200+b, 112, 160, 22); col(c, hx('3f8fd8')); c.fill(); poly(c, [(40, -92+b), (104, -80+b), (104, -36+b), (30, -40+b)], hx('2f6fb0')); aw = 56; [ell(c, 118+60*v, -58+b-18*v, 9+22*v, 8+18*v, (1, 1, 1, .85*(1-v))) for v in [((t*1.3+i*.33) % 1) for i in range(3)]]; ey = -148+b
    if k == 3: line(c, [(0, -262+b), (0, -214+b)], 7, hx('8fa6bd')); box(c, -16, -226+b, 32, 24, 5, hx('b9c7d3')); box(c, -46, -206+b, 92, 150, 16, (.86, .95, 1, .95)); box(c, -40, -168+b, 80, 106, 10, hx('7fd6c2')); rr(c, -46, -206+b, 92, 150, 16); c.set_line_width(5); col(c, hx('6f8aa3')); c.stroke(); [line(c, [(26, -160+b+i*22), (42, -160+b+i*22)], 5, NAVY) for i in range(5)]; box(c, -64, -60+b, 128, 18, 8, hx('6f8aa3')); aw = 46; ey = -138+b
    if k == 4: box(c, -64, -190+b, 128, 150, 30, hx('ffc83d')); box(c, -54, -238+b, 108, 56, 14, hx('3f9f5f')); ell(c, 0, -70+b, 25, 25, WHITE); text(c, 'C', 0, -70+b, 38, hx('e8872e'), latin=True)
    if k == 5: box(c, -78, -226+b, 156, 186, 18, hx('b9c7d3')); [ell(c, q*46, yy+b, 19, 15, WHITE) for q in (-1, 0, 1) for yy in (-200, -66)]; ell(c, 0, -134+b, 70, 46, hx('d9e2ea')); aw = 78
    if k == 6: [leaf(c, 26*math.sin(i*1.9)*1.6, -186-(i % 3)*18+b, 40, (i-3)*.28+.05*math.sin(t*4+i), hx(('4fa36a', '6cc48a', '2f8f5a')[i % 3])) for i in range(7)]; poly(c, [(-62, -168+b), (62, -168+b), (40, -40+b), (-40, -40+b)], hx('c98a4b')); line(c, [(-58, -152+b), (58, -152+b)], 9, hx('8a5a3c')); aw = 52; ey = -118+b
    faces and eyes(c, 0, ey, 21, t, look, shock, mood, seed=k, tk=tk); faces and (hand_(c, (-aw, -112+b), hl), hand_(c, (aw, -112+b), hr)); c.restore()
def drop(c, x, y, r, k): c.move_to(x, y-r*1.5); c.curve_to(x+r*.5, y-r*.6, x+r, y-r*.2, x+r, y+r*.3); c.curve_to(x+r, y+r*1.3, x-r, y+r*1.3, x-r, y+r*.3); c.curve_to(x-r, y-r*.2, x-r*.5, y-r*.6, x, y-r*1.5); c.close_path(); col(c, k); c.fill()
def note(c, x, y, s, k): ell(c, x, y, 13*s, 10*s, k, -.3); line(c, [(x+12*s, y-2*s), (x+12*s, y-46*s), (x+30*s, y-36*s)], 6*s, k)
@cached
def bg_ward(c, night):
    a, b = (hx('d9f1f4'), hx('a9dbe0')) if not night else (hx('7f8fc4'), hx('b7a5d6')); grad(c, 0, 0, 0, 1400, [(0, a), (1, b)]); c.paint(); [box(c, x, 0, 44, 1330, 0, (1, 1, 1, .10)) for x in range(20, W, 108)]; box(c, 0, 1010, W, 330, 0, (1, 1, 1, .28)); box(c, 0, 1000, W, 14, 0, (1, 1, 1, .7)); box(c, 0, 1318, W, 22, 0, WHITE)
    grad(c, 0, 1340, 0, 1920, [(0, hx('cddbe2')), (1, hx('93a9b6'))]); c.rectangle(0, 1340, W, 580); c.fill(); [line(c, [(540+(x-540)*.8, 1340), (540+(x-540)*2.2, 1920)], 3, (1, 1, 1, .5)) for x in range(-300, 1500, 160)]; [line(c, [(0, y), (W, y)], 3, (1, 1, 1, .5)) for y in (1400, 1500, 1640, 1820)]
def bed(c, x, y, w, k='6fb3c4'):
    [line(c, [(x+q*(w/2-30), y+40), (x+q*(w/2-30), y+250)], 18, hx('8fa6b5')) for q in (-1, 1)]; [ell(c, x+q*(w/2-30), y+262, 20, 20, NAVY) for q in (-1, 1)]; box(c, x-w/2, y+60, w, 34, 12, hx('b4c6d1')); box(c, x-w/2+6, y, w-12, 74, 26, WHITE); box(c, x-w/2+6, y+22, w-12, 74, 18, hx(k))
# ---------------------------------------------------------------- A: the secret behind his back
def scA(c, t):
    no = sent(1)[-1]; q1 = T[1]-.05; lie = clamp((t-no)/.1); sx, sy = shake(t, no+.03, 24, .7); lean = eio((t-q1)/.3)*(1-.5*lie); c.save(); zoom(c, 1.02+.006*t+.02*eo((t-no)/.3)*lie, 540, 900, dx=sx, dy=sy); put(c, bg_ward(False))
    # heart monitor: calm, until he answers
    x, y = MX(300), 566; line(c, [(x, y), (x, 1180)], 16, hx('9fb3bf')); shadow_box(c, x-205, y-104, 410, 208, 26, 12); box(c, x-205, y-104, 410, 208, 26, hx('e9eff4')); box(c, x-184, y-86, 368, 172, 14, NAVY if not lie or int(t*9) % 2 else hx('7a1f2b')); wire = bez((x+DX(60), y+100), (x+DX(200), y+230), (MX(410), 985)); line(c, wire, 7, RED)
    if lie: pts = [(x-172+i*11.5, y+(66*math.sin(i*2.3+t*31)*(.5+.5*math.sin(i*.9+t*17)))) for i in range(31)]; line(c, pts, 9, hx('ff6b5e')); burst(c, x, y, 245, 275+14*math.sin(t*30), 12, 11, RED, t)
    else: ecg(c, x-168, y+8, 336, 88, t, hx('5ff0a0'), 8)
    bed(c, MX(310), 1190, 640); box(c, MX(8)-26, 960, 52, 420, 22, hx('8fb8c6'))
    # the jar, which only we can see
    jx = MX(172); glow(c, jx, 1070, 270, hx('ffe27a'), .75); burst(c, jx, 1065, 165, 192+10*math.sin(t*7), 14, 8, (1, .82, .25, .9), t*.5); sq = .35+.2*math.sin(t*9) if not lie else .7; jar(c, jx, 1200, 1.02, t, -.3, (DX(.8), -.1), .35+.5*lie, sq=sq*.5, hands=((-30, -92), (112, -60)) if not lie else ((-112, -250), (112, -250)))
    dx = MX(420); person(c, 'father', dx+DX(-10*lean), 1185, .95, t, -.5 if lie else .5, .9*lie*clamp((no+.7-t)/.2), sit=True, hands=HANDS((-250, -222+8*math.sin(t*9)), (92, -40) if not lie else (150, -330)), look=(DX(.9 if not lie else -.2), -.5 if t < q1 else 0), shock=.25+.7*lie, seed=2, tilt=DX(-.07*lean+.03*math.sin(t*22)*lie))
    if t < q1: [note(c, dx+DX(100+90*v), 760-150*v, 1.1, (.08, .14, .23, 1-v)) for v in [((t*.9+i*.5) % 1) for i in range(2)]]   # innocent whistling
    for i in range(3+3*int(lie)): v = (t*1.2+i*.29) % 1; ell(c, dx+DX((-1)**i*(88+44*v)), 720-20*v+100*v*v, 9, 14, (.35, .72, .95, 1-v))
    gx = MX(852-48*lean); person(c, 'surgeon', gx, 1165, .97, t, -.2 if lie else .2, .7*abs(math.sin(t*11))*(q1 < t < no), hands=HANDS((-84, -140), (118, -30)), look=(DX(-.9), .15), seed=6, tilt=DX(-.10*lean-.05*lie)); c.save(); c.translate(gx+DX(-62), 1015); c.rotate(DX(-.1)); box(c, -78, -104, 156, 208, 14, hx('c98a4b')); box(c, -64, -86, 128, 180, 6, WHITE); box(c, -34, -116, 68, 28, 8, hx('8fa6b5')); [box(c, -48, -58+i*30, (96, 74, 90, 60, 82)[i], 10, 5, hx('b4c0cb')) for i in range(5)]; c.restore(); ell(c, gx+DX(-84*.97), 1035, 28, 27, WHO['surgeon']['skin'])
    q = back((t-q1)/.28)*(1-clamp((t-no+.02)/.14)*.0); q > 0 and bubble(c, MX(752), 566, S['any'], hx('2f7f8c'), q, 58, (DX(64), 122), maxw=400, rot=DX(.03)); q = back((t-no)/.2); q > 0 and bubble(c, MX(612), 716, S['no'], RED, q*(1.02+.07*math.sin(t*16)), 66, (DX(-104), 74), maxw=170, rot=DX(-.08))
    if t < q1: ay = 800+16*math.sin(t*8); poly(c, [(jx-22, ay-92), (jx+22, ay-92), (jx+22, ay), (jx+56, ay), (jx, ay+66), (jx-56, ay), (jx-22, ay)], hx('ffb52e'))
    c.restore(); shadow_box(c, 60, 156, 960, 266, 40, 14); box(c, 60, 156, 960, 266, 40, WHITE); text(c, S['h1'], 540, 228, 82, NAVY, maxw=880); q = 1+.03*math.sin(t*8); w = min(twidth(S['h2'], 86), 830)+70; c.save(); c.translate(540, 346); c.scale(q, q); box(c, -w/2, -59, w, 118, 26, RED); text(c, S['h2'], 0, 0, 86, WHITE, maxw=810); c.restore(); ill(c)
# ---------------------------------------------------------------- B: a cousin with a coat full of jars
@cached
def bg_alley(c):
    grad(c, 0, 0, 0, 1300, [(0, hx('1a1b46')), (.7, hx('4b3a7c')), (1, hx('8a5a8f'))]); c.paint(); glow(c, 820, 330, 320, hx('fff2c0'), .6); ell(c, 820, 330, 92, 92, hx('fff2c0')); [ell(c, 820+dx, 330+dy, r, r, hx('ecdba0')) for dx, dy, r in ((-30, -20, 18), (28, 24, 24), (20, -40, 10))]; [ell(c, (i*211) % W, 60+(i*97) % 620, 3+i % 3, 3+i % 3, (1, 1, 1, .8)) for i in range(34)]
    for x, w, h, k in ((-20, 260, 640, '2c2a5c'), (240, 190, 480, '3a3470'), (430, 240, 560, '2f2d62'), (670, 180, 420, '3a3470'), (850, 260, 600, '2c2a5c')):
        box(c, x, 1300-h, w, h+20, 6, hx(k)); [box(c, x+26+i*62, 1300-h+34+j*88, 36, 50, 5, hx('ffd98a') if (i*3+j*5+x) % 4 == 0 else (1, 1, 1, .07)) for i in range(int((w-30)//62)) for j in range(int(h//88))]
    box(c, 0, 1090, W, 230, 0, hx('6b4a72')); [box(c, x+(34 if (y//46) % 2 else 0), y, 80, 38, 5, (1, 1, 1, .07)) for y in range(1104, 1300, 46) for x in range(-50, W, 90)]; box(c, 0, 1078, W, 24, 6, hx('8d6590')); grad(c, 0, 1300, 0, H, [(0, hx('5a4a78')), (1, hx('2c2550'))]); c.rectangle(0, 1300, W, 620); c.fill()
def scB(c, t):
    a = SCS['B']; u = t-a; m = sent(2)[1]; fly = clamp((t-m+.42)/.42); o = back((u-.28)/.38, 1.3) if u > .28 else 0; o = max(o, .02); got = fly >= 1; c.save(); zoom(c, 1.03+.025*u, 480, 1000); put(c, bg_alley())
    if t > m: c.save(); c.new_path(); c.rectangle(-60, -60, W+120, 1390); c.clip(); rays(c, 796, 1030, t*3, hx('ffe27a'), .26, 12); c.restore(); glow(c, 796, 1030, 330, hx('ffe27a'), .8)
    # street lamp
    line(c, [(610, 1330), (610, 600), (540, 560)], 18, NAVY); poly(c, [(490, 560), (590, 560), (610, 610), (470, 610)], NAVY); poly(c, [(470, 612), (610, 612), (980, 1480), (60, 1480)], (1, .92, .6, .20)); ell(c, 540, 1480, 470, 90, (1, .92, .6, .22)); ell(c, 540, 612, 60, 16, hx('fff6cf'))
    cx, cy, s = 365, 1240, 1.04
    for q in (-1, 1):   # the coat opens like a shop window
        P = [(cx+q*70*s, cy-292*s), (cx+q*(100+215*o)*s, cy-262*s), (cx+q*(108+240*o)*s, cy+150*s), (cx+q*54*s, cy+200*s)]; poly(c, P, hx('e8b04a')); c.save(); c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.close_path(); c.clip(); [box(c, cx+q*(80+j*34)*s-7, cy-300, 12, 560, 0, (1, 1, 1, .14)) for j in range(9)]
        if o > .3:
            for i in range(6):
                ix, iy = cx+q*(130+(i % 2)*96*o)*s, cy-215+(i//2)*128; r_ = .08*math.sin(t*9+i); (jar(c, ix, iy+76, .36, t+i, .7, legs=False, rot=r_, arms=False) if (i+(q > 0)) % 3 else med(c, 6, ix, iy+80, .38, t, rot=r_, legs=False, faces=False)); box(c, ix-34, iy+58, 68, 26, 6, hx('b98326'))
        c.restore(); line(c, P[:3], 20, hx('5d4a86')); line(c, [P[2], P[3]], 20, hx('5d4a86')); o > .8 and [line(c, bez((cx+q*(150+k*60), 905-14*k), (cx+q*(158+k*60), 890-14*k), (cx+q*(150+k*60), 875-14*k-6*math.sin(t*9)), 6), 5, (1, .9, .5, .8)) for k in range(3)]
    person(c, 'cousin', cx, cy, s, t, .9, .7*abs(math.sin(t*9))*(u > .3), hands=((-100-215*o, -250), (100+215*o, -250)) if o > .1 else ((-40, -170), (40, -170)), look=(.8, 0), seed=1, tilt=.06*math.sin(t*3)); hx_, hy = headpos(cx, cy, s, t, 1); [box(c, hx_+q*40*s-37, hy-32*s, 74, 50, 18, hx('10131f')) for q in (-1, 1)]; line(c, [(hx_-84*s, hy-16*s), (hx_+84*s, hy-16*s)], 9, hx('10131f')); [line(c, [(hx_+q*40-16, hy-20), (hx_+q*40+2, hy-2)], 6, (1, 1, 1, .55)) for q in (-1, 1)]
    ell(c, hx_, hy-84*s, 160, 28, hx('2a2340')); c.move_to(hx_-92, hy-88*s); c.curve_to(hx_-98, hy-196*s, hx_-40, hy-186*s, hx_, hy-168*s); c.curve_to(hx_+40, hy-186*s, hx_+98, hy-196*s, hx_+92, hy-88*s); c.close_path(); col(c, hx('3a3058')); c.fill(); box(c, hx_-93, hy-118*s, 186, 26, 6, RED)
    dx = 838; person(c, 'father', dx, 1250, .93, t, .9 if got else .2, .3+.4*got*abs(math.sin(t*7)), hands=((-112, -112), (24, -100)) if fly > .2 else ((-70, -210), (70, -210)), look=(-.8 if not got else -.4, .1 if not got else .7), seed=2, shock=.2*(1-got))
    if fly > 0:
        x, y = lerp(560, dx-42, fly), lerp(980, 1168, fly)-250*math.sin(fly*math.pi)
        jar(c, x, y, .74+.12*math.sin(clamp((t-m)/.3)*math.pi), t, 1, (0, 0) if got else (.6, 0), 0, rot=6.283*fly*(not got), hands=((-116, -200), (116, -200)) if got else None, tk=.7*got*abs(math.sin(t*9))); got and [leaf(c, dx-42+math.cos(i*1.05+t*1.8)*(190+20*math.sin(t*3+i)), 1070+math.sin(i*1.05+t*1.8)*170, 24, t*3+i, hx(('6cc48a', '4fa36a')[i % 2])) for i in range(6)]
    c.restore(); ill(c, (1, 1, 1, .85))
# ---------------------------------------------------------------- C: three very bad hiding places
def socks(c, t):
    grad(c, 0, 0, 0, 1330, [(0, hx('ffdcae')), (1, hx('f7b98a'))]); c.rectangle(0, 0, W, 1340); c.fill(); grad(c, 0, 1320, 0, H, [(0, hx('b9774d')), (1, hx('8a5236'))]); c.rectangle(0, 1320, W, 600); c.fill(); [line(c, [(0, y), (W, y)], 5, (0, 0, 0, .10)) for y in (1420, 1540, 1690, 1860)]
    box(c, -30, -90, W+60, 660, 50, hx('3f8f9f')); [box(c, x, -90, 70, 660, 0, (1, 1, 1, .20)) for x in range(20, W, 180)]; [poly(c, [(x, 566), (x+44, 566), (x+22, 612+8*math.sin(t*4+x))], hx('ffd23f')) for x in range(-10, W, 48)]
    hop = 16*abs(math.sin(t*8))
    for x, big in ((320, 0), (735, 1)):
        y = hop*big; k = hx('4a4f5e'); box(c, x-104, 480-y, 208, 470, 30, k); box(c, x-112, 910-y, 224, 46, 16, shade(k, .8))
        c.save(); c.translate(x, 1290-y); W_ = 74 if not big else 74
        sock = lambda: (c.new_path(), c.move_to(-W_, -350), c.line_to(-W_, -80), c.curve_to(-W_-10, -10, -W_+10, 26, 0, 26), c.line_to(170, 26), c.curve_to(232, 26, 232, -70, 160, -78), c.curve_to(110, -84, W_, -100, W_, -140), c.line_to(W_, -350), c.close_path())
        if big: jar(c, 98, -40, 1.42, t, -.2, (math.sin(t*3), .2), .3, legs=False, arms=False, face=False)
        def fill():
            c.save(); c.clip(); c.rectangle(-300, -420, 700, 500); col(c, hx('f4f1ea')); c.fill(); [box(c, -300, -360+i*62, 700, 32, 0, RED if i % 2 else hx('2f7f8c')) for i in range(8)]; c.restore()
        sock(); fill()
        if big: c.new_path(); c.move_to(-W_, -340); c.curve_to(120, -350, 262, -330, 262+6*math.sin(t*9), -190); c.curve_to(262, -40, 190, 10, 60, 20); c.line_to(-60, 10); c.close_path(); fill(); [ell(c, 98+q*50, -196, 54, 54, hx('2a2030')) for q in (-1, 1)]; eyes(c, 98, -196, 43, t, (math.sin(t*3.1), .1), .35, -.4, mouth=False, brow=False); box(c, -W_-6, -362, 160, 44, 18, hx('f4f1ea'))
        else: box(c, -W_-6, -362, 2*W_+12, 44, 18, hx('f4f1ea'))
        box(c, -96, 14, 330, 44, 22, hx('8a5a3c')); c.move_to(20, 20); c.curve_to(40, -110, 190, -110, 226, 20); c.close_path(); col(c, hx('a56b33')); c.fill(); c.restore()
    for i in range(5): v = (t*1.4+i*.2) % 1; ell(c, 960+20*i-30*v, 1000-60*i+90*v, 10, 15, (.35, .72, .95, 1-v))
def pillow(c, t):
    put(c, bg_ward(True)); ell(c, 830, 560, 82, 82, hx('fff2c0')); ell(c, 862, 540, 72, 72, hx('8e94c6')); person(c, 'surgeon', 770, 1075, .92, t, -.1, 0, hands=((-60, -205), (60, -60)), look=(-.95, .2), seed=6, legs=False, tilt=-.12)
    bed(c, 540, 1190, 1000, '5b8fc4'); box(c, 10, 940, 50, 440, 22, hx('8fb8c6')); wob = 8*math.sin(t*7); jar(c, 235, 1200, .98, t, -.4, (.7*math.sin(t*2.6), -.6), .5, hands=((-96, -236), (96, -236)))
    c.save(); c.translate(235, 958+wob*.4); c.rotate(.05*math.sin(t*7)); c.move_to(-190, 40); c.curve_to(-230, -10, -190, -64, -120, -58); c.curve_to(-40, -78, 60, -78, 130, -58); c.curve_to(214, -60, 226, 0, 186, 46); c.curve_to(120, 20, -110, 20, -190, 40); c.close_path(); col(c, WHITE); c.fill(); line(c, bez((-150, -20), (0, -44), (160, -18)), 6, hx('d5e0ec')); c.restore()
    c.save(); c.translate(640, 1130); c.rotate(-1.13+.02*math.sin(t*5)); person(c, 'father', 0, 0, .98, t, .8, 0, hands=((-60, -150), (60, -150)), look=(0, -.8 if (t*1.2) % 2 < 1 else .2), seed=2, legs=False, tilt=.2, shock=.2); c.restore()
    c.move_to(520, 1204); c.curve_to(520, 1020, 620, 990, 720, 1030); c.curve_to(820, 1070, 930, 1040, 985, 1010); c.curve_to(1040, 1010, 1046, 1080, 1034, 1204); c.close_path(); col(c, hx('5b8fc4')); c.fill(); [line(c, bez((560+i*110, 1190), (590+i*110, 1110), (640+i*96, 1056)), 7, (1, 1, 1, .25)) for i in range(4)]
    [note(c, 420+110*v, 720-150*v, 1.2, (1, 1, 1, 1-v)) for v in [((t*.9+i*.5) % 1) for i in range(2)]]
def flowers(c, t):
    grad(c, 0, 0, 0, 1400, [(0, hx('fff0c9')), (1, hx('ffd0b0'))]); c.rectangle(0, 0, W, H); c.fill(); [box(c, x, 0, 60, 1400, 0, (1, 1, 1, .22)) for x in range(0, W, 120)]
    person(c, 'father', 150, 1300, .96, t, -.6, .2, hands=((-90, -40), (40, -345)), look=(.9, -.2), seed=2, shock=.75, legs=False); person(c, 'surgeon', 945-26*abs(math.sin(t*2.4)), 1330, 1.08, t, .5, 0, hands=((-96, -160), (90, -40)), look=(-.95, 0), seed=6, legs=False, tilt=-.17)
    X, Y = 520, 1250; hs = [(300, 760, 'e23d38'), (415, 610, 'f29bc0'), (640, 600, 'ffd23f'), (735, 770, '8f6fe0'), (330, 930, 'ff9a4f'), (712, 950, 'f29bc0')]
    for i, (x, y, k) in enumerate(hs): x += 10*math.sin(t*2.4+i); line(c, bez((X+(i-2.5)*14, Y-230), ((X+x)/2, y+160), (x, y)), 13, hx('4fa36a')); leaf(c, (X+x)/2+8, (Y-230+y)/2+50, 28, (x-X)*.004, hx('6cc48a')); [ell(c, x+46*math.cos(z+t*.3), y+46*math.sin(z+t*.3), 33, 25, hx(k), z+t*.3) for z in np.linspace(0, 6.283, 8)[:-1]]; ell(c, x, y, 28, 28, hx('ffe27a') if k != 'ffd23f' else hx('c9824f'))
    jy = 1020+6*math.sin(t*3); [ell(c, X+math.cos(z+.1*math.sin(t*2))*176, jy-150+math.sin(z+.1*math.sin(t*2))*176, 74, 50, hx('ffffff' if i % 2 else 'ffe0ee'), z+.1*math.sin(t*2)) for i, z in enumerate(np.linspace(0, 6.283, 13)[:-1])]; jar(c, X, jy, 1.12, t, 1, (.95 if (t*1.3) % 2 < 1.2 else 0, 0), .15, legs=False, hands=((-150, -190), (150, -190)))
    c.move_to(X-120, Y-270); c.curve_to(X-170, Y-120, X-150, Y-20, X-90, Y+10); c.line_to(X+90, Y+10); c.curve_to(X+150, Y-20, X+170, Y-120, X+120, Y-270); c.close_path(); col(c, hx('2f7f8c')); c.fill(); box(c, X-134, Y-292, 268, 40, 18, hx('3a94a2')); [ell(c, X+q*60, Y-130, 30, 30, hx('ffd23f')) for q in (-1, 0, 1)]; [ell(c, X+q*60, Y-130, 14, 14, hx('2f7f8c')) for q in (-1, 0, 1)]
    box(c, -20, 1250, W+40, 60, 18, hx('a8643f')); box(c, -20, 1310, W+40, 640, 0, hx('8a4f2f')); [line(c, [(x, 1330), (x, H)], 5, (0, 0, 0, .12)) for x in range(60, W, 160)]
    bx, by = X+170*math.cos(t*3.2), 800+60*math.sin(t*6.4); d = 1 if math.sin(t*3.2) < 0 else -1; c.save(); c.translate(bx, by); c.scale(d, 1); [ell(c, -6+q*16, -24, 14, 24*abs(math.sin(t*40+q))+5, (1, 1, 1, .8)) for q in (0, 1)]; ell(c, 0, 0, 30, 20, hx('ffc83d')); [box(c, -12+i*14, -18, 7, 36, 3, NAVY) for i in range(2)]; ell(c, 22, -5, 5, 5, NAVY); c.restore()
def scC(c, t):
    ss = sent(3)[-3:]; cam = sum(eio((t-x+.17)/.26) for x in ss[1:]); shs = [shake(t, x+.02, 14, .25) for x in ss[1:]]; v = sum(0 < (t-x+.17)/.26 < 1 for x in ss[1:])
    for k, fn in enumerate((socks, pillow, flowers)):
        x = (k-cam)*W*QS
        if abs(x) < W: c.save(); c.translate(x+sum(q[0] for q in shs), sum(q[1] for q in shs)); c.rectangle(-1, 0, W+2, H); c.clip(); zoom(c, 1.04, 540, 1000); fn(c, t); c.restore()
    if v: [line(c, [((i*331+t*4000) % 1500-300, 200+i*115), ((i*331+t*4000) % 1500, 200+i*115)], 10, (1, 1, 1, .5)) for i in range(14)]
    n = int(cam+.5); x = 540; [ell(c, x+(i-1)*DX(92), 246, 34, 34, RED if i == n else (1, 1, 1, .85)) or text(c, num(i+1), x+(i-1)*DX(92), 246, 40, WHITE if i == n else NAVY) for i in range(3)]; ill(c, (1, 1, 1, .9))
# ---------------------------------------------------------------- D: in his mind the jar is an angel
def scD(c, t):
    u = t-SCS['D']; grad(c, 0, 0, 0, H, [(0, hx('8f7fe0')), (.6, hx('f2a7d8')), (1, hx('ffc9a8'))]); c.paint(); rays(c, 540, 700, t, WHITE, .14); dust(c, t, 22, WHITE, .8); e = back((u-.05)/.4, 1.2); c.save(); c.translate(540, 680); c.scale(e, e); c.translate(-540, -680)
    for i, k in enumerate(('e23d38', 'ff9a4f', 'ffd23f', '5cc7a0', '4f9fe0', '8f6fe0')): c.new_path(); c.arc(540, 860, 430-i*30, math.pi, 2*math.pi); c.set_line_width(31); col(c, (*hx(k)[:3], .75)); c.stroke()
    [cloud(c, x, y+8*math.sin(t*2+x), s) for x, y, s in ((170, 880, 1.7), (900, 880, 1.7), (420, 930, 1.6), (680, 930, 1.6))]; fl = 14*math.sin(t*2.6); jar(c, 540, 900+fl, 1.62, t, 1, (0, -.3), 0, hands=((-108, -112), (112, -130)), halo=1, wings=1, tk=.5*abs(math.sin(t*5)))
    hxp, hyp = 540-205, 735+fl; c.save(); c.translate(hxp, hyp); c.rotate(-.12); c.move_to(-60, -100); c.curve_to(-90, 60, -40, 100, 0, 110); c.curve_to(40, 100, 70, 40, 60, -70); c.set_line_width(17); c.set_line_cap(C.LINE_CAP_ROUND); col(c, hx('d9a441')); c.stroke(); line(c, [(-66, -100), (66, -70)], 17, hx('d9a441')); [line(c, [(-44+i*22, -88+i*5), (-32+i*16, 92-abs(i-2)*4)], 4, hx('fff6cf')) for i in range(5)]; c.restore()
    for i in range(4): v = (t*.7+i*.25) % 1; note(c, 330+220*(i % 2)*1.9-90*v*(1 if i % 2 == 0 else -1), 600-180*v, 1.3, (1, 1, 1, 1-v))
    c.restore(); [ell(c, x, y, r*clamp((u-.05*i)*6), r*.8*clamp((u-.05*i)*6), WHITE) for i, (x, y, r) in enumerate(((640, 1130, 20), (672, 1068, 30), (700, 990, 42)))]
    person(c, 'father', 540, 1735, 1.25, t, 1, 0, hands=((-34, -225), (34, -225)), look=(.2, -1), seed=2, tilt=.07*math.sin(t*2.4), legs=False); [(c.save(), c.translate(540+q*(190+20*math.sin(t*3+q)), 1260-50*((t*.8+q*.2) % 1)), c.scale(.9, .9), ell(c, -13, -10, 18, 18, hx('ff6b8f')), ell(c, 13, -10, 18, 18, hx('ff6b8f')), poly(c, [(-29, -4), (29, -4), (0, 32)], hx('ff6b8f')), c.restore()) for q in (-1, 1)]; ill(c, (1, 1, 1, .95), 1810)
# ---------------------------------------------------------------- E: the parrot with the telescope
def scE(c, t):
    a = SCS['E']; u = t-a; m = at(5, .52); z = back((u-.18)/.35, 1.3); sq = clamp((t-m)/.1); sx, sy = shake(t, m, 16, .5); c.save(); zoom(c, 1.02+.03*u, 540, 900, dx=sx, dy=sy); put(c, bg_ward(False)); X, Y = 205, 1225
    for i in range(6): box(c, -30+i*46, 1240, 48, 420, 20, hx('7cc7b5' if i % 2 else '9fdccb'))
    for i in range(6): box(c, 840+i*46, 1240, 48, 420, 20, hx('7cc7b5' if i % 2 else '9fdccb'))
    line(c, [(-40, 1240), (W+40, 1240)], 26, hx('9fb3bf')); [ring(c, x, 1262, 17, 22, 7, hx('6f8aa3')) for x in (-10, 40, 90, 140, 190, 870, 920, 970, 1020, 1070)]; parrot(c, X, Y, 3.0, t, sq*abs(math.sin(t*13)), 1, .8*sq, look=.8)
    ex, ey = X+84, Y-492; L_ = clamp(z, 0, 1.1); lens = (772, 742); A_ = math.atan2(lens[1]-ey, lens[0]-ex); c.save(); c.translate(ex, ey); c.rotate(A_)
    for i, (x0, x1, h) in enumerate(((-14, 92, 56), (76, 168, 76), (152, 262, 98))): x1 = lerp(x0+30, x1, L_); x0 *= max(L_, .2); box(c, x0, -h/2, x1-x0, h, 10, hx(('d9a441', 'e8b84f', 'd9a441')[i])); box(c, x1-18, -h/2-7, 20, h+14, 6, hx('a86a12'))
    c.restore()
    if L_ > .2:   # what he sees
        r = 238*L_; glow(c, *lens, r*1.4, hx('fff2b0'), .6); ell(c, *lens, r+26, r+26, hx('a86a12')); ell(c, *lens, r+10, r+10, hx('ffcf5a')); c.save(); c.new_path(); c.arc(*lens, r, 0, 6.2832); c.clip(); grad(c, 0, 480, 0, 1000, [(0, hx('ffe9c4')), (1, hx('ffc29a'))]); c.paint(); hg = clamp((t-m)/.12); person(c, 'father', lens[0]-76, lens[1]+372, .98, t, -.4 if hg else .9, .3*hg, hands=((-60, -200), (130, -210)), look=(-1, -.1) if hg else (.6, .7), seed=2, shock=hg, legs=False, tilt=-.05*hg); jar(c, lens[0]+100, lens[1]+222, .98, t, -.5 if hg else 1, (-1, -.2) if hg else (-.4, -.4), hg, hands=((-130, -210), (100, -226 if hg else -90))); c.restore(); line(c, bez((lens[0]-190, lens[1]-90), (lens[0]-150, lens[1]-190), (lens[0]-50, lens[1]-225)), 15, (1, 1, 1, .7))
    q = back((t-m)/.22); q > 0 and bubble(c, 470, 330, S['saw'], RED, q*(1.05+.05*math.sin(t*16)), 92, (-86, 176), maxw=660, rot=-.05); sq and [leaf(c, X+math.cos(i*1.3)*(200+190*(t-m)), 900+math.sin(i*1.3)*220+260*(t-m)**2, 22, t*6+i, hx(('2fae66', 'ffd23f', 'e23d38')[i % 3])) for i in range(7)]
    c.restore(); ill(c, y=1740)
# ---------------------------------------------------------------- F: the line-up
def scF(c, t):
    a = SCS['F']; u = t-a; ss = sent(6); m = ss[1]; stop = T[6]+.05; g = clamp((t-m)/.35); c.save(); sx, sy = shake(t, stop+.03, 26, .45); zoom(c, 1.02, 540, 900, dx=sx, dy=sy); grad(c, 0, 0, 0, H, [(0, hx('f7ead2')), (1, hx('e2c9a0'))]); c.paint()
    for i in range(8): y = 1010-i*88; line(c, [(0, y), (W, y)], 5 if i % 2 else 8, (.35, .28, .2, .30)); text(c, num(i*10), 44, y-26, 34, (.35, .28, .2, .6), latin=LATD); text(c, num(i*10), 1036, y-26, 34, (.35, .28, .2, .6), latin=LATD)
    box(c, -20, 1010, W+40, 46, 0, hx('8a5a3c')); box(c, -20, 1050, W+40, 900, 0, hx('b98a63')); xs = [140, 345, 550]
    jx = lerp(935, 770, back(g, 1.2)) if t > m else lerp(860, 935, clamp(u/.22)); jy = 1010-120*math.sin(clamp(g)*math.pi); poly(c, [(jx-60, 340), (jx+60, 340), (jx+190, 1010), (jx-190, 1010)], (1, .97, .7, .55)); ell(c, jx, 1012, 190, 26, (1, .97, .7, .8))
    c.set_dash([18, 14]); rr(c, 676, 740, 190, 262, 30); c.set_line_width(7); col(c, (.35, .28, .2, .5*(1-g))); c.stroke(); c.set_dash([])
    [med(c, k, x, 1010-14*abs(math.sin(t*7+k))*g, 1.12, t, (clamp((jx-x)/400, -1, 1), 0), .5*(t > stop)*(t < m), .8, legs=True, hands=((-108, -96), (110, -150)) if t < m else ((-108, -210), (108, -210))) for x, k in zip(xs, (0, 1, 3))]
    fz = t > stop; jar(c, jx, jy, 1.12, t, -.5 if t < m else .5, (-.9, .5), .95 if t < m else 0, hands=((-112, -262), (112, -262)) if t < m else None, step=1 if not fz else 0); g > .9 and (ell(c, 880, 750, 44, 44, GREEN), tick(c, 880, 750, 20, WHITE, 11))
    if fz and t < m+.1: burst(c, jx, 880, 200, 240+16*math.sin(t*34), 14, 12, RED)
    e = back((u-.0)/.26, 1.5); gy = 1735+(1-e)*900; guide(c, 450, gy, 1.26, t, ((-190, -330+14*math.sin(t*6)) if t > m else (-130, -60), (170, -430)), look=(.7, -.6), mood=.9 if t > m else -.1, palm=True, tilt=.05); c.restore(); header(c, t, a+.05, S['medi']); 
# ---------------------------------------------------------------- G: the jar plays with the controls
def gauge(c, x, y, r, v, t, k, hot):
    ell(c, x, y, r+26, r+26, hx('e9eff4')); ell(c, x, y, r+8, r+8, hx('8fa6b5')); ell(c, x, y, r, r, hx('10243c'))
    for a0, a1, kk in ((.80, 1.20, GREEN), (1.20, 1.55, hx('ffd23f')), (1.55, 2.20, RED)): c.new_path(); c.arc(x, y, r*.78, a0*math.pi, a1*math.pi); c.set_line_width(r*.2); c.set_line_cap(C.LINE_CAP_BUTT); col(c, kk); c.stroke()
    [line(c, [(x+math.cos(z)*r*.60, y+math.sin(z)*r*.60), (x+math.cos(z)*r*.66, y+math.sin(z)*r*.66)], 6, WHITE) for z in np.linspace(.8*math.pi, 2.2*math.pi, 11)]; z = lerp(.86, 2.12, v)*math.pi+.05*math.sin(t*37)*hot; line(c, [(x-math.cos(z)*24, y-math.sin(z)*24), (x+math.cos(z)*r*.74, y+math.sin(z)*r*.74)], 14, WHITE); ell(c, x, y, 25, 25, RED if hot else CYAN)
    if k == 0: drop(c, x, y+r*.56, 33*(1+.12*math.sin(t*9)*hot), hx('ff5a4f'))
    else: [text(c, 'z', x-40+i*40, y+r*.60-i*16+6*math.sin(t*4+i), 46+i*12, hx('9fd8ff'), latin=True) for i in range(3)]
def scG(c, t):
    a = SCS['G']; u = t-a; ss = sent(7); m1, m2 = T[7]+.38, ss[1]+.30; X1, X2 = MX(290), MX(790); h1, h2 = clamp((t-m1-.08)/.1), clamp((t-m2-.08)/.1); grad(c, 0, 0, 0, H, [(0, hx('123449')), (.65, hx('1f6474')), (1, hx('0f3344'))]); c.paint(); sx = sy = 0
    for m in (m1, m2): q = shake(t, m+.05, 18, .4); sx += q[0]; sy += q[1]
    c.save(); zoom(c, 1.02, 540, 900, dx=sx, dy=sy); al = (h1+h2)/2; bl = .5+.5*math.sin(t*14); al and (col(c, (.9, .15, .12, .22*al*bl)), c.paint()); [(box(c, x-46, 178, 92, 56, 26, RED if al and bl > .5 else hx('7a2a30')), al and glow(c, x, 200, 230, RED, .6*al*bl)) for x in (120, 960)]
    val = lambda h, m: .18+.04*math.sin(t*2)+(.70*back((t-m-.08)/.4, 2.2) if t > m+.08 else 0); gauge(c, X1, 500, 215, clamp(val(h1, m1), 0, 1.02), t, 0, h1); gauge(c, X2, 500, 215, clamp(val(h2, m2), 0, 1.02), t, 1, h2); lab(c, X1, 792, S['bleed'], RED if h1 else hx('2f7f8c'), 1+.06*h1*math.sin(t*12), 62, 400); lab(c, X2, 792, S['ana'], RED if h2 else hx('2f7f8c'), 1+.06*h2*math.sin(t*12), 62, 400)
    # the console with two levers
    shadow_box(c, 30, 1108, 1020, 190, 40, 16, .1); box(c, 30, 1108, 1020, 190, 40, hx('c9d6de')); box(c, 30, 1108, 1020, 40, 20, hx('e9eff4')); [ell(c, 90+i*75, 1226, 20, 20, (GREEN, MARI, RED, CYAN)[(i+int(t*7)*(al > 0)) % 4] if (i+int(t*5)) % 3 else hx('8fa6b5')) for i in range(13)]
    jp = eio((t-ss[1]+.12)/.4); jx = lerp(X1+DX(0), X2+DX(-0), jp)-DX(92); jy = 1118-190*math.sin(jp*math.pi)
    for X, h, m in ((X1, h1, m1), (X2, h2, m2)): z = lerp(-.55, .75, eio((t-m)/.16)); p = (X+DX(60)+math.sin(z)*DX(170), 1118-math.cos(z)*170); line(c, [(X+DX(60), 1124), p], 20, hx('6f8aa3')); ell(c, *p, 34, 34, RED); ell(c, p[0]-9, p[1]-10, 9, 9, (1, 1, 1, .7)); ell(c, X+DX(60), 1122, 46, 20, hx('5f7484'))
    act = max(1-abs(t-m1)/.4, 1-abs(t-m2)/.4, 0); jar(c, jx, jy, .92, t, 1, (DX(.7), -.6), 0, hands=HANDS((-112, -200-30*act), (150, -190+60*act)), step=.0, rot=DX(.12*act), tk=.8*act)
    guide(c, MX(330), 1775, 1.14, t, HANDS((-150, -80), (150, -340+14*math.sin(t*5))), look=(DX(.2), -.8 if (t*.9) % 2 < 1 else 0), mood=-.1); person(c, 'surgeon', MX(800), 1770, 1.08, t, -.6, .4*al, hands=((-104, -400), (104, -400)) if al else ((-120, -40), (120, -40)), look=(0, -.9), seed=6, shock=.2+.7*al, legs=False); [ell(c, MX(800)+(-1)**i*(100+60*v), 1290+110*v*v, 9, 14, (.45, .78, .95, 1-v)) for i in range(4) for v in [((t*1.3+i*.25) % 1)] if al]
    c.restore()
# ---------------------------------------------------------------- P: one long list
def rowicon(c, i, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    if i == 0: capsule(c, -8, -6, 38, .6, RED, WHITE); capsule(c, 24, 18, 26, -.5, CYAN, hx('fff1d8')); c.save(); c.restore()
    if i == 1: leaf(c, -12, 2, 34, -.4, hx('3f9f5f')); leaf(c, 20, 6, 28, .6, hx('6cc48a'))
    if i == 2: box(c, -44, -26, 88, 62, 14, NAVY); box(c, -18, -40, 36, 20, 6, NAVY); ell(c, 0, 5, 22, 22, WHITE); ell(c, 0, 5, 14, 14, hx('4f9fe0')); ell(c, 32, -14, 5, 5, hx('ffd23f'))
    if i == 3: [ell(c, 26*math.cos(z), 26*math.sin(z), 17, 14, hx('f29bc0'), z) for z in np.linspace(0, 6.283, 7)[:-1]]; ell(c, 0, 0, 15, 15, hx('ffd23f')); line(c, [(-38, 38), (38, -38)], 10, RED); ring(c, 0, 0, 50, 50, 9, RED)
    c.restore()
def scP(c, t):
    a = SCS['P']; u = t-a; d = SCS['J']-a; put(c, bg_studio()); rays(c, 540, 800, t, CYAN, .09); dust(c, t); roll = eio((u-.22)/min(1.05, d*.5)); top = 700; bot = lerp(top+70, 1420, roll); nw = u-.22; X0, X1 = 190, 890
    guide(c, 540, 958, 1.0, t, ((-262, -252), (262, -252)), look=(0, .8 if (t*1.1) % 2 < 1.1 else 0), mood=1)
    shadow_box(c, X0, top, X1-X0, bot-top, 6, 14); box(c, X0, top, X1-X0, bot-top, 6, hx('fffdf4')); c.save(); c.rectangle(X0, top, X1-X0, bot-top); c.clip()
    for i in range(4):
        y = 822+i*150; e = back((t-at(8, .18)-i*(E[8]-T[8])*.17)/.28); w = clamp((t-at(8, .28)-i*(E[8]-T[8])*.17)/.4); line(c, [(X0+50, y+75), (X1-50, y+75)], 4, hx('e6e2d2')); x = MX(275)
        if e > 0: ell(c, x, y, 44*e, 44*e, RED); text(c, num(i+1), x, y, 54*e+1, WHITE); rowicon(c, i, MX(385), y, .95*e, t); L_ = (330, 280, 350, 240)[i]*w; L_ > 4 and box(c, 455 if not AR else 625-L_, y-22, L_, 16, 8, hx('8fa6bd')); L_ = (230, 330, 200, 300)[i]*clamp(w*2-1); L_ > 4 and box(c, 455 if not AR else 625-L_, y+12, L_, 14, 7, hx('c9d4de'))
    c.restore(); [(box(c, X0-46, y-26, X1-X0+92, 52, 26, hx('c98a4b')), [ell(c, x, y, 34, 34, hx('8a5a3c')) for x in (X0-46, X1+46)]) for y in (top,)]; r = lerp(64, 38, roll); box(c, X0-6, bot-r, X1-X0+12, 2*r, r, hx('f1ead2')); [line(c, [(X0+10, bot-r*.3+k*r*.5), (X1-10, bot-r*.3+k*r*.5)], 4, hx('d9cfae')) for k in range(2)]; [(ell(c, x, bot, 20, r, hx('e2d8b8')), ell(c, x, bot, 9, r*.45, hx('8a5a3c'))) for x in (X0-4, X1+4)]
    hit = clamp((roll-.75)/.25); person(c, 'father', MX(105), 1700, .86, t, .9*(1-hit)-.1, .3*hit, hands=((-90, -390), (90, -390)) if hit > .5 else ((-120, -40), (120, -40)), look=(DX(.9), -.4), seed=2, shock=.7*hit*clamp(1.6-(u-.9)), legs=False); jar(c, MX(980), 1500-40*abs(math.sin(t*7))*(roll >= 1), .95, t, .9, (DX(-.9), -.6), .6*hit*clamp(1.6-(u-.9)), hands=((-112, -220), (112, -220)) if roll > .9 else None)
    header(c, t, a, S['list'])
# ---------------------------------------------------------------- J: circus of medicines
@cached
def bg_tent(c):
    for i in range(16): z0, z1 = [math.pi*(k/16) for k in (i, i+1)]; poly(c, [(540, 120), (540+math.cos(z0)*2200, 120+math.sin(z0)*2200), (540+math.cos(z1)*2200, 120+math.sin(z1)*2200)], hx('d8453f') if i % 2 else hx('ffe9c9'))
    box(c, 0, 0, W, 130, 0, hx('d8453f')); grad(c, 0, 0, 0, H, [(0, (.15, .03, .1, .15)), (.55, (.15, .03, .1, 0)), (1, (.15, .03, .1, .45))]); c.paint(); ell(c, 540, 1560, 780, 330, hx('b9774d')); ell(c, 540, 1540, 720, 290, hx('e2a868')); [ell(c, 540+math.cos(z)*750, 1550+math.sin(z)*305, 26, 17, hx('ffd23f')) for z in np.linspace(0, 6.283, 41)]
def scJ(c, t):
    a = SCS['J']; B = bits(9)[1:]; P = [(MX(285), 705), (MX(795), 705), (MX(285), 1135), (MX(795), 1135)]; k = sum(t >= b-.06 for b in B[:4]); c.save(); put(c, bg_tent())
    tx, ty = P[min(k, 3)]; poly(c, [(540-30, 130), (540+30, 130), (tx+190, ty+20), (tx-190, ty+20)], (1, .97, .75, .30)); ell(c, tx, ty+10, 190, 34, (1, .97, .75, .5))
    ENT = [(0, -900, 0), (900, -200, 6.28), (-700, 300, -6.28), (0, -900, 3.14*4)]
    for i, (x, y) in enumerate(P):
        poly(c, [(x-140, y), (x+140, y), (x+176, y+132), (x-176, y+132)], hx('2f5fb0') if i in (0, 3) else hx('7a3fa0')); [poly(c, [(x-140+j*80, y), (x-100+j*80, y), (x-126+j*101, y+132), (x-176+j*101, y+132)], (1, 1, 1, .16)) for j in range(4)]; ell(c, x, y, 146, 22, hx('ffcf5a')); ell(c, x, y-3, 126, 16, hx('fff1c9')); q = clamp((t-B[i]+.20)/.30); land = clamp((t-B[i]-.20)/.2); lab(c, x, y+76, (S['tab'], S['drop'], S['inh'], S['inj'])[i], NAVY, back((t-B[i]-.02)/.25), 54, 330, pad=24)
        if q > 0: ex, ey, er = ENT[i]; hop = 26*abs(math.sin((t-B[i])*7+i))*(q >= 1); e = 1-(1-q)**2; sq_ = 1-.16*math.sin(clamp((t-B[i]-.18)/.22)*math.pi); c.save(); c.translate(x+(1-e)*ex, y+(1-e)*ey-hop); c.scale(2-sq_, sq_); med(c, i, 0, 0, 1.12, t, (0, .2), 0, 1, step=.35, rot=er*(1-e), hands=((-118, -190+40*math.sin(t*9+i)), (118, -190-40*math.sin(t*9+i))), tk=.6*abs(math.sin(t*8+i))); c.restore(); 0 < t-B[i]-.15 < .4 and burst(c, x, y-110, 170+300*(t-B[i]-.15), 200+420*(t-B[i]-.15), 14, 11, (1, .85, .3, 1-(t-B[i]-.15)/.4), i)
        else: text(c, QM, x, y-110, 150, (1, 1, 1, .55+.25*math.sin(t*6+i)))
    k and confetti(c, t, 1, 26, 340, 1000); g = guide(c, 540, 1812, 1.12, t, HANDS((-150, -90), (195, -330+30*math.sin(t*8))), look=(clamp((tx-540)/300, -1, 1), -.7) if (t*1.0) % 2 < 1.3 else (0, 0), mood=1); hx_, hy = headpos(540, 1812, 1.12, t, 0, talk(t)); ell(c, hx_, hy-106, 128, 24, NAVY); box(c, hx_-82, hy-222, 164, 122, 12, NAVY); box(c, hx_-82, hy-140, 164, 28, 0, RED); h = g[1] if not AR else g[0]; line(c, [h, (h[0]+DX(56), h[1]-96)], 13, hx('3a2620')); ell(c, h[0]+DX(56), h[1]-96, 12, 12, WHITE); c.restore(); header(c, t, a, S['st1'], 1)
# ---------------------------------------------------------------- L: the kitchen cupboard
def scL(c, t):
    a = SCS['L']; u = t-a; B = bits(10)[1:4]; grad(c, 0, 0, 0, 1300, [(0, hx('c9ecdf')), (1, hx('8fd0bd'))]); c.rectangle(0, 0, W, H); c.fill(); [box(c, x+4, y+4, 112, 82, 8, (1, 1, 1, .22 if (x//120+y//90) % 2 else .10)) for x in range(0, W, 120) for y in range(0, 1300, 90)]; op = back((u-.12)/.32, 1.2); rum = 7*math.sin(t*47)*(u < .4 or any(0 <= t-b+.25 < .3 for b in B)); c.save(); c.translate(rum, 0)
    shadow_box(c, 170, 386, 740, 392, 20, 14); box(c, 170, 386, 740, 392, 20, hx('a8643f')); box(c, 196, 410, 688, 344, 8, hx('5b3826')); box(c, 196, 572, 688, 22, 0, hx('a8643f')); [box(c, x, 572-h, w, h, 10, hx(k)) for x, w, h, k in ((216, 58, 110, 'e98f6e'), (284, 58, 84, 'ffcf5a'), (740, 60, 120, '7cc7b5'), (812, 56, 92, '8fb4e8'))]; [ell(c, x, 730, 30, 26, hx(k)) for x, k in ((240, 'd8453f'), (300, 'ff9a4f'), (820, '6cc48a'))]; [box(c, x, 640, 46, 112, 16, hx(k)) for x, k in ((350, '9b7fd0'),)]
    parrot(c, 560, 746, 1.12, t, .8*abs(math.sin(t*12)), 1 if math.sin(t*3) > 0 else -1, 1, look=.5)
    for q in (-1, 1): hw = lerp(346, 120, clamp(op)); hx0 = 540+q*370; x0 = hx0-q*hw if op < .5 else hx0; x_ = min(hx0, hx0-q*hw) if op < .5 else min(hx0, hx0+q*hw); box(c, x_, 386-8*op, hw, 392+16*op, 12, hx('c9824f')); box(c, x_+hw*.14, 420, hw*.72, 324, 8, hx('b56f3f')); ell(c, x_+(hw*.12 if q > 0 else hw*.88), 590, 11, 11, hx('ffcf5a'))
    c.restore()
    for i in range(16):   # the avalanche
        v = (t*.85+i*.0625*1.0+(i*.37)) % 1; x = 230+(i*137) % 640+60*(v-.3)*(1 if i % 2 else -1); y = 720+v*v*620
        if u > .3: (leaf(c, x, y, 24, t*5+i, hx(('4fa36a', '6cc48a', 'c98a4b')[i % 3])) if i % 3 else capsule(c, x, y, 24, t*6+i, (RED, MARI, CYAN)[i//3 % 3], WHITE))
    # Dad with a pot for a helmet, and the presenter
    person(c, 'father', 362, 1345, .98, t, .2, .4, hands=((-150, -300+20*math.sin(t*11)), (120, -330-20*math.sin(t*11))), look=(math.sin(t*5), -.7), seed=2, shock=.55, legs=False, tilt=.05*math.sin(t*8)); hx_, hy = headpos(362, 1345, .98, t, 2, .4); box(c, hx_-104, hy-150, 208, 94, 30, hx('8fa6b5')); box(c, hx_-116, hy-74, 232, 22, 10, hx('b9c7d3')); line(c, [(hx_-110, hy-104), (hx_-206, hy-116)], 21, hx('3a4658'))
    guide(c, 720, 1345, .98, t, ((-120, -60), (150, -320+16*math.sin(t*6))), look=(0, -.8) if (t*.9) % 2 < .8 else (0, 0), mood=1, tilt=.03)
    box(c, -20, 1232, W+40, 54, 16, hx('f6ead2')); box(c, -20, 1282, W+40, 660, 0, hx('d98f5a')); [box(c, 30+i*350, 1420, 320, 470, 18, hx('c97f4b')) for i in range(3)]
    for i, (k, l) in enumerate(((6, 'herb'), (4, 'vit'), (5, 'pain'))):
        x = MX((186, 540, 888)[i]); q = clamp((t-B[i]+.22)/.34); hop = 34*abs(math.sin(clamp((t-B[i]-.12)/.3)*math.pi)); 
        if q > 0: med(c, k, lerp(540, x, q), lerp(700, 1240, q*q)-hop, 1.16, t, (0, 0), 0, 1, rot=6.283*(1-q)*(1 if i % 2 else -1), hands=((-100, -76), (100, -76)), step=0, tk=.5*abs(math.sin(t*7+i))); lab(c, x, 1352, S[l], (GREEN, hx('e8872e'), hx('2f5fb0'))[i], back((t-B[i]-.1)/.25), 54, (262, 240, 300)[i], pad=22); 0 < t-B[i]-.1 < .35 and burst(c, x, 1150, 190, 200+300*(t-B[i]-.1), 12, 10, (1, 1, 1, 1-(t-B[i]-.1)/.35))
    header(c, t, a, S['st2'], 2)
# ---------------------------------------------------------------- M: the photo shoot
def scM(c, t):
    a = SCS['M']; u = t-a; B = bits(11)[1:]; fl = max([0]+[1-(t-b)/.28 for b in B[:4] if 0 <= t-b < .28]); big = eio((t-B[1]+.16)/.26); grad(c, 0, 0, 0, H, [(0, hx('3a1f5c')), (.6, hx('a43f7a')), (1, hx('3a1f5c'))]); c.paint(); [ell(c, (i*197) % W, 380+(i*263) % 900, 14+(i % 4)*9, 14+(i % 4)*9, (1, .8, .95, .10+.08*math.sin(t*3+i))) for i in range(22)]
    for i in range(7): v = (t*1.1+i*.143) % 1; x, y = (60, 1010, 90, 1000, 40, 1030, 120)[i], (520, 640, 860, 930, 1120, 1180, 700)[i]; v < .16 and (glow(c, x, y, 220, WHITE, .9*(1-v/.16)), burst(c, x, y, 16, 110*(1-v/.2), 8, 9, WHITE, i))
    guide(c, 540, 1760, 1.14, t, ((-262, -418), (262, -418)), look=(0, -.9) if (t*.9) % 2 < .9 else (0, 0), mood=1); c.save(); z = 1+.025*fl; zoom(c, z, 540, 800)
    shadow_box(c, 226, 366, 628, 900, 66, 22, .1); box(c, 226, 366, 628, 900, 66, hx('10131f')); rr(c, 250, 396, 580, 746, 38); c.save(); c.clip(); grad(c, 0, 396, 0, 1140, [(0, hx('ffd9e8')), (1, hx('ff9fc4'))]); c.paint(); rays(c, 540, 760, t*2, WHITE, .3, 12)
    pose = int((t-a)*2.6) % 4; pk = (t-a)*2.6 % 1; rt = (.16, -.18, .10, -.08)[pose]; hs = [((-120, -260), (60, -80)), ((-60, -80), (130, -250)), ((-120, -230), (120, -230)), ((-54, -96), (54, -96))][pose]; ell(c, 540, 1092, 250, 44, hx('d8508a')); ell(c, 540, 1080, 230, 36, hx('fff1f7')); jar(c, 540, 1084-26*math.sin(clamp(pk*2.4)*math.pi), 2.15, t, 1, shades=True, hands=hs, rot=rt)
    if big > 0:   # the label fills the screen
        c.save(); c.translate(540, 770+(1-big)*820); box(c, -290, -374, 580, 760, 0, hx('8fbf5e')); box(c, -254, -334, 508, 670, 36, hx('fff6dd')); leaf(c, 0, -236, 62, .5+.1*math.sin(t*4), hx('2f9a58')); ring(c, 0, -236, 82, 82, 8, hx('2f9a58'))
        for i, l in enumerate(('nm', 'ds', 'hw')):
            y = -78+i*156; q = back((t-B[1+i])/.25); w = clamp((t-B[1+i]-.05)/.4); line(c, [(-220, y+72), (220, y+72)], 4, hx('e2d5ad')); text(c, S[l], DX(-216), y-24, 52, NAVY, True, 'r' if AR else 'l', maxw=330); 
            if q > 0: L_ = (250, 190, 220)[i]*w; L_ > 3 and box(c, -216 if not AR else 216-L_, y+22, L_, 18, 9, hx('8fa6bd')); ell(c, DX(188), y, 44*q, 44*q, GREEN); tick(c, DX(188), y, 20*q, WHITE, 11)
            q > 0 and t-B[1+i] < .5 and (rr(c, -240, y-70, 480, 138, 22), c.set_line_width(9), col(c, (*RED[:3], 1-(t-B[1+i])*2)), c.stroke())
        c.restore()
    fl > 0 and (col(c, (1, 1, 1, .95*fl)), c.paint()); c.restore()
    for qx, qy in ((-1, -1), (1, -1), (-1, 1), (1, 1)): x, y = 540+qx*258, 770+qy*342; line(c, [(x-qx*64, y), (x, y), (x, y-qy*64)], 10, WHITE)
    ell(c, 540, 1204, 44, 44, WHITE); ell(c, 540, 1204, 35-8*fl, 35-8*fl, RED); box(c, 480, 378, 120, 10, 5, hx('3a4658')); c.restore()
    for x, k in ((112, 0), (968, 3)):   # paparazzi
        y = 1420-18*abs(math.sin(t*8+k)); med(c, k, x, y, .92, t, (.5 if x < 540 else -.5, -.8), 0, 1, hands=((-46, -176), (46, -176)), step=.5); box(c, x-52, y-206, 104, 70, 14, NAVY); box(c, x-20, y-224, 40, 24, 6, NAVY); ell(c, x, y-170, 25, 25, WHITE); ell(c, x, y-170, 16, 16, hx('4f9fe0'))
    header(c, t, a, S['st3'], 3)
# ---------------------------------------------------------------- N: the sneeze
def scN(c, t):
    a = SCS['N']; u = t-a; B = bits(12); s1 = max(B[1]+.12, a+.75); b2 = B[2] if len(B) > 2 else at(12, .6); b2 = max(b2, s1+.45); w = clamp((u-.05)/(s1-a-.1)); bl = clamp((t-s1)/.05)*clamp(1-(t-s1-.55)/.25); sx, sy = shake(t, s1, 40, .7); c.save(); zoom(c, 1.02+.05*w*(t < s1), 440, 900, dx=sx, dy=sy); grad(c, 0, 0, 0, 1400, [(0, hx('bfe8ff')), (1, hx('eafbe6'))]); c.rectangle(-60, -60, W+120, H+120); c.fill(); [cloud(c, (x+t*30) % 1300-100, y, s) for x, y, s in ((100, 470, .9), (760, 400, .8))]
    ell(c, 200, 1420, 700, 230, hx('8fd3a0')); ell(c, 900, 1440, 700, 230, hx('7cc890')); box(c, -60, 1440, W+120, 560, 0, hx('63b67c')); [(line(c, [(x, y), (x+8*math.sin(t*3+x)+60*bl, y-70)], 8, hx('3f8f5a')), [ell(c, x+8*math.sin(t*3+x)+60*bl+17*math.cos(z), y-74+17*math.sin(z), 12, 10, hx(k)) for z in np.linspace(0, 6.283, 6)[:-1]], ell(c, x+8*math.sin(t*3+x)+60*bl, y-74, 9, 9, hx('ffd23f'))) for x, y, k in ((60, 1470, 'f29bc0'), (520, 1500, 'ffffff'), (640, 1452, 'e23d38'), (1010, 1500, 'ffffff'), (170, 1610, 'ffffff'), (900, 1640, 'f29bc0'), (420, 1650, 'e23d38'))]
    done = t >= s1; X, Y, s = 300, 1290, 1.12; til = lerp(0, -.30, eio(w)) if not done else lerp(.34, .02, eio((t-s1-.35)/.4)); fx, fy = X+128, Y-392
    person(c, 'father', X, Y, s, t, -.3, lerp(.1, .9, w) if not done else .95*bl, hands=((-120, -40), (118, -205)) if not done else ((-130, -90), (130, -110)), look=(.9, -.2 if not done else .4), seed=2, shock=.3+.6*w if not done else .3, tilt=til)
    if done: hx_, hy = headpos(X, Y, s, t, 2); [ell(c, hx_+q[0]*s, hy+q[1]*s, 12, 11, (.92, .25, .25, .8*clamp((t-s1-.4)*4))) for q in ((-66, 34), (-52, 56), (68, 30), (54, 54), (-30, -68), (30, -64), (2, -80), (26, 92))]
    if not done:   # the flower comes closer
        px, py = lerp(X+330, X+150, eo(w)), Y-330; line(c, bez((px+10, py+10), (px+60, py+110), (X+118*s+10, Y-205*s)), 13, hx('3f8f5a')); [ell(c, px+50*math.cos(z+t), py+50*math.sin(z+t), 38, 28, hx('f29bc0'), z+t) for z in np.linspace(0, 6.283, 8)[:-1]]; ell(c, px, py, 32, 32, hx('ffd23f')); [ell(c, lerp(px, X+30, v)+14*math.sin(t*8+i), py-60*v+20*math.sin(i*2.1), 6, 6, (1, .82, .2, 1-v)) for i in range(12) for v in [((t*1.5+i*.083) % 1)]]
    # guide behind her umbrella
    op = clamp((t-s1+.16)/.14); gx = 912+60*bl; gsy = 1300; guide(c, gx, gsy, 1.0, t, ((-104, -250), (70, -230)) if op else ((-120, -60), (150, -330)), look=(-.6, 0) if op and bl else (0, 0), mood=.9 if not bl else .1, tilt=.10*bl, legs=True); c.save(); c.translate(gx-176-10*math.sin(t*50)*bl, gsy-262); c.rotate(-math.pi/2+.05*math.sin(t*30)*bl); umbrella(c, 0, 0, 262, hx('e8872e'), max(op, .1), None, 120); c.restore(); ell(c, gx-104, gsy-250, 30, 29, WHO['guide']['skin'])
    if bl > 0: mx, my = X+90, Y-362*s; [line(c, [(lerp(mx, 640, v), lerp(my, gsy-262+(i-6)*46, v)), (lerp(mx, 640, min(1, v+.16)), lerp(my, gsy-262+(i-6)*46, min(1, v+.16)))], 12, (1, 1, 1, .95*bl)) for i in range(13) for v in [((t*3.4+i*.21) % 1)]]; [ell(c, lerp(mx, 700, v), lerp(my, gsy-262+130*math.sin(i*2.3), v), 9+i % 5*2, 9+i % 5*2, (.55, .82, 1, .9*bl)) for i in range(16) for v in [((t*2.8+i*.37) % 1)]]
    if done and t < s1+1.2: v = t-s1; [leaf(c, 480+v*(700+i*60), 860-240*math.sin(v*2+i)+90*i % 400, 26, t*9+i, hx('f29bc0')) for i in range(7)]
    c.restore(); q = back((t-s1)/.16, 2.6)*(1-clamp((t-b2+.12)/.14)); 
    if q > 0: c.save(); c.translate(540, 560); c.rotate(-.07+.03*math.sin(t*40)*bl); c.scale(q, q); c.move_to(470, 0); [c.line_to((470 if i % 2 == 0 else 370)*math.cos(z), (190 if i % 2 == 0 else 128)*math.sin(z)) for i, z in enumerate(np.linspace(0, 6.283, 29))]; c.close_path(); col(c, hx('ffd23f')); c.fill(); text(c, S['ach'], 0, 0, 132, RED, maxw=640, stroke=8, sk=WHITE); c.restore()
    for i in range(3):   # what goes on the list
        e = back((t-b2-.10*i)/.26); x = MX(250+290*i)
        if e > 0: ell(c, x, 520, 122*e, 122*e, WHITE); c.save(); c.translate(x, 520); c.scale(e, e); (rowicon(c, 0, 0, 0, 1.5, t) if i == 0 else [ell(c, 46*math.cos(z), 46*math.sin(z), 32, 25, hx('f29bc0'), z) for z in np.linspace(0, 6.283, 7)[:-1]] and ell(c, 0, 0, 27, 27, hx('ffd23f')) if i == 1 else (ell(c, -24, 14, 40, 34, hx('d9a05a'), .5), ell(c, 24, -16, 34, 29, hx('d9a05a'), .5), [ell(c, -30+j*17, 18-j*12, 4, 4, hx('a8703a')) for j in range(4)])); ring(c, 0, 0, 104, 104, 15, RED); line(c, [(-72, 72), (72, -72)], 15, RED); c.restore()
    header(c, t, a, S['st4'], 4)
# ---------------------------------------------------------------- O: two buttons he must not press
def scO(c, t):
    a = SCS['O']; u = t-a; ss = sent(13); m = ss[-1]; ct = a+.42; up = eio((t-m+.05)/.4); X1, X2 = MX(225), MX(855); grad(c, 0, 0, 0, H, [(0, hx('ffcf6b')), (.6, hx('ff8f5a')), (1, hx('b8436a'))]); c.paint(); rays(c, 540, 760, t, WHITE, .16); sx, sy = shake(t, ct, 14, .35); s2 = shake(t, m+.22, 18, .3); c.save(); c.translate(sx+s2[0], sy+s2[1])
    shadow_box(c, 40, 1090, 1000, 420, 50, 18, .1); box(c, 40, 1090, 1000, 420, 50, hx('3a4658')); box(c, 40, 1090, 1000, 54, 26, hx('5f7484')); [poly(c, [(40+i*80, 1144), (80+i*80, 1144), (60+i*80, 1172), (20+i*80 if i else 40, 1172)], hx('ffd23f')) for i in range(12)]
    for x, k, l in ((X1, RED, 'stop'), (X2, GREEN, 'start')):
        pr = 0; ell(c, x, 1096, 172, 44, hx('22304a')); ell(c, x, 1084, 152, 38, hx('8fa6b5')); c.move_to(x-132, 1080); c.curve_to(x-132, 930, x+132, 930, x+132, 1080); c.curve_to(x+90, 1108, x-90, 1108, x-132, 1080); c.close_path(); col(c, k); c.fill(); ell(c, x-44, 1006, 34, 16, (1, 1, 1, .5), -.4); glow(c, x, 1010, 230, k, .35+.2*math.sin(t*9)); lab(c, x, 1238, S[l], k, 1+.03*math.sin(t*7), 66, 310, pad=22)
        g = clamp((t-m-.02)/.2); 
        if g > 0: gy = lerp(-400, 1092, g*g); c.move_to(x-166, gy); c.line_to(x-166, gy-110); c.curve_to(x-166, gy-262, x+166, gy-262, x+166, gy-110); c.line_to(x+166, gy); c.close_path(); pth = c.copy_path(); col(c, (.85, .96, 1, .42)); c.fill(); c.append_path(pth); c.set_line_width(10); col(c, (1, 1, 1, .9)); c.stroke(); ell(c, x, gy-236, 22, 18, WHITE); line(c, bez((x-128, gy-60), (x-130, gy-150), (x-70, gy-190)), 12, (1, 1, 1, .8))
    # Dad dives, the parrot holds him
    if up < 1:
        d = eo(u/.42); sp = 26*math.sin((t-ct)*13)*math.exp(-(t-ct)*1.6)*(t > ct); hx_, hy = lerp(1250, 690, d), lerp(420, 780, d)+sp+8*math.sin(t*9)-1300*up*up; px, py = hx_+10, hy-250-10*math.sin(t*18); X = lambda x: MX(x)
        t > ct and line(c, [(X(px-8), py+4), (X(hx_), hy-60)], 11, hx('8a5a3c')); c.save(); c.translate(X(hx_), hy); c.rotate(DX(-1.86+.05*math.sin(t*7))); gr = 14*math.sin(t*17); sh = person(c, 'father', 0, 0, .80, t, .3, .5+.3*math.sin(t*9), look=(0, -1), seed=2, shock=.35, arms=False); tp = hx(WHO['father']['top']); fsk = WHO['father']['skin']
        for q, p0 in zip((-1, 1), sh): p1 = (q*104, -400); p2 = (q*46+gr*q, -520-abs(gr)); line(c, [p0, p1], 44, shade(tp, .9 if q < 0 else 1)); line(c, [p1, (lerp(p1[0], p2[0], .6), lerp(p1[1], p2[1], .6))], 40, shade(tp, .85)); line(c, [(lerp(p1[0], p2[0], .6), lerp(p1[1], p2[1], .6)), p2], 27, fsk); ell(c, *p2, 25, 24, fsk); line(c, [p2, (p2[0], p2[1]-44)], 14, fsk)
        c.restore(); ring(c, X(hx_), hy-10, 30, 78, 12, hx('8a5a3c')) if t > ct else None
        t > ct-.2 and parrot(c, X(px), py+(1-clamp((t-ct+.2)/.2))*-400, 1.12, t, .5*abs(math.sin(t*9)), -QS, 1.0, look=.2); [line(c, [(X(hx_+240+i*30), hy-120+i*60), (X(hx_+420+i*30), hy-190+i*60)], 10, (1, 1, 1, .7*(1-clamp((u-.3)/.2)))) for i in range(4)]
    if up > 0:   # the doctor answers
        e = back((t-m-.12)/.32, 1.2); y = 690+(1-e)*1100; c.save(); c.translate(0, (1-clamp(e, 0, 1.1))*900); shadow_box(c, 330, 392, 420, 640, 54, 20, .1); box(c, 330, 392, 420, 640, 54, hx('10131f')); rr(c, 350, 420, 380, 584, 34); c.save(); c.clip(); grad(c, 0, 420, 0, 1000, [(0, hx('d6f6f2')), (1, hx('8fd0d0'))]); c.paint(); person(c, 'surgeon', 540, 1085, 1.06, t, 1, .7*abs(math.sin(t*10)), hands=((-120, -60), (128, -330+12*math.sin(t*7))), palm=True, legs=False, seed=6, tilt=.05*math.sin(t*6)); c.restore(); [ring(c, 540, 700, 330+90*v, 390+90*v, 9, (1, 1, 1, .7*(1-v))) for v in [((t*1.2+i*.5) % 1) for i in range(2)]]; c.restore()
    c.restore(); guide(c, 540, 1815, 1.13, t, ((-190, -330+16*math.sin(t*6)), (190, -330-16*math.sin(t*6))) if t < m else ((-140, -80), (120, -400)), look=(0, -.8) if (t*.9) % 2 < .9 else (0, 0), mood=.1 if t < m else 1); t > m-.05 and header(c, t, m-.02, S['ask'], None, RED)
# ---------------------------------------------------------------- H: the truth, the plan, and the new colleague
def truth(c, t):
    put(c, bg_ward(False)); rays(c, 540, 900, t, hx('ffe27a'), .16); q = back((t-T[14]+.05)/.35, 1.6); hug = .5+.5*math.sin(t*5); person(c, 'father', MX(255), 1240, 1.02, t, .2, .3, hands=HANDS((-70, -40), (205, -178)), look=(DX(.9), -.2), seed=2, tilt=DX(.05)); person(c, 'surgeon', MX(840), 1235, 1.04, t, 1, .5*abs(math.sin(t*8)), hands=HANDS((-190, -178), (70, -40)), look=(DX(-.9), .1), seed=6, tilt=DX(-.05)); glow(c, 545, 930, 320, hx('ffe27a'), .8); jar(c, 545, 1075, 1.25*max(q, .05), t, .3, (0, .3), .3*(1-hug), hands=((-112, -262), (112, -262))); [ell(c, 545+z*66, 1075-1.25*118, 17, 11, (1, .4, .45, .5)) for z in (-1, 1)]; box(c, 420, 1066, 250, 24, 12, hx('c9d6de'))
def plan(c, t):
    ss = sent(14); m = ss[1]; put(c, bg_studio()); rays(c, 540, 800, t, CYAN, .10); d = (ss[2]-m) if len(ss) > 2 else 1.4; shadow_box(c, 170, 360, 740, 960, 46, 22, .08); box(c, 170, 360, 740, 960, 46, hx('c98a4b')); box(c, 210, 440, 660, 840, 16, WHITE); box(c, 400, 318, 280, 100, 28, hx('8fa6b5')); ell(c, 540, 344, 24, 24, hx('5f7484'))
    for i in range(4):
        y = 548+i*186; g = back((t-m-.06-.14*i*d*.8)/.2); x = MX(320); line(c, [(250, y+92), (830, y+92)], 4, hx('e6ebef'))
        if i < 3: rowicon(c, (0, 1, 3)[i] if i != 1 else 2, x, y, 1.35, t)
        else: q = back((t-m-.45*d)/.24, 2); q > 0 and (c.save(), c.translate(x, y), c.scale(q, q), jar(c, 0, 78, .62, t, 1, (DX(.6), 0), arms=True, legs=False), c.restore())
        w = 1 if i < 3 else clamp((t-m-.5*d)/.3); L_ = (260, 220, 280, 250)[i]*w; L_ > 4 and (box(c, 420 if not AR else 660-L_, y-28, L_, 20, 10, hx('8fa6bd')), box(c, 420 if not AR else 660-L_*.7, y+14, L_*.7, 16, 8, hx('c9d4de'))); gg = g if i < 3 else back((t-m-.7*d)/.2); gg > 0 and (ell(c, MX(778), y, 50*gg, 50*gg, GREEN), tick(c, MX(778), y, 23*gg, WHITE, 13))
    v = clamp((t-m-.4*d)/(.35*d)); px, py = MX(430+250*v), 1130+20*math.sin(t*30); c.save(); c.translate(px, py); c.rotate(DX(.6)); line(c, [(0, 0), (0, -190)], 28, hx('2f5fb0')); line(c, [(0, 14), (0, 0)], 12, NAVY); box(c, -14, -206, 28, 40, 8, MARI); c.restore(); person(c, 'surgeon', MX(800), 1850, 1.15, t, 1, 0, hands=HANDS((-120, -400), (120, -60)), look=(DX(-.6), -.8), seed=6, legs=False); person(c, 'father', MX(270), 1850, 1.12, t, 1, 0, hands=((-60, -200), (60, -200)), look=(DX(.6), -.8), seed=2, legs=False)
def newjob(c, t):
    ss = sent(14); m = ss[2] if len(ss) > 2 else at(14, .7); m2 = ss[3] if len(ss) > 3 else m+.5; put(c, bg_airport(None)); u = t-m; b = clamp((t-m2-.1)/.12); hit = m2+.1
    # gate
    gx = MX(715); bl = b*(int(t*10) % 2); box(c, gx-210, 560, 60, 830, 18, hx('5f7484')); box(c, gx+150, 560, 60, 830, 18, hx('5f7484')); box(c, gx-210, 520, 420, 96, 24, hx('3a4658')); [ell(c, gx-120+i*60, 568, 20, 20, RED if bl else GREEN if not b else hx('7a2a30')) for i in range(5)]; b and glow(c, gx, 568, 330, RED, .6*bl)
    x = gx+DX(26)*(1-b); hop = 30*abs(math.sin(clamp((t-hit)/.3)*math.pi)); person(c, 'grandpa', x, 1165-hop, .92, t, .6*(1-b)-.3*b, .4*b, hands=((-120, -40), (120, -40)) if not b else ((-104, -390), (104, -390)), look=(DX(-.7), .1+.5*b), seed=4, shock=.9*b*clamp(1-(t-hit-.6)/.3)+.2*b)
    if b: v = clamp((t-hit)/.45); jx, jy = lerp(x+DX(40), gx+DX(-215), v), lerp(1450, 1452, v)-230*math.sin(v*math.pi); jar(c, jx, jy, .84, t, -.3, (DX(-.5), -.7), .8, rot=DX(-6.283)*v*(v < 1), hands=((-112, -250), (112, -250)))
    person(c, 'aunt2', MX(1010), 1190, .86, t, .2, 0, hands=((-60, -190), (60, -190)), look=(DX(-.9), .3), seed=5, shock=.5*b)
    # the desk and the parrot in uniform
    dx = MX(235); shadow_box(c, dx-215, 1100, 430, 330, 26, 14); box(c, dx-215, 1100, 430, 330, 26, hx('2f7f8c')); box(c, dx-232, 1076, 464, 50, 18, hx('3a94a2')); box(c, dx-62, 1236, 124, 38, 8, WHITE); box(c, dx-19, 1193, 38, 124, 8, WHITE); parrot(c, dx-DX(30), 1080, 1.95, t, abs(math.sin(t*12))*max(b, .4*(u > .2)), QS, .9*b, look=.6); hxp, hyp = dx-DX(30)+DX(8*1.95), 1080-160*1.95+3*math.sin(t*4); c.save(); c.translate(hxp, hyp); c.scale(QS*1.95, 1.95); c.move_to(-50, -26); c.curve_to(-66, -74, -30, -86, 4, -86); c.curve_to(40, -86, 66, -74, 50, -26); c.close_path(); col(c, hx('2b4a7a')); c.fill(); box(c, -51, -40, 104, 17, 6, NAVY); ell(c, 4, -56, 11, 11, MARI); poly(c, [(30, -26), (84, -18), (54, -8), (24, -12)], hx('0d1a2b')); c.restore(); q = back((t-hit)/.2); q > 0 and (ell(c, dx+DX(170), 690, 62*q, 62*q, RED), text(c, '!', dx+DX(170), 690, 92*q, WHITE, latin=True)); header(c, t, m-.05, S['job'], None, hx('2b4a7a'))
def scH(c, t):
    ss = sent(14); cuts = [ss[1]-.05, (ss[2] if len(ss) > 2 else at(14, .7))-.05]; cam = sum(eio((t-x+.13)/.26) for x in cuts)
    for k, fn in enumerate((truth, plan, newjob)):
        x = (k-cam)*W*QS
        if abs(x) < W: c.save(); c.translate(x, 0); c.rectangle(-1, 0, W+2, H); c.clip(); fn(c, t); c.restore()
    ill(c, (.13, .19, .29, .85), 1800)
# ---------------------------------------------------------------- K: the balloon collects written opinions
def scK(c, t):
    a = SCS['K']; u = t-a; fr = sent(15)[-1]; d = max(1.8, fr-a); G = [a+.45+(d-.75)*(i+.4)/3 for i in range(3)]; n = sum(t > g+.40 for g in G); put(c, bg_sky()); sp = 430; [cloud(c, MX((x-u*50*s) % 1500-200), y, s) for x, y, s in ((80, 330, 1.1), (760, 250, .9), (1250, 700, 1.0), (420, 960, .8))]; [ell(c, MX((x-u*90) % 1800-350), 1420, r, r*.8, hx('7cc890')) for x, r in ((0, 300), (520, 260), (980, 330), (1450, 280))]
    box(c, 0, 1470, W, 460, 0, hx('57a870')); box(c, 0, 1470, W, 14, 0, hx('8fd3a0'))
    for i, k in enumerate(('5fa8c9', 'e98f6e', '9b7fd0')):
        x = 540+DX(330)+DX((G[i]-t)*sp)
        if -300 < x < W+300: person(c, ('homedoc', 'doctor2', 'doctor3')[i], x+DX(62), 1190, .56, t, 1, .5*abs(math.sin(t*9+i)), hands=HANDS((-130, -380+30*math.sin(t*9)), (110, -40)), look=(DX(-.7), -.6), seed=i+5, legs=False); hospital(c, x, 1480, .92, hx(k), 1, 3)
    # balloon
    sw = .035*math.sin(t*1.9); by = 12*math.sin(t*2.3); c.save(); c.translate(540, 520+by); c.rotate(sw); R, RY = 330, 330
    c.move_to(-R, -20); c.curve_to(-R, -R*1.32, R, -R*1.32, R, -20); c.curve_to(R, 160, 130, 250, 84, 330); c.line_to(-84, 330); c.curve_to(-130, 250, -R, 160, -R, -20); c.close_path(); pth = c.copy_path(); col(c, NAVY); c.fill(); c.save(); c.append_path(pth); c.clip()
    for x0, x1, k in ((-330, -230, CYAN), (-120, 0, hx('1d3352')), (0, 120, hx('1d3352')), (230, 330, CYAN)): c.move_to(x0*.3, -300); c.curve_to(x0*1.15, -180, x0*1.15, 90, x0*.28, 340); c.line_to(x1*.28, 340); c.curve_to(x1*1.15, 90, x1*1.15, -180, x1*.3, -300); c.close_path(); col(c, k); c.fill()
    c.restore(); box(c, -92, 318, 184, 30, 12, MARI); [line(c, [(q*80, 346), (q*122, 690)], 7, hx('8a5a3c')) for q in (-1, -.4, .4, 1)]; text(c, S['opin'], 0, -92, 60, WHITE, maxw=390); text(c, num(n)+' / '+num(3), 0, 10, 100, hx('7dffb0') if n == 3 else hx('ffd23f'), latin=LATD)
    for i in range(3): e = back((t-G[i]-.40)/.25); x = DX((i-1)*96); c.set_dash([9, 8]); rr(c, x-34, 92, 68, 88, 9); c.set_line_width(5); col(c, (1, 1, 1, .5)); c.stroke(); c.set_dash([]); e > 0 and (c.save(), c.translate(x, 136), c.scale(e, e), box(c, -37, -48, 74, 96, 9, WHITE), box(c, -37, -48, 74, 24, 9, hx(('5fa8c9', 'e98f6e', '9b7fd0')[i])), ell(c, 0, 14, 21, 21, GREEN), tick(c, 0, 14, 10, WHITE, 6), c.restore())
    person(c, 'guide', 0, 780, .82, t, 1, talk(t), hands=((-150, -340+20*math.sin(t*6)), (120, -100)) if not AR else ((-120, -100), (150, -340+20*math.sin(t*6))), look=(DX(.7), .5) if (t*.8) % 2 < 1 else (0, 0), legs=False, wide=wide(t), seed=1); box(c, -140, 680, 280, 180, 34, hx('c98a4b')); [line(c, [(-128, 722+z*36), (128, 722+z*36)], 7, hx('a56b33')) for z in range(4)]; [line(c, [(-112+z*32, 700), (-112+z*32, 846)], 5, (.4, .22, .08, .35)) for z in range(8)]; box(c, -152, 668, 304, 36, 18, hx('a56b33')); logo(c, -48, 724, 96); c.restore()
    for i, g in enumerate(G):   # paper planes from the roofs
        v = clamp((t-g+.16)/.56)
        if 0 < v < 1: x0 = 540+DX(330); x, y = lerp(x0, 540+DX(40), v), lerp(930, 1190, v)-260*math.sin(v*math.pi); c.save(); c.translate(x, y); c.scale(-QS, 1); c.rotate(lerp(-.7, .9, v)); c.scale(1.05, 1.05); poly(c, [(-70, -34), (80, 0), (-60, 36), (-34, 2)], WHITE); poly(c, [(-34, 2), (80, 0), (-60, 36)], hx(('5fa8c9', 'e98f6e', '9b7fd0')[i])); c.restore(); [ell(c, lerp(x, x0, .12*j), y+14*j-6*j, 7-j, 7-j, (1, 1, 1, .7)) for j in range(1, 5)]
    q = back((t-fr+.05)/.28); q > 0 and badge(c, MX(828), 905, S['free'], RED, q*(1.05+.05*math.sin(t*9)), DX(.08), int(92*min(1, 330/max(1, twidth(S['free'], 92)))))
SCN.update(A=scA, B=scB, C=scC, D=scD, E=scE, F=scF, G=scG, P=scP, J=scJ, L=scL, M=scM, N=scN, O=scO, H=scH, K=scK, I=endcard)
# ---------------------------------------------------------------- sound
def s_boing(): x = tt_(.35); return np.sin(2*np.pi*(180*x+260*x*x+3*np.sin(2*np.pi*13*x)/13))*np.exp(-x*7)
def s_squawk(f=1050): x = tt_(.2); y = sum(np.sin(2*np.pi*(f*k*x-900*x*x*k+4*np.sin(2*np.pi*38*x)/k))/k for k in (1, 2, 3)); return y*np.minimum(1, x*80)*np.exp(-x*9)*.6
def s_drum(d=1.): x = tt_(d); n = lp(noise(x), 6); return n*(.45+.55*np.abs(np.sin(2*np.pi*13*x)))*np.minimum(1, x/d+.2)*np.minimum(1, (d-x)*20)*.9
def s_beep(f=980, d=.12): x = tt_(d); return np.sin(2*np.pi*f*x)*np.minimum(1, x*200)*np.minimum(1, (d-x)*200)*.7
def s_whistle(d=1.): x = tt_(d); f = 1500+260*np.sign(np.sin(2*np.pi*2.3*x))+40*np.sin(2*np.pi*6*x); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.minimum(1, x*20)*np.minimum(1, (d-x)*8)*.4
def s_harp(up=1): o = np.zeros(int(1.6*SR)); [add(o, mar(m, .8), i*.06, .5) for i, m in enumerate((72, 76, 79, 84, 88, 91, 96)[::up])]; return o
def s_shutter(): x = tt_(.12); n = noise(x); return (n-lp(n, 4))*(np.exp(-x*90)+.8*np.exp(-np.abs(x-.06)*160))*.8
def s_sneeze(): x = tt_(.7); n = noise(x); return (lp(n, 3)-lp(n, 26))*np.minimum(1, x*120)*np.exp(-x*5.5)*1.5+np.sin(2*np.pi*(420*x-260*x*x))*np.exp(-x*9)*.5
def s_inhale(d=.7): x = tt_(d); n = noise(x); return (lp(n, 4)-lp(n, 14))*(x/d)**2*1.1
def s_siren(d=1.2): x = tt_(d); f = 760+180*np.sign(np.sin(2*np.pi*2.6*x)); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*x/d)*.7
def s_rustle(d=.6): x = tt_(d); n = noise(x); return (n-lp(n, 6))*(.4+.6*np.abs(np.sin(2*np.pi*9*x)))*np.sin(np.pi*x/d)*.6
MUSIC += [(0, sent(1)[-1]-.05, 'soft'), (SCS['B'], SCS['D'], 'tense'), (SCS['D'], SCS['E'], 'soft'), (SCS['E'], SCS['F'], 'tense'), (SCS['G'], SCS['P'], 'tense'), (SCS['P'], END-.9, 'pop')]
no = sent(1)[-1]; FX += [('pop', .1, .5), ('whistle', .15, .10, max(.4, E[0]-.3)), ('pop', T[1]-.03, .5)]+[('beep', x, .16, 880, .07) for x in np.arange(.5, no-.1, .62)]+[('beep', no+i*.11, .30, 1500 if i % 2 else 1150, .08) for i in range(7)]+[('boing', no+.02, .45), ('pop', no+.02, .7, 380)]
m = sent(2)[1]; FX += [('whoosh', SCS['B']+.28, .7, .4), ('ding', SCS['B']+.5, .14, 91), ('whoosh', m-.42, .4, .4), ('harp', m, .35)]
s3_ = sent(3)[-3:]; FX += [('boing', SCS['C']+.2+i*.4, .25) for i in range(3)]+[x for q in s3_[1:] for x in (('whoosh', q-.2, .8, .32), ('thud', q+.02, .8))]+[('pop', s3_[1]+.15, .5, 300), ('pop', s3_[2]+.15, .5, 700)]
FX += [('harp', SCS['D']+.15, .5), ('harp', SCS['D']+.9, .3, -1)]; m = at(5, .52); FX += [('scratch', SCS['E']+.2, .3), ('scratch', SCS['E']+.34, .3), ('squawk', m, .3), ('squawk', m+.32, .28, 1250), ('squawk', m+.66, .24, 1000), ('thud', m, .6)]
m = sent(6)[1]; FX += [('scratch', T[6]-.02, .6), ('thud', T[6]+.06, 1.1), ('wah', T[6]+.22, .16, 58, .4), ('boing', m+.02, .4), ('ding', m+.35, .25, 88)]
for m in (T[7]+.38, sent(7)[1]+.30): FX += [('scratch', m-.02, .4), ('thud', m+.06, .9), ('siren', m+.1, .10, 1.1)]
FX += [('rustle', SCS['P']+.2, .5, .9), ('thud', SCS['P']+1.2, .6)]+[('pop', at(8, .18)+i*(E[8]-T[8])*.17, .5, 460+90*i) for i in range(4)]
for i, k in enumerate(('J', 'L', 'M', 'N')): FX += [('ding', SCS[k]+.18, .16, 84+i*2)]
FX += [('drum', SCS['J']+.15, .22, max(.4, bits(9)[1]-SCS['J']-.15))]+[x for i, b in enumerate(bits(9)[1:5]) for x in (('whoosh', b-.1, .35, .3), ('thud', b+.2, .7), ('ding', b+.22, .16, 84+3*i))]
FX += [('rustle', SCS['L']+.1, .7, .8), ('squawk', SCS['L']+.45, .12)]+[x for i, b in enumerate(bits(10)[1:4]) for x in (('whoosh', b-.2, .4, .3), ('thud', b+.12, .9), ('pop', b+.14, .5, 480+100*i))]
FX += [('shutter', b, .8) for b in bits(11)[1:5]]+[('shutter', SCS['M']+.35+i*.23, .25) for i in range(4)]+[('ding', b+.1, .16, 86+3*i) for i, b in enumerate(bits(11)[2:5])]
B_ = bits(12); s1 = max(B_[1]+.12, SCS['N']+.75); b2 = max(B_[2] if len(B_) > 2 else at(12, .6), s1+.45); FX += [('inhale', s1-.72, .5, .7), ('sneeze', s1, 1.0), ('thud', s1, .9), ('whoosh', s1+.05, .7, .5)]+[('pop', b2+.1*i, .6, 420+110*i) for i in range(3)]
m = sent(13)[-1]; FX += [('whoosh', SCS['O'], .7, .45), ('boing', SCS['O']+.42, .6), ('squawk', SCS['O']+.55, .16)]+[('boing', SCS['O']+1.0, .2), ('whoosh', m-.05, .5, .4), ('thud', m+.22, 1.0), ('ding', m+.3, .22, 90), ('beep', m+.2, .12, 760, .1), ('beep', m+.34, .12, 960, .1)]
s = sent(14); m2 = s[3] if len(s) > 3 else s[-1]+.5; FX += [('harp', SCS['H']+.12, .25), ('whoosh', s[1]-.2, .5, .3), ('pop', s[1]+.45*((s[2] if len(s) > 2 else s[1]+1.4)-s[1]), .6), ('ding', s[1]+.7*((s[2] if len(s) > 2 else s[1]+1.4)-s[1]), .24, 90), ('whoosh', (s[2] if len(s) > 2 else at(14, .7))-.18, .5, .3), ('squawk', m2+.15, .22), ('squawk', m2+.5, .2, 1250), ('boing', m2+.12, .4)]+[('beep', m2+.1+i*.14, .24, 1300, .08) for i in range(4)]
fr = sent(15)[-1]; d = max(1.8, fr-SCS['K']); FX += [x for i in range(3) for g in [SCS['K']+.45+(d-.75)*(i+.4)/3] for x in (('whoosh', g-.16, .35, .5), ('ding', g+.42, .18, 84+4*i))]+[('thud', fr-.02, .9), ('cash', fr, .18)]
FX += [('ding', SCS['I']+.25+i*.07, .12, m) for i, m in enumerate((84, 88, 91, 96))]+[('whoosh', T[16]+.6, .35, .8)]

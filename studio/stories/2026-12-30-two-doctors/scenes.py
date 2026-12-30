# Two doctors, two different answers. Scenes A-I, see story.json for the words.
SCS = dict(SC); D1, D2 = 'doctor', 'doctor2'; OPK, WTK = RED, hx('14875a'); QS = -1 if AR else 1
MX = lambda x: W-x if AR else x          # mirrors a screen position for Arabic
DX = lambda x: -x if AR else x           # mirrors a distance
at = lambda i, k: lerp(T[i], E[i], k)    # moment k (0..1) inside line i
def sent(i):
    """Start times of the sentences inside line i (same word timing as the captions)."""
    ws = LINES[i].split(' '); st = [x for ch in CAP if ch[0] == i for x in ch[2]]; return [st[0]]+[st[k+1] for k in range(len(ws)-1) if ws[k][-1] in '.!?؟।']
HANDS = lambda l, r: ((l, r) if not AR else ((-r[0], r[1]), (-l[0], l[1])))   # hands written for left-to-right, mirrored for Arabic
def ill(c, k=(.13, .19, .29, .85), y=1690): text(c, S['ill'], 540, y, 36, k, False)
def face(c, who, x, y, r, t, mood=.6, shock=0., seed=1, ring=WHITE, bg='cfe6f2', look=(0, 0), rw=.09, tk=0.):
    ell(c, x, y, r*(1+rw), r*(1+rw), ring); c.save(); c.new_path(); c.arc(x, y, r, 0, 6.2832); c.clip(); c.rectangle(x-r, y-r, 2*r, 2*r); col(c, hx(bg)); c.fill(); s = r/170; person(c, who, x, y+428*s, s, t, mood, tk, legs=False, seed=seed, shock=shock, look=look); c.restore()
def cross(c, x, y, r, k, w=None): line(c, [(x-r, y-r), (x+r, y+r)], w or r*.5, k); line(c, [(x+r, y-r), (x-r, y+r)], w or r*.5, k)
def bez(a, m, b, n=22): return [((1-u)**2*a[0]+2*u*(1-u)*m[0]+u*u*b[0], (1-u)**2*a[1]+2*u*(1-u)*m[1]+u*u*b[1]) for u in np.linspace(0, 1, n)]
def spine(c, x, y, s, k, a=1., mark=None, n=7):
    """An X-ray of a back: vertebrae on a gentle curve."""
    c.save(); c.translate(x, y); c.scale(s, s); q = (*k[:3], a); f = (*k[:3], a*.45)
    for i in range(n):
        yy = -210+i*62; xx = 26*math.sin(i*.85); w = 62+i*6; c.save(); c.translate(xx, yy); c.rotate(.1*math.cos(i*.85)); hot = mark is not None and i == mark
        for d in (-1, 1): poly(c, [(d*w*.45, -14), (d*(w*.45+46), -26), (d*(w*.45+50), -12), (d*w*.45, 10)], f)
        i < 4 and [line(c, bez((d*w*.7, -10), (d*190, 0), (d*170, 78)), 11, (*k[:3], a*.3)) for d in (-1, 1)]
        rr(c, -w/2, -23, w, 46, 14); col(c, q); c.fill(); c.restore()
    c.restore()
def header(c, t, t0, s, n=None, k=NAVY):
    """Title strip of a step, drops in from above."""
    e = back((t-t0-.02)/.32, 1.3); c.save(); c.translate(0, -(1-e)*420); shadow_box(c, 80, 176, 920, 150, 75, 14, .06); box(c, 80, 176, 920, 150, 75, k)
    if n: x = MX(155); r = 86+4*math.sin(t*6); ell(c, x, 251, r, r, WHITE); ell(c, x, 251, r-12, r-12, RED); text(c, num(n), x, 251, 100, WHITE); text(c, s, 540+DX(68), 251, 68, WHITE, maxw=700)
    else: text(c, s, 540, 251, 68, WHITE, maxw=820)
    c.restore()
# ---------------------------------------------------------------- A: pulled in two
def scA(c, t):
    m1, m2 = T[1]-.05, sent(1)[-1]-.05; p = .5*math.sin(t*6.5) if t < m1 else lerp(.5*math.sin(m1*6.5), -1, eio((t-m1)/.25)) if t < m2 else lerp(-1, 1, eio((t-m2)/.28)); hot1 = m1 < t < m2; hot2 = t >= m2
    sx, sy = shake(t, m1+.2, 14) if t < m2 else shake(t, m2+.22, 18); cx = 540+DX(p*78); j = 5*math.sin(t*37)*(hot1 or hot2)
    c.save(); zoom(c, 1.02+.012*t, 540, 1000, dx=sx, dy=sy); a, b = ('ffb9a0', 'f58a73'), ('a9ecd0', '5cc7a0'); L_, R_ = (a, b) if not AR else (b, a); mid = 540+DX(p*46)
    grad(c, 0, 0, 0, 1450, [(0, hx(L_[0])), (1, hx(L_[1]))]); c.rectangle(-60, -60, W+120, H+120); c.fill(); zig = [(mid+(26 if i % 2 else -26)+10*math.sin(t*9+i), -60+i*105) for i in range(16)]
    c.move_to(W+60, -60); [c.line_to(*q) for q in zig]; c.line_to(W+60, 1515); c.close_path(); grad(c, 0, 0, 0, 1450, [(0, hx(R_[0])), (1, hx(R_[1]))]); c.fill()
    for i in range(5):   # left wall: heartbeat lines, right wall: clocks
        y = 500+i*190; x0 = MX(200); ecg(c, x0-190, y, 380, 60, t+i*.3, (1, 1, 1, .34), 8); X = MX(760+(i % 2)*200); ell(c, X, y, 62, 62); c.set_line_width(9); col(c, (1, 1, 1, .4)); c.stroke(); line(c, [(X, y), (X+36*math.cos(t*2+i), y+36*math.sin(t*2+i))], 9, (1, 1, 1, .4)); line(c, [(X, y), (X, y-26)], 9, (1, 1, 1, .4))
    line(c, zig, 16, WHITE); grad(c, 0, 1440, 0, H, [(0, hx('e7eef3')), (1, hx('b4c3cf'))]); c.rectangle(-60, 1440, W+120, 560); c.fill(); [line(c, [(540+(x-540)*.8, 1440), (540+(x-540)*2.2, 1990)], 3, (1, 1, 1, .7)) for x in range(-300, 1500, 160)]
    # chair and Dad
    dy = 1130; s = .84; box(c, cx-92, dy-215, 184, 250, 44, hx('2c4a66')); line(c, [(cx, dy+30), (cx, dy+225)], 26, hx('5f7484')); [line(c, [(cx, dy+222), (cx+q*120, dy+262)], 20, hx('3a4658')) for q in (-1, -.35, .35, 1)]; [ell(c, cx+q*120, dy+278, 19, 19, NAVY) for q in (-1, -.35, .35, 1)]; box(c, cx-112, dy+6, 224, 46, 23, hx('3f6688'))
    d1, d2 = MX(172), MX(908); g1 = person(c, D1, d1-DX(24)*(hot1)+(j if hot1 else 0), 1130, .84, t, .7 if hot1 else .1, .9*abs(math.sin(t*11))*hot1, hands=HANDS((-95, -60), (150, -205)), look=(DX(.8), .2), seed=5, tilt=DX(-.10)*hot1); g2 = person(c, D2, d2+DX(24)*(hot2)+(j if hot2 else 0), 1130, .86, t, .7 if hot2 else .1, .9*abs(math.sin(t*11))*hot2, hands=HANDS((-150, -205), (95, -60)), look=(DX(-.8), .2), seed=6, tilt=DX(.10)*hot2)
    h1, h2 = (g1[1], g2[0]) if not AR else (g1[0], g2[1]); lk = p if (hot1 or hot2) else math.sin(t*6.5); sL, sR = person(c, 'father', cx, dy, s, t, -1, .4+.3*math.sin(t*9), sit=True, look=(DX(lk), 0), shock=.75, seed=2, tilt=DX(.12*p), arms=False)
    top = hx(WHO['father']['top']); sk = WHO['father']['skin']; (hl, hr_) = (h1, h2) if not AR else (h2, h1)
    for a_, b_, sh in ((sL, hl, .86), (sR, hr_, 1.)):   # stretched like chewing gum
        ln = math.hypot(b_[0]-a_[0], b_[1]-a_[1]); w = clamp(54-(ln-150)*.09, 26, 50); pt = bez(a_, ((a_[0]+b_[0])/2, (a_[1]+b_[1])/2+clamp(260-ln, -10, 120)*.5+8*math.sin(t*31)), b_); line(c, pt[:17], w, shade(top, sh)); line(c, pt[15:], w*.72, sk); ell(c, *b_, 28, 27, sk); ell(c, b_[0], b_[1]+4, 30, 14, WHO[D1 if b_ is h1 else D2]['skin'])
    for i in range(4): u = (t*1.4+i*.25) % 1; ell(c, cx+(-1)**i*(70+50*u), 760-20*u+90*u*u, 8, 13, (.35, .72, .95, 1-u))
    c.restore()
    for x, k, lab, hot, r in ((MX(235), OPK, S['op'], hot1, -.05), (MX(845), WTK, S['wt'], hot2, .05)): q = 1+.05*math.sin(t*7+x)+(.2*abs(math.sin((t-(m1 if k is OPK else m2))*9)) if hot else 0); bubble(c, x, 560, lab+('!' if LG != 'fr' else ' !'), k, q, 62, (0, 118), maxw=330, rot=DX(r))
    shadow_box(c, 70, 160, 940, 262, 40, 14); box(c, 70, 160, 940, 262, 40, WHITE); text(c, S['h1'], 540, 230, 84, NAVY, maxw=840); q = 1+.03*math.sin(t*8); w = min(twidth(S['h2'], 84), 820)+70; c.save(); c.translate(540, 346); c.scale(q, q); box(c, -w/2, -58, w, 116, 26, RED); text(c, S['h2'], 0, 0, 84, WHITE, maxw=800); c.restore(); ill(c)
# ---------------------------------------------------------------- B: arm wrestling in the kitchen
@cached
def bg_kitchen(c):
    grad(c, 0, 0, 0, 1300, [(0, hx('fff1cf')), (1, hx('ffd996'))]); c.paint(); box(c, 0, 760, W, 560, 0, hx('d3efe8')); [box(c, x+3, y+3, 84, 84, 8, hx('e6f7f2' if (x//90+y//90) % 2 else 'c0e6dc')) for x in range(0, W, 90) for y in range(765, 1300, 90)]
    box(c, 60, 470, 380, 22, 8, hx('a8643f')); box(c, 650, 470, 370, 22, 8, hx('a8643f')); [box(c, x, 470-h, w, h, 14, hx(k)) for x, w, h, k in ((84, 74, 110, 'e98f6e'), (172, 74, 86, '7cc7b5'), (260, 60, 126, 'f3c55c'), (334, 84, 74, '8fb4e8'))]; [box(c, x, 470-h-16, w, 20, 8, hx('8a5a3c')) for x, w, h in ((80, 82, 110), (168, 82, 86), (256, 68, 126), (330, 92, 74))]
    for x, k in ((700, 'd64541'), (860, '2f7f8c')): box(c, x, 400, 120, 70, 24, hx(k)); box(c, x-10, 392, 140, 16, 8, shade(hx(k), .8)); ell(c, x+60, 384, 13, 13, shade(hx(k), .8))
    box(c, 0, 1296, W, 700, 0, hx('b9774d'))
def scB(c, t):
    u = t-SCS['B']; m = sent(2)[-1]; first = t < m; w = (.62 if first else -.62)*eio((t-(T[2] if first else m))/.3)+.16*math.sin(t*13); cl = (540+DX(w*88), 1052+abs(w)*20); s = 1.0; sx = 4*math.sin(t*41)
    c.save(); zoom(c, 1.05+.02*u, 540, 1000, dx=sx*.6); put(c, bg_kitchen()); sw = .06*math.sin(t*3); c.save(); c.translate(540, 0); c.rotate(sw); line(c, [(0, -40), (0, 420)], 7, NAVY); glow(c, 0, 540, 330, hx('fff2b0'), .75); poly(c, [(-50, 420), (50, 420), (135, 520), (-135, 520)], hx('17818f')); ell(c, 0, 522, 46, 20, hx('fff6cf')); parrot(c, 0, 412, .82, t, 0, 1 if math.sin(t*2.6) > 0 else -1, 0, look=.6); c.restore()
    # Dad is the referee
    wh = abs(math.sin(t*10)); person(c, 'father', 540, 1215, .88, t, -.3, .35, hands=((-150, -330+20*math.sin(t*8)), (150, -330-20*math.sin(t*8))), legs=False, look=(math.sin(t*5), .5), seed=2, shock=.25); ell(c, 540, 918, 17, 14, MARI); box(c, 536, 908, 34, 14, 5, MARI); [line(c, [(540+q*(100+18*wh), 912), (540+q*(128+24*wh), 902)], 7, WHITE) for q in (-1, 1)]
    mx, sx_ = MX(205), MX(875); lo = lambda x: ((cl[0]-x)/s, (cl[1]-1240)/s)
    win1 = w > 0; hm, hs = lo(mx), lo(sx_); person(c, 'son', sx_, 1240, s, t, -.75 if win1 else .5, 0, hands=(hs, (110, -20)) if not AR else ((-110, -20), hs), legs=False, look=(DX(-.9), .1), seed=1, shock=.45*win1, tilt=DX(.05+.09*max(w, 0))); person(c, 'mother', mx, 1240, s, t, .5 if win1 else -.75, 0, hands=((-110, -20), hm) if not AR else (hm, (110, -20)), legs=False, look=(DX(.9), .1), seed=3, shock=.45*(not win1), tilt=DX(-.05+.09*min(w, 0)))
    ell(c, cl[0], cl[1]-8, 40, 36, WHO['son']['skin']); [line(c, [(cl[0]-26+i*17, cl[1]-28), (cl[0]-26+i*17, cl[1]+2)], 16, WHO['mother']['skin']) for i in range(4)]
    for i in range(6): a = -2.6+i*.42; r = 58+10*math.sin(t*20+i); line(c, [(cl[0]+math.cos(a)*r, cl[1]-10+math.sin(a)*r), (cl[0]+math.cos(a)*(r+24), cl[1]-10+math.sin(a)*(r+24))], 9, hx('ffd23f'))
    for x in (mx, sx_):
        for q in (-1, 1):
            for i in range(3): v = (t*1.3+i*.33) % 1; ell(c, x+q*(112+95*v), 822-60*v, 14+24*v, 12+20*v, (1, 1, 1, .85*(1-v)))
    # table, with cups that jump
    jp = 14*abs(math.sin(t*12)); shadow_box(c, -20, 1226, W+40, 80, 20, 20); box(c, -40, 1226, W+80, 74, 24, hx('c9824f')); box(c, -40, 1290, W+80, 700, 0, hx('d64541'))
    for i in range(0, 13): box(c, -40+i*92, 1290, 46, 700, 0, (1, 1, 1, .16)); poly(c, [(-40+i*92, 1290), (52+i*92, 1290), (6+i*92, 1336)], WHITE)
    for x, d in ((MX(70), 0), (540, 1.3), (MX(1010), 2.2)): yj = 1240-14*abs(math.sin(t*12+d)); box(c, x-34, yj-66, 68, 62, 14, WHITE); ell(c, x+40, yj-38, 16, 18); c.set_line_width(9); col(c, WHITE); c.stroke(); ell(c, x, yj-64, 34, 9, hx('a8643f')); ell(c, x, 1242, 58, 11, hx('eef3f6'))
    c.restore(); q1 = back((u-.12)/.28); q2 = back((t-m+.05)/.28); bubble(c, MX(215), 625, S['op'], OPK, q1*(1.08 if first else .92), 58, (0, 92), maxw=300, rot=DX(-.05)); bubble(c, MX(865), 625, S['wt'], WTK, q2, 58, (0, 92), maxw=300, rot=DX(.05)); ill(c, (1, 1, 1, .9))
# ---------------------------------------------------------------- C: the whole street, and the parrot
WIN = [(222, 480, 'aunt', 0), (858, 480, 'uncle', 1), (222, 960, 'grandpa', 1), (858, 960, 'aunt2', 0)]
@cached
def bg_street(c):
    grad(c, 0, 0, 0, 1480, [(0, hx('f4b184')), (1, hx('e08f66'))]); c.paint()
    for y in range(0, 1480, 52): [box(c, x+(26 if (y//52) % 2 else 0), y, 92, 44, 6, (1, 1, 1, .07)) for x in range(-60, W, 104)]
    box(c, 0, 232, W, 26, 0, hx('fff0dc')); box(c, 0, 716, W, 22, 0, hx('fff0dc')); box(c, 0, 1200, W, 280, 0, hx('b9684a')); box(c, 0, 1192, W, 20, 0, hx('fff0dc')); box(c, 418, 1220, 244, 262, 16, hx('6d3b2c')); box(c, 434, 1236, 212, 246, 10, hx('2f7f8c')); [box(c, 450+q*98, 1256, 84, 90, 8, hx('5fb0bd')) for q in (0, 1)]
    grad(c, 0, 1480, 0, H, [(0, hx('d9ccc0')), (1, hx('a99a8c'))]); c.rectangle(0, 1480, W, 440); c.fill(); [line(c, [(540+(x-540)*.8, 1480), (540+(x-540)*2.2, 1920)], 4, (1, 1, 1, .35)) for x in range(-300, 1500, 160)]
    for x, y in ((222, 480), (858, 480), (222, 960), (858, 960)): box(c, x-172, y-190, 344, 370, 16, hx('fff0dc')); box(c, x-150, y-168, 300, 330, 8, hx('4a3a55')); grad(c, 0, y-168, 0, y+160, [(0, hx('5d4a6b')), (1, hx('3a2d45'))]); c.rectangle(x-150, y-168, 300, 330); c.fill()
def scC(c, t):
    P0 = [at(3, .02+.24*i)-.05 for i in range(4)]; z = eio((t-T[4]+.16)/.36); c.save(); sx = sy = 0
    for p in P0: a, b = shake(t, p+.12, 13, .25); sx += a; sy += b
    k = lerp(1, 1.92, z); c.translate(540+sx, lerp(640, 850, z)+sy); c.scale(k, k); c.translate(-540, -640); put(c, bg_street())
    for i, (x, y, who, w) in enumerate(WIN):
        x = MX(x); o = back((t-P0[i])/.22, 1.4); f = clamp((t-P0[i])/.2)
        if t > P0[i]: c.save(); c.rectangle(x-150, y-168, 300, 330); c.clip(); tk = abs(math.sin(t*11+i*1.7)); person(c, who, x, y+322+(1-o)*350, .84, t, -.3, tk, legs=False, hands=((-120, -100), (120, -100)), look=(DX(.6 if x < 540 else -.6) if not AR else (.6 if x < 540 else -.6), .7), seed=i+3, tilt=.05*math.sin(t*9+i)); c.restore()
        th = f*2.4; hw = 150*math.cos(th)
        for q in (-1, 1): xe = x+q*150; xi = xe-q*hw; a, b = min(xe, xi), max(xe, xi); box(c, a, y-168, max(b-a, 5), 330, 6, hx('2f8f7a') if hw > 0 else hx('3fa78f')); [line(c, [(a+(b-a)*.18, y-130+j*44), (a+(b-a)*.82, y-130+j*44)], 8, hx('25735f')) for j in range(7)]
        box(c, x-184, y+160, 368, 26, 8, hx('fff0dc')); [ell(c, x-120+j*60, y+152, 26, 18, hx('4fa36a' if j % 2 else '6cc48a')) or ell(c, x-120+j*60, y+142, 11, 11, hx(('e23d38', 'ffd23f', 'f29bc0')[(i+j) % 3])) for j in range(5)]
        if o > 0: bubble(c, x, y+118, (S['op'], S['wt'])[w], (OPK, WTK)[w], o*(1+.05*math.sin(t*10+i)), 48, (0, -78), maxw=270, rot=.05*(-1)**i)
    # the parrot in its ring
    b = .07*math.sin(t*4); tk = z*abs(math.sin(t*12)); c.save(); c.translate(540, 262); c.rotate(b); line(c, [(0, -10), (0, 170)], 7, hx('8a6a2f')); ell(c, 0, 330, 118, 160); c.set_line_width(10); col(c, hx('d9a441')); c.stroke(); line(c, [(-104, 410), (104, 410)], 13, hx('8a5a3c')); parrot(c, 0, 400, 1.08, t, tk, DX(1), .7*z); c.restore()
    # Dad, below
    kn = sum(back((t-p)/.2) for p in P0 if t > p)/4; person(c, 'father', 540, 1392, .74, t, lerp(0, -1, kn), .5*kn, hands=((-108, -405), (108, -405)) if kn > .1 else ((-120, -40), (120, -40)), look=(math.sin(t*7), -.9), shock=.7*kn, seed=2, tilt=.05*math.sin(t*12)*kn)
    c.restore()
    if z > .5: k2 = int((t-T[4])/.42) % 2; q = (t-T[4]) % .42; bubble(c, 540, 330, (S['op'], S['wt'])[k2]+('!' if LG != 'fr' else ' !'), (OPK, WTK)[k2], .85+.3*back(q/.16)*clamp((z-.5)*2), 92, (DX(66), 118), maxw=620, rot=.05*(-1)**k2)
    ill(c, (.13, .19, .29, .9), 176)
# ---------------------------------------------------------------- D, E: the coin
def coinface(c, x, y, r, ang, sc=1.):
    q = math.cos(ang); a = max(abs(q), .05); th = r*.16*math.sqrt(max(0, 1-q*q)); c.save(); c.translate(x, y); ell(c, 0, th, r, r*a, hx('a86a12')); box(c, -r, 0, 2*r, th, 0, hx('a86a12')); ell(c, 0, 0, r, r*a, hx('e09a22')); ell(c, 0, 0, r*.88, r*.88*a, hx('ffcf5a')); k, lab = ((OPK, S['op']) if q > 0 else (WTK, S['wt'])); ell(c, 0, 0, r*.76, r*.76*a, k)
    c.scale(1, a); fs = int(r*.42); [line(c, [(math.cos(z)*r*.80, math.sin(z)*r*.80), (math.cos(z)*r*.85, math.sin(z)*r*.85)], r*.035, hx('b97412')) for z in np.linspace(0, 6.283, 25)[:-1]]; text(c, lab, 0, 0, fs, WHITE, maxw=r*1.34); c.restore()
def bg_toss(c, t):
    grad(c, 0, 0, 0, H, [(0, hx('3b2a6b')), (.6, hx('8a4b9c')), (1, hx('f08a5d'))]); c.paint(); rays(c, 540, 620, t*2.2, hx('ffd23f'), .16, 16); glow(c, 540, 620, 620, hx('fff2b0'), .5); ell(c, 540, 1690, 760, 170, hx('5b2f6d')); ell(c, 540, 1676, 690, 140, hx('7a438c'))
    for i in range(16): v = (i*.618+t*.09) % 1; a = i*2.4; x, y = 540+math.cos(a)*620*v, 620+math.sin(a)*760*v; ell(c, x, y, 7, 7, (1, .85, .4, math.sin(v*math.pi)))
CT = SCS['D']+.34; CATCH = SCS['E']+.36
def coinpos(t):
    if t < CT: return 540+DX(116), 930, 46
    if t < CATCH-.3: v = eo((t-CT)/.55); return lerp(540+DX(116), 540, v), lerp(930, 560, v)+12*math.sin(t*4), lerp(46, 214, v)
    v = clamp((t-CATCH+.3)/.3)**2; return lerp(540, 540+DX(190), v), lerp(560, 1010, v), lerp(214, 118, v)
def crowd(c, t, up, dx=0., sh=.6):
    x, y, r = coinpos(t); lk = lambda px: (clamp((x-px)/500, -1, 1), -1 if y < 800 else -.3)
    person(c, 'mother', MX(168-dx), 1330, .82, t, .1, .7*up, hands=((-60, -210), (60, -210)), look=lk(MX(168)), seed=3, shock=sh); person(c, 'son', MX(912+dx), 1330, .84, t, .1, .7*up, hands=((-100, -395), (100, -395)), look=lk(MX(912)), seed=1, shock=sh)
def scD(c, t):
    u = t-SCS['D']; c.save(); zoom(c, 1.0+.05*clamp(u/2), 540, 800); bg_toss(c, t); crowd(c, t, 1); f = back((t-CT+.12)/.2); hy = lerp(-250, -372, clamp(f)); person(c, 'father', 540, 1370, 1.0, t, .5, .5, hands=HANDS((-120, -40), (118, hy)), look=(0, -1), seed=2, thumbs=not AR); x, y, r = coinpos(t); [ell(c, 540+DX(lerp(116, 0, k)), lerp(930, 560, k)+90, 26*k+6, 26*k+6, (1, .85, .4, .5*(1-clamp((t-CT-.5)/.4))*(t > CT))) for k in np.linspace(.05, .8, 7)]
    coinface(c, x, y, r, 0 if t < CT else 9.5*(t-CT)+3*math.sin((t-CT)*2)); c.restore(); ill(c, (1, 1, 1, .85))
def scE(c, t):
    u = t-SCS['E']; e = back((u-.02)/.36, 1.5); hit = clamp((t-CATCH)/.1); sx, sy = shake(t, CATCH, 30); c.save(); zoom(c, 1.05+.05*eo((t-CATCH)/.3)*(t > CATCH), 540, 1000, dx=sx, dy=sy); bg_toss(c, t); crowd(c, t, .3, 30+44*hit, .9 if t < CATCH+.7 else .3)
    dd = eo((u-.1)/.25); person(c, 'father', MX(lerp(540, 340, dd)), 1370, 1.0, t, -.4, .5, hands=HANDS((-120, -40), (100, -60)), look=(DX(.7), -.5), seed=2, shock=.8, tilt=DX(-.06*dd))
    if 0 < t-CATCH < .5: v = (t-CATCH)/.5; [line(c, [(540+DX(190)+math.cos(z)*(140+170*v), 1010+math.sin(z)*(140+170*v)), (540+DX(190)+math.cos(z)*(210+240*v), 1010+math.sin(z)*(210+240*v))], 14*(1-v)+2, (1, .9, .4, 1-v)) for z in np.linspace(0, 6.283, 15)[:-1]]
    gy = 1800+(1-e)*1100; hl, hr_ = HANDS((-225, -330+10*math.sin(t*8)), (150, -536)); person(c, 'guide', 540, gy, 1.32, t, .1, talk(t), (hl, hr_), look=(0, 0), legs=False, wide=wide(t), point=False)
    x, y, r = coinpos(t); coinface(c, x, y, r, (9.5*(t-CT)+3*math.sin((t-CT)*2)) if t < CATCH else 0)
    if t >= CATCH:
        [line(c, [(x-39+i*26, y+r*.98), (x-37+i*25, y+r*.62)], 23, WHO['guide']['skin']) for i in range(4)]; q = back((t-CATCH-.12)/.25); rr_ = 168*q; ell(c, x, y, rr_, rr_); c.set_line_width(26); col(c, RED); q > .05 and c.stroke(); c.new_path(); q > .05 and line(c, [(x-rr_*.68, y-rr_*.68), (x+rr_*.68, y+rr_*.68)], 26, RED)
    c.restore(); ill(c, (1, 1, 1, .85), 1810)
# ---------------------------------------------------------------- F: the two scans
def film(c, x, y, w, h, new, t, lit):
    c.save(); c.translate(x, y); glow(c, 0, 0, 420, hx('9fe8ff') if new else hx('ffd9a0'), .55*lit); box(c, -w/2-22, -h/2-22, w+44, h+44, 24, hx('c9d6de')); box(c, -w/2-10, -h/2-10, w+20, h+20, 14, hx('f3fbff') if new else hx('fff1d0')); rr(c, -w/2, -h/2, w, h, 12); c.clip()
    if new: grad(c, 0, -h/2, 0, h/2, [(0, hx('0a2a4a')), (1, hx('0f4a70'))]); c.paint(); spine(c, 0, 10, 1.05, hx('d6f6ff'), 1.); y0 = -h/2+((t*300) % (h+200))-100; grad(c, 0, y0-70, 0, y0+70, [(0, (1, 1, 1, 0)), (.5, (1, 1, 1, .28)), (1, (1, 1, 1, 0))]); c.rectangle(-w/2, y0-70, w, 140); c.fill()
    else:
        grad(c, 0, -h/2, 0, h/2, [(0, hx('6b5637')), (1, hx('8f7549'))]); c.paint(); [spine(c, dx, 10+dy, 1.05, hx('e9d6a8'), .28) for dx, dy in ((-13, -6), (12, 4), (0, 12), (4, -12))]
        for i, (a, b) in enumerate((((-w/2, -h*.1), (w/2, -h*.02)), ((w*.1, -h/2), (w*.02, h/2)))): line(c, [a, b], 5, (1, .95, .8, .3))
        cx, cy = w/2, -h/2; [line(c, [(cx, cy), (cx-math.cos(z)*190, cy+math.sin(z)*190)], 3, (1, 1, 1, .6)) for z in (.08, .5, 1., 1.48)]
        for r in (60, 110, 160): c.new_path(); [c.line_to(cx-math.cos(z)*r*(1 if n % 2 == 0 else .9), cy+math.sin(z)*r*(1 if n % 2 == 0 else .9)) for n, z in enumerate(np.linspace(.08, 1.48, 7))]; c.set_line_width(3); col(c, (1, 1, 1, .6)); c.stroke()
        for i in range(10): v = (t*.35+i*.173) % 1; ell(c, -w/2+((i*97) % w), h/2-v*h, 5+i % 4, 5+i % 4, (1, .95, .8, .5*math.sin(v*math.pi)))
    c.restore()
def scF(c, t):
    ss = sent(7); m1, m2 = ss[1], ss[-1]; u = t-SCS['F']; grad(c, 0, 0, 0, H, [(0, hx('0d3442')), (.62, hx('1f6474')), (1, hx('123f4d'))]); c.paint(); dust(c, t, 14, hx('9fe8ff'), .35); x1, x2 = MX(285), MX(795); e = [back((u-.05-.12*i)/.4, 1.1) for i in range(2)]; l1 = clamp((t-m1)/.2); l2 = clamp((t-m2)/.2)
    [line(c, [(x+q*150, -10), (x+q*150, 260)], 9, hx('8fa9b5')) for x in (x1, x2) for q in (-1, 1)]; p1 = 1+.05*math.sin(clamp((t-m1)/.35)*math.pi); p2 = 1+.06*math.sin(clamp((t-m2)/.35)*math.pi)
    for x, n, l, p, ee in ((x1, False, l1, p1, e[0]), (x2, True, l2, p2, e[1])): c.save(); c.translate(x, 540-(1-ee)*900); c.scale(p, p); film(c, 0, 0, 400, 560, n, t, .35+.65*l); c.restore()
    oh = clamp((t-at(7, .88))/.15); fall = clamp((t-m1-.15)/.5); person(c, D1, MX(178), 1400, .84, t, lerp(.4, -.3, oh), .6*oh, hands=HANDS((-120, -40), (105, -70)) if oh < .5 else ((-100, -395), (100, -395)), look=(DX(.9*oh), -.8*(1-oh)), seed=5, shock=.8*oh); person(c, D2, MX(902), 1400, .86, t, lerp(.6, -.3, oh), .6*oh, hands=HANDS((-105, -70), (120, -40)) if oh < .5 else ((-100, -395), (100, -395)), look=(DX(-.9*oh), -.8*(1-oh)), seed=6, shock=.8*oh)
    g = eio((t-m1+.25)/.35); g2 = eio((t-m2+.3)/.4); gx = lerp(lerp(540, x1, g), x2, g2)+18*math.sin(t*3); gy = lerp(760, 540, g)+36*math.sin(t*2.3)-90*math.sin(g2*math.pi); hd = (clamp((gx-540)/1.15*.5, -160, 160), -330); gd = person(c, 'guide', 540, 1760, 1.15, t, .5, talk(t), ((-120, -60), (max(hd[0], 90) if gx > 540 else 100, -330)) if gx > 540 else ((min(hd[0], -90), -330), (120, -60)), look=(clamp((gx-540)/200, -1, 1), -.9), legs=True, wide=wide(t)); h = gd[1] if gx > 540 else gd[0]
    a = math.atan2(h[1]-gy, h[0]-gx); line(c, [(gx+math.cos(a)*118, gy+math.sin(a)*118), h], 24, hx('8a5a3c')); line(c, [(gx+math.cos(a)*118, gy+math.sin(a)*118), (gx+math.cos(a)*175, gy+math.sin(a)*175)], 34, MARI); ell(c, *h, 36, 34, WHO['guide']['skin']); n = gx > 540 if not AR else gx < 540
    c.save(); c.new_path(); c.arc(gx, gy, 112, 0, 6.2832); c.clip(); X = x2 if n else x1; c.translate(gx, gy); c.scale(1.55, 1.55); c.translate(-gx, -gy); film(c, X, 540, 400, 560, n, t, 0) if abs(gx-X) < 330 else None; c.restore(); ell(c, gx, gy, 112, 112, (.8, .95, 1, .10)); ell(c, gx, gy, 112, 112); c.set_line_width(20); col(c, MARI); c.stroke(); line(c, bez((gx-70, gy-40), (gx-60, gy-75), (gx-20, gy-84)), 11, (1, 1, 1, .8))
    badge(c, x1, 872, S['old'], hx('b9772f'), back((t-m1-.05)/.28), DX(-.04), int(56*min(1, 400/max(1, twidth(S['old'], 56))))); badge(c, x2, 872, S['new'], hx('1787b8'), back((t-m2-.05)/.28), DX(.04), int(56*min(1, 400/max(1, twidth(S['new'], 56))))); ill(c, (1, 1, 1, .8), 1810)
# ---------------------------------------------------------------- G: the scales
def scG(c, t):
    u = t-SCS['G']; put(c, bg_studio()); rays(c, 540, 700, t, CYAN, .08); dust(c, t); b = .16*math.sin(t*4.2)*(1-.6*clamp((t-at(8, .7))/.5)); py = 640; header(c, t, SCS['G'], S['four'], None, NAVY); c.save(); e = back((u-.05)/.4, 1.1); c.translate(0, (1-e)*900)
    line(c, [(540, py), (540, 1700)], 26, hx('c98a2b')); L_ = 350; ends = [(540+q*L_*math.cos(b), py+q*L_*math.sin(b)) for q in (-1, 1)]
    for (x, y), who, k, sd in zip(ends, (D1, D2) if not AR else (D2, D1), (OPK, WTK) if not AR else (WTK, OPK), (5, 6)):
        [line(c, [(x, y), (x+q*140, y+400)], 6, hx('8a6a2f')) for q in (-1, 1)]; person(c, who, x, y+368, .60, t, .5, .5*abs(math.sin(t*7+sd)), hands=((-100, 10), (100, 10)), sit=True, look=(.8 if x < 540 else -.8, 0), seed=sd); c.move_to(x-160, y+398); c.curve_to(x-120, y+480, x+120, y+480, x+160, y+398); c.close_path(); col(c, hx('e8a93a')); c.fill(); box(c, x-168, y+388, 336, 22, 11, hx('ffcf5a'))
    line(c, ends, 24, hx('e8a93a')); [ell(c, *p, 20, 20, hx('c98a2b')) for p in ends]; ell(c, 540, py, 44, 44, hx('ffcf5a')); ell(c, 540, py, 22, 22, hx('c98a2b')); c.restore()
    guide(c, 540, 1760+(1-e)*600, 1.15, t, ((-200, -330+14*math.sin(t*5)), (200, -330+14*math.sin(t*5+1.4))), look=(0, -.6 if (t*.9) % 2 > 1 else 0), mood=.8, legs=True)
    for i in range(4):
        q = back((t-at(8, .45)-i*.14)/.26); x = MX(240+200*i)
        if q > 0: ell(c, x, 430+6*math.sin(t*4+i), 60*q, 60*q, WHITE); ell(c, x, 430+6*math.sin(t*4+i), 49*q, 49*q, RED); text(c, num(i+1), x, 430+6*math.sin(t*4+i), 66*q+1, WHITE)
# ---------------------------------------------------------------- J: one file, copied for both
def fileicon(c, k, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    if k == 0: box(c, -44, -56, 88, 112, 8, WHITE); box(c, -44, -56, 88, 20, 6, CYAN); [box(c, -30, -22+i*20, (60, 44, 56)[i], 9, 4, hx('b4c0cb')) for i in range(3)]
    if k == 1: box(c, -46, -58, 92, 116, 8, hx('0d3a5c')); spine(c, 0, 4, .22, hx('d6f6ff'), 1.)
    if k == 2: box(c, -34, -26, 68, 82, 12, hx('e8872e')); box(c, -40, -56, 80, 32, 8, WHITE); box(c, -34, -4, 68, 38, 0, WHITE); capsule(c, 0, 15, 24, .4, RED, CYAN)
    c.restore()
def rowtext(c, s, x, y):
    wd = s.split(' '); two = len(wd) == 2 and twidth(s, 42) > 215
    for i, q in enumerate(wd if two else [s]): text(c, q, x, y+(i*2-1)*22*two, 36 if two else 42, NAVY, True, 'r' if AR else 'l', maxw=212)
def scJ(c, t):
    a = SCS['J']; u = t-a; ss = sent(9); r0 = ss[-1]; P0 = [lerp(r0, E[9], v) for v in (.0, .33, .64)]; grad(c, 0, 0, 0, H, [(0, hx('dff1ff')), (1, hx('a9cdf0'))]); c.paint(); rays(c, 540, 1300, t, WHITE, .2); dust(c, t); fx = (MX(285), MX(795))
    guide(c, 540, 1590, 1.05, t, ((-150, -60), (150, -60)), look=(0, 0) if (t*.8) % 2 < 1.2 else (0, .6), mood=.9)
    # copier with a running light
    box(c, 200, 1400, 680, 620, 40, hx('e9eff4')); box(c, 170, 1376, 740, 70, 30, hx('f8fbfd')); box(c, 170, 1430, 740, 18, 0, hx('b9c7d3')); fl = max([0]+[1-(t-p)/.35 for p in P0 if 0 <= t-p < .35]); sw = (u*.9) % 1; box(c, 230, 1392, 620, 26, 13, hx('5cc6e8')); ell(c, 250+580*sw, 1405, 60, 15, WHITE); fl > 0 and glow(c, 540, 1400, 620, WHITE, .9*fl); [ell(c, 290+i*58, 1668, 18, 18, (GREEN, MARI, RED)[i] if int(t*6+i) % 3 else hx('b4c0cb')) for i in range(3)]; box(c, 610, 1636, 200, 64, 14, NAVY); text(c, '×'+num(2), 710, 1668, 46, hx('7dffb0'), latin=LATD); box(c, 260, 1740, 560, 34, 14, hx('c2ced8'))
    for j, (x, who) in enumerate(zip(fx, (D1, D2))):
        e = back((u-.12-.1*j)/.38, 1.1); y = 760+(1-e)*1000; q = 1+.02*fl; c.save(); c.translate(x, y); c.scale(q, q); box(c, -120, -330, 240, 70, 20, hx('f0b84f')); shadow_box(c, -232, -290, 464, 590, 28, 18); box(c, -232, -290, 464, 590, 28, hx('ffd27a')); box(c, -206, -200, 412, 474, 18, hx('fffdf6')); face(c, who, 0, -300, 78, t, .8, 0, 5+j, ring=NAVY, look=(0, .8))
        for i in range(3):
            g = back((t-P0[i]-.22)/.25); yy = -122+i*158; d = DX(1); (i < 2) and line(c, [(-180, yy+79), (180, yy+79)], 3, hx('e3e0d2'))
            if g > 0: c.save(); c.translate(-d*138, yy); c.scale(g, g); fileicon(c, i, 0, 0, .95, t); c.restore(); rowtext(c, (S['rep'], S['scan'], S['med'])[i], -d*76, yy); tk_ = back((t-P0[i]-.36)/.22); tk_ > 0 and (ell(c, d*170, yy, 27*tk_, 27*tk_, GREEN), tick(c, d*170, yy, 12*tk_, WHITE, 7))
            else: box(c, -170, yy-40, 80, 80, 14, hx('ece9dc')) if not AR else box(c, 90, yy-40, 80, 80, 14, hx('ece9dc')); box(c, -60 if not AR else -120, yy-9, 180, 18, 9, hx('ece9dc'))
        c.restore()
    for i, p in enumerate(P0):
        v = clamp((t-p)/.24)
        if 0 < v < 1: [fileicon(c, i, lerp(540, x-DX(138), v), lerp(1390, 760-122+i*158, v)-180*math.sin(v*math.pi), 1.1, t) for x in fx]
    header(c, t, a, S['st1'], 1); eq = back((u-.6)/.3); eq > 0 and (ell(c, 540, 760, 54*eq, 54*eq, GREEN), [box(c, -26*eq+540, 760+q*13-6, 52*eq, 12, 5, WHITE) for q in (-1, 1)])
# ---------------------------------------------------------------- L: catch the words
def word(c, x, y, s, t, i, a=1.):
    """A spoken word with wings."""
    c.save(); c.translate(x, y); c.scale(s, s); f = math.sin(t*24+i)
    for q in (-1, 1): c.save(); c.translate(q*62, -10); c.scale(q, 1); c.rotate(-.5+.5*f); ell(c, 34, -12, 46, 20, (.75, .88, 1, .95*a), -.3); ell(c, 28, 8, 32, 14, (.88, .95, 1, .95*a), .1); c.restore()
    box(c, -70, -38, 140, 76, 34, (1, 1, 1, a)); poly(c, [(-20, 30), (14, 30), (-22, 62)], (1, 1, 1, a)); [ell(c, -30+30*k, 0, 10, 10, (*(OPK if i % 2 == 0 else WTK)[:3], a)) for k in range(3)]; c.restore()
def scL(c, t):
    a = SCS['L']; u = t-a; m = at(10, .36); kq = clamp((SCS['M']-m)/1.75, .6, 1); grad(c, 0, 0, 0, H, [(0, hx('ffe7b8')), (1, hx('ffb98a'))]); c.paint(); rays(c, 540, 900, t, WHITE, .2); sw = clamp((t-m+.12)/.22); got = t > m+.08
    x1, x2 = MX(190), MX(890); tk = 0 if got else abs(math.sin(t*13)); person(c, D1, x1, 1300, .92, t, .7, tk, hands=((-120, -60), (120, -60)), look=(DX(.7), -.5), seed=5); person(c, D2, x2, 1300, .94, t, .7, tk*.9, hands=((-120, -60), (120, -60)), look=(DX(-.7), -.5), seed=6)
    ang = lerp(.12, -.50, eio(sw))+.04*math.sin(t*6); gx, gy = 540, 1660; px, py = gx+DX(172*1.1), gy-330*1.1; nx, ny = px+DX(math.sin(ang)*600), py-math.cos(ang)*600
    for i in range(8):
        v = (u*.62+i*.125) % 1; x0 = x1 if i % 2 == 0 else x2; x = lerp(x0, 540+DX(60*math.sin(i*2.1)), v**.7)+34*math.sin(t*5+i); y = lerp(905, 420, v)+20*math.sin(t*7+i*2)
        if got: q = clamp((t-m-.08)/.2); x, y = lerp(x, nx, q), lerp(y, ny+60, q); s = lerp(.85, .25, q); al = 1-clamp((t-m-.3)/.15)
        else: s = .55+.45*clamp(v*4); al = clamp(v*8)*clamp((1-v)*6)
        al > 0 and word(c, x, y, s, t, i, al)
    line(c, [(px-DX(math.sin(ang)*60), py+math.cos(ang)*60), (nx-DX(math.sin(ang)*120), ny+math.cos(ang)*120)], 17, hx('8a5a3c')); lag = DX(1)*(70 if 0 < sw < 1 else 14*math.sin(t*5)); c.move_to(nx-118, ny); c.curve_to(nx-100+lag, ny+190, nx+100+lag, ny+190, nx+118, ny); c.close_path(); col(c, (1, 1, 1, .62)); c.fill(); [line(c, bez((nx-118+i*59, ny), (nx-90+i*45+lag*.7, ny+100), (nx+lag*.9, ny+142)), 4, (.5, .65, .75, .8)) for i in range(5)]; [line(c, bez((nx-112+k*14, ny+30+k*40), (nx+lag*.5, ny+70+k*46), (nx+112-k*14, ny+30+k*40)), 4, (.5, .65, .75, .8)) for k in range(2)]; ell(c, nx, ny, 120, 34); c.set_line_width(15); col(c, RED); c.stroke()
    hh = HANDS((-120, -60), ((px-gx)/1.1*QS, -330)); guide(c, gx, gy, 1.1, t, hh, look=(DX(.4), -.7) if not got else (0, 0), mood=1, legs=True)
    for j, (x, k, lab) in enumerate(((x1, OPK, S['op']), (x2, WTK, S['wt']))):   # the same words, now on paper
        e = back((t-m-(.28+.12*j)*kq)/.3, 1.5)
        if e <= 0: continue
        y = 1262; c.save(); c.translate(x, y); c.rotate(DX(-.05 if j == 0 else .05)); c.scale(e, e); shadow_box(c, -165, -220, 330, 440, 16, 16, .07); box(c, -165, -220, 330, 440, 16, WHITE); box(c, -165, -220, 330, 84, 16, k); text(c, lab, 0, -178, 46, WHITE, maxw=290); w = clamp((t-m-(.42+.12*j)*kq)/(.62*kq))
        for i in range(4): L_ = (270, 230, 262, 170)[i]*clamp(w*4-i); L_ > 2 and box(c, -135 if not AR else 135-L_, -96+i*44, L_, 15, 7, hx('8fa6bd'))
        n = int(26*clamp(w*1.6-.6)); n > 1 and line(c, [(-100+i*6.6, 128+22*math.sin(i*1.15)*(1 if i % 5 else 1.4)) for i in range(n)], 7, hx('2f5fb0')); g = back((t-m-(1.0+.12*j)*kq)/.2); g > 0 and (ell(c, DX(118), 150, 42*g, 42*g, GREEN), tick(c, DX(118), 150, 19*g, WHITE, 10)); c.restore()
    header(c, t, a, S['st2'], 2)
# ---------------------------------------------------------------- M: the quiz show
def scM(c, t):
    a = SCS['M']; u = t-a; ss = sent(11); Q0 = ss[-3:]; k = sum(t >= q-.04 for q in Q0); grad(c, 0, 0, 0, H, [(0, hx('241a52')), (.7, hx('57308a')), (1, hx('2a1c58'))]); c.paint()
    for q in (-1, 1):
        for j in range(2): z = .35*math.sin(t*1.7+j*2+q); c.save(); c.translate(540+q*(230+j*260), -40); c.rotate(-q*.25+z); poly(c, [(-20, 0), (20, 0), (190, 1700), (-190, 1700)], (1, .9, .6, .10)); c.restore()
    ell(c, 540, 1560, 760, 190, hx('3a2470')); ell(c, 540, 1540, 700, 160, hx('6d3fa8'))
    # screen
    shadow_box(c, 70, 390, 940, 400, 50, 22, .1); box(c, 70, 390, 940, 400, 50, hx('ffcf5a')); box(c, 96, 416, 888, 348, 34, hx('10204a')); n = 26
    for i in range(n*2):
        v = i/(n*2); per = 2*(940+400); dpos = v*per; (bx, by) = (70+dpos, 403) if dpos < 940 else (997, 390+dpos-940) if dpos < 1340 else (1010-(dpos-1340), 777) if dpos < 2280 else (83, 790-(dpos-2280)); ell(c, clamp(bx, 83, 997), clamp(by, 403, 777), 8, 8, WHITE if (i+int(t*8)) % 3 == 0 else hx('d98f1f'))
    if k == 0: z = 1+.1*math.sin(t*8); [text(c, QM, 540+q*190, 590, 200, (hx('5cc6e8'), hx('ffd23f'), hx('7cf0b8'))[q+1], sc=z*(1+.1*math.sin(t*6+q)), latin=False) for q in (-1, 0, 1)]
    else:
        q0 = Q0[k-1]; fl = clamp((t-q0+.04)/.2); lab = (S['q1'], S['q2'], S['q3'])[k-1]; c.save(); c.translate(540, 590); c.scale(1, max(.04, math.sin(fl*math.pi/2))); kk = (hx('5cc6e8'), hx('ff9a8f'), hx('7cf0b8'))[k-1]; ix = 0
        if k == 1: ell(c, 0, -78, 52, 52, kk); text(c, QM, 0, -78, 80, NAVY)
        if k == 2: poly(c, [(0, -140), (66, -28), (-66, -28)], hx('ffd23f')); box(c, -7, -106, 14, 44, 6, NAVY); ell(c, 0, -46, 8, 8, NAVY)
        if k == 3: line(c, [(0, -26), (0, -76)], 15, kk); [line(c, bez((0, -76), (0, -110), (z*62, -128)), 15, kk) for z in (-1, 1)]; [poly(c, [(z*92, -140), (z*56, -150), (z*66, -106)], kk) for z in (-1, 1)]
        text(c, lab, 0, 62, 88, WHITE, maxw=810); c.restore()
    guide(c, 540, 1420, .95, t, HANDS((-150, -300+16*math.sin(t*5)), (62, -268)), look=(DX(-.6) if (t*1.1) % 2 < 1 else DX(.6), 0), mood=1, legs=True); mxp = 540+DX(62)*.95; line(c, [(mxp, 1420-255), (mxp-DX(10), 1420-318)], 17, NAVY); ell(c, mxp-DX(12), 1420-326, 21, 21, hx('9fb3c8'))
    for j, (x, who, kc) in enumerate(((MX(195), D1, OPK), (MX(885), D2, WTK))):
        hop = 26*abs(math.sin(clamp((t-Q0[k-1]-.1-.06*j)/.35)*math.pi)) if k else 0; person(c, who, x, 1300-hop, .84, t, .8, .7*abs(math.sin(t*12+j))*(k > 0), hands=((-118, -20), (118, -20)) if (not k or t > Q0[k-1]+.7) else HANDS((-150, -350), (118, -20)) if j == 0 else HANDS((-118, -20), (150, -350)), look=(DX(.5 if j == 0 else -.5), -.6), seed=5+j, legs=False)
        shadow_box(c, x-165, 1290, 330, 420, 26, 14); box(c, x-165, 1290, 330, 420, 26, kc); box(c, x-178, 1272, 356, 44, 16, WHITE); [ell(c, x-88+i*88, 1392, 36, 36, (0, 0, 0, .25)) or ell(c, x-88+i*88, 1392, 29, 29, hx('7dffb0') if k > i else (1, 1, 1, .28)) or (k > i and tick(c, x-88+i*88, 1392, 13, NAVY, 8)) for i in range(3)]; k and t-Q0[k-1] < .5 and glow(c, x-88+(k-1)*88, 1392, 120, hx('7dffb0'), 1-(t-Q0[k-1])*2)
    header(c, t, a, S['st3'], 3)
# ---------------------------------------------------------------- N: the video call
def scN(c, t):
    a = SCS['N']; u = t-a; ss = sent(12); s2 = ss[1]; s3 = ss[2] if len(ss) > 2 else at(12, .45); th = lerp(s3, E[12], .60); put(c, bg_studio()); dust(c, t); header(c, t, a, S['st4'], 4); e = back((u-.05)/.4, 1.05); c.save(); c.translate(0, (1-e)*1200)
    shadow_box(c, 44, 370, 992, 862, 50, 22, .08); box(c, 44, 370, 992, 862, 50, hx('16202e')); TX = (MX(293), MX(787)); TY = (590, 1010); tw, thh = 470, 400; sh = clamp((t-th)/.15); fly = [clamp((t-s3-.12-.2*i)/.5) for i in range(2)]; got = [f >= 1 for f in fly]
    def tile(x, y, who, bgk, seed, lab, k, mood=.6, tk=0., look=(0, 0), hands=None, shock=0., ring=None):
        c.save(); rr(c, x-tw/2, y-thh/2, tw, thh, 28); c.clip(); grad(c, 0, y-200, 0, y+200, [(0, hx(bgk[0])), (1, hx(bgk[1]))]); c.paint(); who and person(c, who, x, y+345, .84, t, mood, tk, legs=False, seed=seed, look=look, hands=hands, shock=shock); c.restore(); ring and (rr(c, x-tw/2+5, y-thh/2+5, tw-10, thh-10, 24), c.set_line_width(12), col(c, ring), c.stroke()); lab and badge(c, x, y+thh/2-40, lab, k, 1, 0, int(40*min(1, 400/max(1, twidth(lab, 40)))), pad=26)
    arg = t < s3+.1
    tile(TX[0], TY[0], D1, ('ffc9b5', 'f59a84'), 5, None, OPK, -.2 if arg else .5, .8*abs(math.sin(t*12))*arg, (DX(.9), 0)); tile(TX[1], TY[0], D2, ('bdf0db', '74cfae'), 6, None, WTK, -.2 if arg else .5, .8*abs(math.cos(t*12))*arg, (DX(-.9), 0))
    nod = .05*math.sin(t*7)*(got[1]); tile(TX[0], TY[1], 'homedoc', ('e6f0fb', 'aecbe8'), 7, S['yd'], hx('2f6f94'), .9 if got[0] else .3, 0, (0, .7 if got[0] and not got[1] else 0), hands=((-120, -40), (120, -40)), ring=hx('5ff0a0') if got[0] else None)
    if sh > 0: tile(TX[1], TY[1], 'doctor3', ('f3e2ff', 'c9a9e8'), 8, S['third'], hx('7a4fb0'), 1, .5*abs(math.sin(t*10)), (0, 0), hands=((-120, -40), (130, -330)), ring=hx('5ff0a0'))
    else:
        x, y = TX[1], TY[1]; box(c, x-tw/2, y-thh/2, tw, thh, 28, hx('2a3850')); [ell(c, x, y, r_, r_) or c.set_line_width(7) or col(c, (.36, .94, .63, .8*(1-v))) or c.stroke() for v in [((t*1.1+i*.5) % 1) for i in range(2)] for r_ in [70+90*v]]; ell(c, x, y, 72, 72, GREEN if t > s3 else hx('4d5f77')); box(c, x-9, y-38, 18, 76, 7, WHITE); box(c, x-38, y-9, 76, 18, 7, WHITE)
    if sh < 1 and sh > 0: glow(c, TX[1], TY[1], 300, WHITE, 1-sh)
    # each doctor's paper, then both fly to the family's own doctor
    for i, (k, lab) in enumerate(((OPK, S['op']), (WTK, S['wt']))):
        f = eio(fly[i]); x0, y0 = TX[i]+DX(-152 if i == 0 else 152), TY[0]+84; x1, y1 = TX[0]+DX(-155+310*i), TY[1]-24; x, y = lerp(x0, x1, f), lerp(y0, y1, f)-150*math.sin(f*math.pi); r_ = DX(-.08 if i == 0 else .08)+f*6.283*(0 < f < 1); c.save(); c.translate(x, y); c.rotate(r_); z = (.9+.05*math.sin(t*9+i)*arg)*(1-.05*f); c.scale(z, z); shadow_box(c, -82, -104, 164, 208, 12, 10, .06); box(c, -82, -104, 164, 208, 12, WHITE); box(c, -82, -104, 164, 56, 12, k); text(c, lab, 0, -76, 30, WHITE, maxw=144); [box(c, -60, -28+j*30, (120, 96, 110)[j], 11, 5, hx('c2ced8')) for j in range(3)]; g = back((t-s3-.7-.2*i)/.2); g > 0 and (ell(c, 0, 70, 24*g, 24*g, GREEN), tick(c, 0, 70, 11*g, WHITE, 7)); c.restore()
    q = back((t-s2)/.25)*(1-clamp((t-s3-.1)/.2)); q > 0 and (ell(c, 540, 590, 74*q, 74*q, WHITE), ell(c, 540, 590, 62*q, 62*q, RED), [line(c, [(540-28*q, 590+z*13*q), (540+28*q, 590+z*13*q)], 12, WHITE) for z in (-1, 1)], line(c, [(540+18*q, 590-34*q), (540-18*q, 590+34*q)], 12, WHITE))
    c.restore(); guide(c, 540, 1905, 1.12, t, ((-190, -340+12*math.sin(t*5)), (150, -80)) if (t < th) == (not AR) else ((-150, -80), (190, -340+12*math.sin(t*5))), look=(DX(-.4 if t < th else .4), -.6 if (t*.8) % 2 > 1 else 0))
# ---------------------------------------------------------------- O: how long is it safe to wait?
def ambulance(c, x, y, s, t, d=1):
    c.save(); c.translate(x, y); c.scale(s*d, s); box(c, -210, -190, 300, 180, 26, WHITE); c.move_to(80, -190); c.curve_to(150, -190, 180, -110, 215, -96); c.line_to(222, -10); c.line_to(80, -10); c.close_path(); col(c, WHITE); c.fill(); poly(c, [(100, -166), (140, -160), (172, -100), (100, -100)], hx('8fd0f0')); box(c, -210, -78, 432, 22, 0, RED); box(c, -160, -158, 90, 60, 8, hx('8fd0f0')); ecg(c, -40, -120, 110, 26, t, RED, 6); b = int(t*12) % 2; box(c, -50, -222, 60, 34, 12, RED if b else hx('ff9a8f')); box(c, 14, -222, 60, 34, 12, hx('9ad0ff') if b else hx('2f7fd0')); glow(c, 10, -210, 190, RED if b else hx('2f7fd0'), .6)
    for q in (-120, 130): ell(c, q, -8, 40, 40, NAVY); ell(c, q, -8, 18, 18, hx('c2ced8')); line(c, [(q-14*math.cos(t*30), -8-14*math.sin(t*30)), (q+14*math.cos(t*30), -8+14*math.sin(t*30))], 5, NAVY)
    c.restore()
def scO(c, t):
    a = SCS['O']; u = t-a; d = SCS['H']-a; m = at(13, .62); grad(c, 0, 0, 0, H, [(0, hx('ffd9a0')), (.6, hx('ff9f7a')), (1, hx('c9607a'))]); c.paint(); ell(c, 540, 700, 430, 430, (1, .93, .7, .45)); rays(c, 540, 700, t, WHITE, .13)
    # hourglass
    e = back((u-.03)/.35, 1.2); c.save(); c.translate(540, 710); c.rotate((1-clamp(u/.45))**2*-3.14+.03*math.sin(t*5)); c.scale(e, e); f = clamp((u-.3)/(d+.4)); wd = hx('8a4f2f'); gl = (.88, .97, 1, .6)
    for q in (-1, 1): c.move_to(-150, q*300); c.curve_to(-150, q*110, -22, q*70, -16, 0); c.line_to(16, 0); c.curve_to(22, q*70, 150, q*110, 150, q*300); c.close_path(); col(c, gl); c.fill()
    c.save(); c.move_to(-138, -300); c.curve_to(-138, -114, -18, -74, -10, 0); c.line_to(10, 0); c.curve_to(18, -74, 138, -114, 138, -300); c.close_path(); c.clip(); ty = lerp(-230, -60, f); c.move_to(-160, ty-14); c.curve_to(-60, ty+20, 60, ty+20, 160, ty-14); c.line_to(160, 20); c.line_to(-160, 20); c.close_path(); col(c, hx('ffb52e')); c.fill(); c.restore()
    c.save(); c.move_to(-138, 300); c.curve_to(-138, 114, -18, 74, -10, 0); c.line_to(10, 0); c.curve_to(18, 74, 138, 114, 138, 300); c.close_path(); c.clip(); hh = lerp(30, 190, f); c.move_to(-170, 310); c.curve_to(-90, 300-hh*.4, -40, 300-hh, 0, 300-hh); c.curve_to(40, 300-hh, 90, 300-hh*.4, 170, 310); c.close_path(); col(c, hx('ffb52e')); c.fill(); line(c, [(0, -10), (0, 300-hh)], 9, hx('ffb52e')); [ell(c, 26*math.sin(i*2.2)*((t*2+i*.2) % 1), 300-hh-10-40*math.sin(((t*2+i*.2) % 1)*3.14), 5, 5, hx('ffcf5a')) for i in range(6)]; c.restore()
    line(c, bez((-116, -270), (-112, -150), (-52, -96)), 12, (1, 1, 1, .7)); [box(c, -190, q*325-26, 380, 52, 22, wd) for q in (-1, 1)]; [line(c, [(q*168, -300), (q*168, 300)], 20, shade(wd, 1.25)) for q in (-1, 1)]; c.restore()
    # Dad watches the sand, the doctor explains
    person(c, 'father', MX(165), 1230, .78, t, -.2, 0, hands=HANDS((-60, -200), (70, -215)), look=(DX(.9), -.2), seed=2, shock=.3); person(c, 'homedoc', MX(915), 1230, .80, t, .6, .6*abs(math.sin(t*9)), hands=HANDS((-165, -300+10*math.sin(t*6)), (120, -40)), look=(DX(-.9), 0), seed=7); box(c, 0, 1540, W, 400, 0, hx('5a3a5c')); [box(c, ((x-u*300) % 1300)-110, 1712, 130, 16, 6, (1, 1, 1, .7)) for x in range(0, 1300, 260)]
    guide(c, 540, 1740, 1.05, t, ((-170, -310+12*math.sin(t*5)), (170, -310-12*math.sin(t*5))), look=(0, -.5 if (t*.8) % 2 > 1.1 else 0), legs=True); v = (t-m)/1.05
    if 0 < v < 1.4: ambulance(c, MX(lerp(-330, 1420, v)), 1850, 1.15, t, QS)
    header(c, t, a, S['safe'], None, NAVY); badge(c, 540, 1130, S['urg'], RED, back((t-m-.05)/.28)*(1+.03*math.sin(t*14)), -.03, int(64*min(1, 820/max(1, twidth(S['urg'], 64)))))
# ---------------------------------------------------------------- H: decided together, and tea for everyone
@cached
def bg_clinic(c):
    grad(c, 0, 0, 0, 1400, [(0, hx('e2f6f3')), (1, hx('b5e0da'))]); c.paint(); box(c, 0, 960, W, 14, 0, hx('8fcac2')); shadow_box(c, 90, 470, 330, 390, 14, 10); box(c, 90, 470, 330, 390, 14, WHITE); c.save(); rr(c, 106, 486, 298, 358, 8); c.clip(); grad(c, 0, 480, 0, 850, [(0, hx('7cc8f0')), (1, hx('e4f6fc'))]); c.paint(); cloud(c, 240, 600, .9); ell(c, 160, 850, 120, 70, hx('7cc890')); ell(c, 340, 860, 130, 80, hx('63b67c')); c.restore(); line(c, [(255, 486), (255, 844)], 10, WHITE)
    box(c, 700, 440, 270, 380, 12, hx('0d3a5c')); spine(c, 835, 640, .72, hx('d6f6ff'), 1.); box(c, 0, 1390, W, 540, 0, hx('c9a37c')); [line(c, [(0, y), (W, y)], 4, hx('b58d66')) for y in range(1450, 1920, 90)]
def glass(c, x, y, s, lv, t):
    c.save(); c.translate(x, y); c.scale(s, s); poly(c, [(-34, -88), (34, -88), (26, 0), (-26, 0)], (1, 1, 1, .55)); lv > 0 and poly(c, [(-28-4*lv, -10-68*lv), (28+4*lv, -10-68*lv), (24, -5), (-24, -5)], hx('c57a3a')); [line(c, bez((q*12, -100), (q*12+18*math.sin(t*4+q), -130), (q*12-6*math.sin(t*3+q), -165)), 6, (1, 1, 1, .55*lv)) for q in (-1, 1)]; c.restore()
def scH(c, t):
    ss = sent(14); m = ss[1]-.12; w = eio((t-m)/.32); u = t-SCS['H']; c.save(); c.translate(DX(-W*w), 0)
    if w < 1:   # the decision
        put(c, bg_clinic()); q = back((u-.1)/.35); ok = back((t-at(14, .22))/.3); hop = 12*abs(math.sin(t*6)); person(c, 'mother', MX(170), 1190, .74, t, 1, 0, hands=((-60, -205), (60, -205)), seed=3, look=(DX(.6), .2)); person(c, 'son', MX(572), 1150, .74, t, 1, 0, hands=((-110, -40), (110, -40)), seed=1, look=(0, .6)); person(c, 'father', MX(330), 1330, 1.02, t, 1, .4*abs(math.sin(t*8)), hands=HANDS((-120, -10), (175, -160)), seed=2, look=(DX(.9), 0), tilt=.04*math.sin(t*6)); person(c, 'homedoc', MX(800), 1330, 1.02, t, 1, .5*abs(math.cos(t*8)), hands=HANDS((-175, -160), (120, -10)), seed=7, look=(DX(-.9), 0))
        box(c, -20, 1330, W+40, 60, 20, hx('8a5a3c')); box(c, 40, 1386, W-80, 540, 20, hx('a97450')); [paper(c, 565+DX(z*88), 1205, 190, 250, DX(.05*z), None, [None]*3, None, head=(OPK, WTK)[z > 0], marks=[('ok', clamp((t-at(14, .06+.05*i))/.2)) for i in range(3)]) for z in (-1, 1)]; ok > 0 and (ell(c, 565, 1010, 74*ok, 74*ok, WHITE), ell(c, 565, 1010, 62*ok, 62*ok, GREEN), tick(c, 565, 1010, 28*ok, WHITE, 14)); [poly(c, [(x, y-8), (x+9, y), (x, y+8), (x-9, y)], hx(k)) for x, y, k in [((i*173+60) % 1080, 420+((t*320+i*97) % 760), ('ffd23f', 'e23d38', '16c8e0', '5cc7a0')[i % 4]) for i in range(20)] if ok > .5]
    c.restore()
    if w > 0:   # the tea stall
        c.save(); c.translate(DX(W*(1-w)), 0); grad(c, 0, 0, 0, 1500, [(0, hx('ffcf8a')), (1, hx('ff9c7a'))]); c.rectangle(0, 0, W, H); c.fill(); ell(c, MX(880), 640, 130, 130, hx('fff0c4')); [box(c, x, 1300-h, w_, h+100, 6, hx('d9805f')) for x, w_, h in ((0, 150, 420), (170, 120, 520), (780, 140, 470), (940, 160, 380))]; box(c, 0, 1390, W, 540, 0, hx('b5685a')); [box(c, 110+q*820, 430, 40, 1000, 6, hx('8a5a3c')) for q in (0, 1)]
        m2 = ss[2] if len(ss) > 2 else at(14, .8); lv = clamp((t-m2)/.8); ck = ss[1]; X = [MX(230), MX(470), MX(850)]; sip = clamp((t-m2-.9)/.3); cup = [(X[0]+DX(70), 1206), (X[1]+DX(76), 1206), (X[2]-DX(72), 1206)]
        for i, (x, who) in enumerate(zip(X, ('mother', 'father', 'son'))): person(c, who, x, 1300+4*math.sin(t*6+i), .90, t, 1, .3*abs(math.sin(t*9+i)), hands=HANDS((-105, -30), (78, -110)) if i < 2 else HANDS((-80, -110), (105, -30)), seed=(3, 2, 1)[i], look=(DX(.5) if i < 2 else DX(-.6), .5)); 
        box(c, 40, 1290, 1000, 58, 18, hx('8a4f2f')); box(c, 70, 1340, 940, 560, 14, hx('2f7f8c')); [box(c, 70+i*134, 1340, 67, 560, 0, hx('3a94a2')) for i in range(7)]
        # striped roof, with the parrot on top
        for i in range(9): k = RED if i % 2 == 0 else WHITE; poly(c, [(90+i*100, 380), (190+i*100, 380), (170+i*110-40, 520), (60+i*110-40+0, 520)], k) if False else None; x0, x1_ = 90+i*100, 190+i*100; y0, y1_ = 40+i*111.2, 40+(i+1)*111.2; poly(c, [(x0, 370), (x1_, 370), (y1_, 520), (y0, 520)], k); c.new_path(); c.arc((y0+y1_)/2, 520, 55.6, 0, math.pi); c.close_path(); col(c, k); c.fill()
        w_ = twidth(S['tea'], 74)+110; shadow_box(c, 540-w_/2, 236, w_, 118, 30, 12); box(c, 540-w_/2, 236, w_, 118, 30, hx('6b3a22')); text(c, S['tea'], 540, 295, 74, hx('ffcf5a')); parrot(c, MX(840), 362, .95, t, .6*abs(math.sin(t*10))*(t > m2+.5), DX(-1), .5)
        # kettle pours from high up, as it should
        gx = MX(660); [glass(c, x, y+84, 1.15, lv, t) for x, y in ()]; kx, ky = gx+DX(18), 760+20*math.sin(t*3); tl = back((t-m2+.25)/.3); c.save(); c.translate(kx, ky); c.scale(QS, 1); c.rotate(-.55*clamp(tl)); box(c, 10, -90, 170, 130, 50, hx('b9c7d3')); box(c, 40, -112, 110, 30, 14, hx('9fb3c8')); ell(c, 95, -122, 15, 12, NAVY); line(c, [(26, -20), (-46, -66)], 26, hx('b9c7d3')); c.new_path(); c.arc(160, -30, 48, -1.4, 1.4); c.set_line_width(15); col(c, NAVY); c.stroke(); c.restore()
        if lv > 0 and t < m2+1.6: sx_ = kx+DX(-78); line(c, bez((sx_, ky-10), (sx_-DX(34), ky+120), (gx-DX(60), 1262)), 15, hx('c57a3a'))
        glass(c, gx-DX(60), 1290, 1.45, lv, t); [glass(c, x, 1290, 1.2, clamp((t-m2-.15*i)/.6), t) for i, x in enumerate((MX(130), MX(360), MX(960)))]
        # the coin rolls in
        v = clamp((t-ck)/.55); cx = lerp(MX(-80), MX(728), eo(v)); r = 74; cy = 1290-r-60*abs(math.sin(v*math.pi*2.5))*(1-v); coinr = (t-ck)*14*(1-v); c.save(); c.translate(cx, cy); c.rotate(QS*coinr+0*t); coinface(c, 0, 0, r, 0); c.restore(); v >= 1 and [line(c, [(cx+math.cos(z)*92, cy+math.sin(z)*92), (cx+math.cos(z)*(116+8*math.sin(t*12)), cy+math.sin(z)*(116+8*math.sin(t*12)))], 8, WHITE) for z in np.linspace(-2.8, -.3, 6)]
        c.restore()
    ill(c, (1, 1, 1, .92), 1740)
# ---------------------------------------------------------------- K: the opinion round, by bicycle
def scK(c, t):
    a = SCS['K']; u = t-a; ss = sent(15); fr = ss[-1]; put(c, bg_sky()); sp = 560; d = max(1.6, fr-a); G = [a+.35+(d-.9)*(i+.5)/3 for i in range(3)]; [cloud(c, MX((x-u*70*s) % 1400-150), y, s) for x, y, s in ((100, 470, 1.0), (620, 420, .8), (1100, 520, .9))]
    [ell(c, MX((x-u*130) % 1700-300), 1240, r, r*.7, hx('7cc890')) for x, r in ((0, 300), (500, 260), (900, 330), (1350, 280))]; gy = 1290; bx = MX(400)
    for i, k in enumerate(('5fa8c9', 'e98f6e', '9b7fd0')):
        x = 400+190+(G[i]-t)*sp
        if -260 < x < W+260: hospital(c, MX(x), 1150, .98, hx(k), 1, 4)
    [(line(c, [(MX(x), 1160), (MX(x), 1090)], 16, hx('8a5a3c')), ell(c, MX(x), 1050, 56, 64, hx('3f9460'))) for x in [((i*460+230-u*sp) % 1840)-300 for i in range(4)]]
    grad(c, 0, 1150, 0, 1240, [(0, hx('57a870')), (1, hx('4d9864'))]); c.rectangle(0, 1150, W, 100); c.fill(); box(c, 0, 1240, W, 250, 0, hx('4d5f77')); box(c, 0, 1240, W, 12, 0, hx('dfe8ee')); [box(c, MX((x-u*sp) % 1320-150)-65, 1372, 130, 16, 6, hx('ffd23f')) for x in range(0, 1320, 220)]; box(c, 0, 1470, W, 460, 0, hx('4d9864')); [ell(c, MX((i*190-u*sp*1.25) % 1500-200), 1560+(i % 3)*110, 60, 26, hx('57a870')) for i in range(8)]
    # bicycle: drawn facing right, flipped for Arabic
    ph = u*8.5; bob = 5*math.sin(ph*2); c.save(); c.translate(bx, gy+60); c.scale(QS*1.12, 1.12)
    for q in (-165, 175): ell(c, q, -112, 112, 112); c.set_line_width(16); col(c, NAVY); c.stroke(); [line(c, [(q, -112), (q+104*math.cos(ph*.9+z), -112+104*math.sin(ph*.9+z))], 4, hx('9fb3c8')) for z in np.linspace(0, 6.283, 9)[:-1]]; ell(c, q, -112, 14, 14, MUT)
    fk = RED; crank = (-12, -108); pd = [(crank[0]+44*math.cos(ph+z), crank[1]+44*math.sin(ph+z)) for z in (0, math.pi)]; hip = (-58, -330+bob*.4); leg = hx(WHO['guide']['leg'])
    def pleg(p, k): kn, ft = ik(hip[0]+16, hip[1], p[0], p[1]-16, 142, 138, 1); line(c, [(hip[0]+16, hip[1]), kn], 50, k); line(c, [kn, ft], 42, k); box(c, ft[0]-22, ft[1]-6, 72, 30, 14, hx('2b2b34'))
    pleg(pd[1], shade(leg, .75)); line(c, [(-165, -112), (-70, -282), (132, -270), crank, (-70, -282)], 17, fk); line(c, [(-165, -112), crank], 17, fk); line(c, [(175, -112), (122, -330)], 17, fk); line(c, [(122, -330), (92, -352)], 15, NAVY); ell(c, *crank, 26, 26, hx('c2ced8')); line(c, [pd[0], pd[1]], 11, hx('8195a8')); box(c, -112, -304, 92, 24, 12, NAVY)
    n = sum(t > g+.42 for g in G); [(c.save(), c.translate(196+i*16, -372-6*i), c.rotate(.12*(i-1)), box(c, -52, -78, 104, 130, 8, WHITE), box(c, -52, -78, 104, 26, 8, hx(('5fa8c9', 'e98f6e', '9b7fd0')[i])), c.restore()) for i in range(n)]
    poly(c, [(136, -372), (288, -372), (270, -262), (152, -262)], hx('c98a4b')); [line(c, [(146+z*4, -346+z*28), (278-z*4, -346+z*28)], 6, hx('a56b33')) for z in range(3)]; box(c, 130, -384, 164, 20, 10, hx('a56b33'))
    person(c, 'guide', hip[0], hip[1]-4, .80, t, 1, talk(t), hands=((132, -30), (188, -34)), look=(.4 if (t*.8) % 2 < 1.2 else 0, 0), legs=False, tilt=.05, wide=wide(t), seed=1); pleg(pd[0], leg); c.restore()
    # papers fly from each hospital into the basket
    for i, g in enumerate(G):
        v = clamp((t-g+.12)/.54)
        if 0 < v < 1: hxp = 400+190+(g-.12-t)*sp*0+0; x, y = lerp(MX(590), MX(400+1.12*205), v), lerp(840, 930, v)-190*math.sin(v*math.pi); paper(c, x, y, 150, 196, DX(v*6.283), None, [None]*3, None, head=hx(('5fa8c9', 'e98f6e', '9b7fd0')[i]))
    # the result card: three written opinions
    e = back((u-.05)/.35, 1.1); c.save(); c.translate(0, -(1-e)*420); shadow_box(c, 80, 176, 920, 250, 50, 16, .06); box(c, 80, 176, 920, 250, 50, WHITE); text(c, S['opin'], 540+DX(-150), 262, 62, NAVY, maxw=520); text(c, num(n)+' / '+num(3), 540+DX(-150), 356, 64, GREEN if n == 3 else MUT, latin=LATD)
    for i in range(3):
        x = 540+DX(205+i*98); g_ = back((t-G[i]-.42)/.25); c.set_dash([10, 8]); rr(c, x-40, 240, 80, 112, 10); c.set_line_width(5); col(c, hx('c2ced8')); c.stroke(); c.set_dash([]); g_ > 0 and (c.save(), c.translate(x, 296), c.scale(g_, g_), box(c, -44, -60, 88, 120, 10, hx('eef5fa')), box(c, -44, -60, 88, 28, 10, hx(('5fa8c9', 'e98f6e', '9b7fd0')[i])), ell(c, 0, 18, 25, 25, GREEN), tick(c, 0, 18, 11, WHITE, 7), c.restore())
    c.restore(); q = back((t-fr+.05)/.28); q > 0 and badge(c, 540+DX(262), 565, S['free'], RED, q*(1.1+.04*math.sin(t*9)), DX(.07), int(92*min(1, 350/max(1, twidth(S['free'], 92)))))
SCN.update(A=scA, B=scB, C=scC, D=scD, E=scE, F=scF, G=scG, J=scJ, L=scL, M=scM, N=scN, O=scO, H=scH, K=scK, I=endcard)
# ---------------------------------------------------------------- sound
def s_boing(): x = tt_(.35); return np.sin(2*np.pi*(180*x+260*x*x+3*np.sin(2*np.pi*13*x)/13))*np.exp(-x*7)
def s_squawk(f=1050): x = tt_(.2); y = sum(np.sin(2*np.pi*(f*k*x-900*x*x*k+4*np.sin(2*np.pi*38*x)/k))/k for k in (1, 2, 3)); return y*np.minimum(1, x*80)*np.exp(-x*9)*.6
def s_ring(): x = tt_(1.1); return (np.sin(2*np.pi*3150*x)+.6*np.sin(2*np.pi*4720*x)+.35*np.sin(2*np.pi*6900*x))*np.exp(-x*5)*(.7+.3*np.sin(2*np.pi*22*x))*.6
def s_drum(d=1.): x = tt_(d); n = lp(noise(x), 6); return n*(.45+.55*np.abs(np.sin(2*np.pi*13*x)))*np.minimum(1, x/d+.2)*np.minimum(1, (d-x)*20)*.9
def s_murmur(d=1.5): x = tt_(d); y = sum(np.sin(2*np.pi*np.cumsum(f*(1+.12*np.sin(2*np.pi*r*x+f)))/SR)*(.5+.5*np.sign(np.sin(2*np.pi*r*1.7*x+f))) for f, r in ((170, 3.1), (215, 2.3), (260, 4.2), (320, 3.6))); return lp(y, 9)*np.minimum(1, x*8)*np.minimum(1, (d-x)*8)*.35
def s_copy(d=1.): x = tt_(d); return (np.sin(2*np.pi*(120*x+140*x*x/d))*.4+lp(noise(x), 12)*.5)*np.sin(np.pi*x/d)
def s_bike(): o = np.zeros(int(.7*SR)); add(o, s_ding(96), 0, .8); add(o, s_ding(96), .16, .8); return o
def s_siren(d=1.2): x = tt_(d); f = 760+180*np.sign(np.sin(2*np.pi*2.6*x)); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*x/d)*.7
def s_pour(d=.9): x = tt_(d); n = noise(x); f = 500+900*x/d; return (lp(n, 5)-lp(n, 30))*.7*np.sin(np.pi*x/d)**.5+.2*np.sin(2*np.pi*np.cumsum(f)/SR+3*np.sin(2*np.pi*17*x))*np.sin(np.pi*x/d)
MUSIC += [(0, SCS['C'], 'soft'), (SCS['C'], CATCH-.05, 'tense'), (SCS['F'], SCS['G'], 'soft'), (SCS['G'], END-.9, 'pop')]
m1, m2 = T[1]-.05, sent(1)[-1]-.05; FX += [('pop', .12, .5), ('boing', .3, .18), ('boing', .9, .18), ('boing', m1+.1, .4), ('thud', m1+.22, .7), ('boing', m2+.08, .4), ('thud', m2+.24, .8)]
FX += [('pop', SCS['B']+.16, .5), ('pop', sent(2)[-1], .5, 620)]+[('thud', SCS['B']+.3+i*.26, .32) for i in range(int((SCS['C']-SCS['B']-.4)/.26))]+[('squawk', SCS['B']+.9, .07)]
for i in range(4): p = at(3, .02+.24*i)-.05; FX += [('thud', p+.05, .7), ('pop', p+.08, .6, 420+90*i)]
FX += [('murmur', T[3], .16, SCS['D']-T[3]), ('whoosh', T[4]-.16, .4), ('squawk', T[4]+.02, .16), ('squawk', T[4]+.44, .16, 1250), ('squawk', T[4]+.86, .14, 1000)]
FX += [('ring', CT, .32), ('drum', CT+.1, .2, max(.5, CATCH-CT-.25)), ('whoosh', SCS['E']+.02, .5), ('thud', CATCH, 1.1), ('ring', CATCH+.02, .12), ('scratch', CATCH+.1, .35)]
s7 = sent(7); FX += [('paper', SCS['F']+.1, .2), ('whoosh', s7[1]-.2, .3), ('pop', s7[1]+.08, .6, 380), ('whoosh', s7[-1]-.25, .3), ('ding', s7[-1]+.08, .22, 91), ('wah', at(7, .9), .10, 60, .5)]
FX += [('pop', at(8, .45)+i*.14, .6, 480+90*i) for i in range(4)]
for i, k in enumerate(('J', 'L', 'M', 'N')): FX += [('ding', SCS[k]+.18, .16, 84+i*2)]
r0 = sent(9)[-1]; FX += [('copy', SCS['J']+.2, .3, max(.6, r0-SCS['J']-.1))]+[('whoosh', lerp(r0, E[9], v), .35, .3) for v in (0, .33, .64)]+[('pop', lerp(r0, E[9], v)+.25, .55, 560+110*i) for i, v in enumerate((0, .33, .64))]
mL = at(10, .36); FX += [('chirp_', SCS['L']+.1+i*.2, .1) for i in range(0)]+[('whoosh', mL-.12, .7, .36), ('pop', mL+.1, .6, 300), ('thud', mL+.32, .7), ('thud', mL+.44, .7), ('paper', mL+.5, .3, .6), ('ding', mL+1.1, .2, 92)]
for i, q in enumerate(sent(11)[-3:]): FX += [('ding', q-.02, .22, 86+i*3), ('pop', q+.12, .5, 520+80*i), ('pop', q+.18, .4, 600+80*i)]
s12 = sent(12); s3 = s12[2] if len(s12) > 2 else at(12, .45); th = lerp(s3, E[12], .60); FX += [('buzz_', 0, 0) for _ in range(0)]+[('pop', s12[1]+.02, .6, 300), ('whoosh', s3+.12, .35, .5), ('whoosh', s3+.32, .35, .5), ('ding', s3+.72, .16, 86), ('ding', s3+.92, .16, 90), ('bell', th, .16), ('pop', th+.05, .6, 640)]
FX += [('siren', at(13, .62), .10, 1.2), ('thud', at(13, .62)+.1, .6), ('whoosh', SCS['O']+.05, .3)]
s14 = sent(14); FX += [('ding', at(14, .22), .22, 90), ('whoosh', s14[1]-.14, .5), ('ring', s14[1]+.2, .25), ('ring', s14[1]+.42, .16), ('pour', (s14[2] if len(s14) > 2 else at(14, .8)), .5, 1.), ('squawk', (s14[2] if len(s14) > 2 else at(14, .8))+.7, .1)]
fr = sent(15)[-1]; d = max(1.6, fr-SCS['K']); FX += [('bike', SCS['K']+.1, .14)]+[x for i in range(3) for x in (('whoosh', SCS['K']+.35+(d-.9)*(i+.5)/3-.1, .3, .4), ('ding', SCS['K']+.35+(d-.9)*(i+.5)/3+.44, .18, 84+4*i))]+[('thud', fr-.02, .9), ('cash', fr, .18)]
FX += [('ding', SCS['I']+.25+i*.07, .12, m) for i, m in enumerate((84, 88, 91, 96))]+[('whoosh', T[16]+.6, .35, .8)]

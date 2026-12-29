# Dad can fly, Mum cannot. Scenes A-I, see story.json for the words.
SCS = dict(SC)
MX = lambda x: W-x if AR else x          # mirrors a screen position for Arabic
DX = lambda x: -x if AR else x           # mirrors a position inside a panel
at = lambda i, k: lerp(T[i], E[i], k)    # moment k (0..1) inside line i
M0 = at(0, .66); PAN = [T[9]-.16, T[10]-.16, T[11]-.16, T[12]-.16, T[13]-.16, T[14]-.16, SCS['H']]
RAINK = hx('7fb4d9'); COATS = ('17818f', 'b2577a', 'e8a33a')
def cross(c, x, y, r, k, w=None): line(c, [(x-r, y-r), (x+r, y+r)], w or r*.5, k); line(c, [(x+r, y-r), (x-r, y+r)], w or r*.5, k)
def face(c, who, x, y, r, t, mood=.6, shock=0., seed=1, ring=WHITE, bg='cfe6f2', look=(0, 0), rw=.1):
    """A head in a round window."""
    ell(c, x, y, r*(1+rw), r*(1+rw), ring); c.save(); c.new_path(); c.arc(x, y, r, 0, 6.2832); c.clip(); c.rectangle(x-r, y-r, 2*r, 2*r); col(c, hx(bg)); c.fill(); s = r/165; person(c, who, x, y+425*s, s, t, mood, legs=False, seed=seed, shock=shock, look=look); c.restore()
def rain(c, t, covers, y0, y1, x0=-20, x1=W+20, n=90, k=RAINK, a=.8):
    for i in range(n):
        x = x0+((i*.61803) % 1)*(x1-x0); v = (t*1.5+i*.377) % 1; y = lerp(y0, y1, v); top = [cy-r*.5*math.sqrt(max(0, 1-((x-cx)/r)**2)) for cx, cy, r in covers if abs(x-cx) < r]
        if top and y > min(top): continue
        line(c, [(x, y), (x-7, y+46)], 5, (*k[:3], a))
    for cx, cy, r in covers:
        for i in range(7): u = (t*2.6+i*.31) % 1; x = cx+r*(-.85+1.7*i/6); y = cy-r*.62*math.sqrt(max(0, 1-((x-cx)/r)**2)); ell(c, x+(i % 3-1)*22*u, y-26*u, 5*(1-u)+1, 5*(1-u)+1, k)
# ---------------------------------------------------------------- A: the gate
def armang(t):
    if t < M0-.5: return 0
    if t < M0: return -.5*eo((t-M0+.5)/.45)
    v = (t-M0)/.12; return -.5*(1-v*v) if v < 1 else -.13*abs(math.sin((t-M0-.12)*13))*math.exp(-(t-M0-.12)*5)
def scA(c, t):
    slam = clamp((t-M0-.1)/.08); u1 = eio((t-T[1]+.1)/.6); sx, sy = shake(t, M0+.12, 22)
    c.save(); zoom(c, 1.03+.10*u1, 540, 520, dx=sx, dy=sy); put(c, bg_airport(S['dep'])); fx, mx = MX(225), MX(845); hop = 34*abs(math.sin(clamp((t-.15)/.9)*math.pi*2))*(1-u1); q = -1 if AR else 1
    # Dad, already through
    fs = clamp((t-T[1]-.25)/.2); person(c, 'father', fx, 1130-hop, .8, t, lerp(1, -.9, fs), hands=((-125, -60), (125, -330)) if fs < .5 else ((-100, -395), (100, -395)), thumbs=fs < .5, look=(q*.9, .1) if t > M0 else (0, 0), shock=fs, seed=2)
    # officer behind the desk
    person(c, 'officer', 540, 1060, .74, t, -.5, hands=((-105, -60), (150, -330)) if not AR else ((-150, -330), (105, -60)), palm=not AR, look=(q*.9, 0), seed=4, legs=False)
    # Mum and the family tins
    push = (t < M0)*eo((t-M0+.5)/.4); mm = clamp((t-M0-.05)/.12); bx = mx-q*46*push+q*26*mm*math.exp(-max(0, t-M0)*2.4)*2; person(c, 'mother', bx, 1130, .8, t, lerp(-.55, -1, mm), hands=((-105, -395), (105, -395)) if t > M0-.05 or t < .35 else ((-120, -120), (120, -120)), shock=max(.75*mm, .55*(t < .35)), look=(-q*.8, -.1), seed=3)
    suitcase(c, MX(972), 1520, .70, hx('d98f1f')); tins(c, MX(972), 1318, .70, 4, t, 3+9*mm*math.exp(-max(0, t-M0)*2))
    # desk and barrier
    shadow_box(c, 400, 1060, 280, 400, 22, 10); box(c, 400, 1060, 280, 400, 22, hx('2f6f94')); box(c, 384, 1044, 312, 38, 14, hx('f4f8fb')); logoless = hx('ffd23f'); box(c, 424, 1112, 232, 84, 14, NAVY); plane(c, 540, 1154, .34, -.2)
    for i in range(3): box(c, 424, 1226+i*70, 232, 44, 10, hx('28607f'))
    px = MX(700); box(c, px-26, 1040, 52, 420, 16, hx('3a4658')); ell(c, px, 1020, 38, 38, NAVY); lk = RED if (t > M0 and int(t*7) % 2 == 0) or t < .35 or t > M0+1 else hx('ff8a80'); glow(c, px, 1020, 120, RED, .45); ell(c, px, 1020, 27, 27, lk)
    c.save(); c.translate(px, 1128); c.scale(q, 1); c.rotate(armang(t)); box(c, -30, -27, 420, 54, 27, WHITE)
    for i in range(4): poly(c, [(40+i*92, -27), (86+i*92, -27), (62+i*92, 27), (16+i*92, 27)], RED)
    c.restore()
    if mm > 0 and t < M0+.5: u = (t-M0-.1)/.4; [line(c, [(mx-q*60+math.cos(a)*(60+120*u), 1128+math.sin(a)*(40+80*u)), (mx-q*60+math.cos(a)*(90+150*u), 1128+math.sin(a)*(60+100*u))], 9, (*hx('ffd23f')[:3], clamp(1-u))) for a in np.linspace(0, 6.283, 9)[:-1]]
    b1 = 1+.06*math.sin(t*6); fs < .5 and (ell(c, fx, 604, 66*b1, 66*b1, WHITE), ell(c, fx, 604, 56*b1, 56*b1, GREEN), tick(c, fx, 604, 26*b1, WHITE, 13)); b2 = 1+.10*mm*math.exp(-max(0, t-M0)*3)*math.sin(t*30)+.05*math.sin(t*6); ell(c, mx, 604, 66*b2, 66*b2, WHITE); ell(c, mx, 604, 56*b2, 56*b2, RED); cross(c, mx, 604, 21*b2, WHITE, 13)
    if fs > 0:
        for i, x in enumerate((-120, 0, 120)): e = back((t-T[1]-.35-.1*i)/.3); e > 0 and text(c, QM, fx+x*.8, 640-60*(i == 1), 110, RED, sc=e, stroke=9, sk=WHITE)
    c.restore(); shadow_box(c, 70, 160, 940, 262, 40, 14); box(c, 70, 160, 940, 262, 40, WHITE); d = 1 if AR else -1
    text(c, S['h1'], 540, 230, 82, GREEN if LG != 'x' else NAVY, maxw=840); p = 1+.07*math.sin(clamp((t-M0)/.3)*math.pi); w = min(twidth(S['h2'], 84), 820)+70; c.save(); c.translate(540, 346); c.scale(p, p); box(c, -w/2, -58, w, 116, 26, RED); text(c, S['h2'], 0, 0, 84, WHITE, maxw=800); c.restore(); text(c, S['ill'], 540, 1660, 36, (.13, .19, .29, .85), False)
# ---------------------------------------------------------------- B: packing
def scB(c, t):
    u = t-SCS['B']; m = at(2, .5); sh = eo((t-m-.35)/.14); sx, sy = shake(t, m+.45, 24); c.save(); zoom(c, 1.08-.03*clamp(u/2), 540, 1000, dx=sx, dy=sy); put(c, bg_room()); ell(c, 540, 1500, 380, 40, (0, 0, 0, .16))
    e = back((t-T[2]-.1)/.35); px, py = MX(255), 800
    person(c, 'father', MX(200), 1130, .84, t, .9, hands=((-112, -130), (112, -130)), look=(DX(.5), .3), seed=2)
    c.save(); c.translate(MX(200), 1030); c.rotate(DX(.09)+.02*math.sin(t*4)); c.scale(e, e); shadow_box(c, -105, -140, 210, 280, 14, 12); box(c, -105, -140, 210, 280, 14, WHITE); hospital(c, 0, 74, .42, hx('5fa8c9'), 1, 3); g = back((t-T[2]-.55)/.25); ell(c, 62, 92, 44*g, 44*g, GREEN); g > .2 and tick(c, 62, 92, 20*g, WHITE, 10); c.restore()
    # overfull suitcase: the son jumps on the lid
    op = 1-sh; j = abs(math.sin((t-SCS['B'])*6.2)); jy = lerp(200*j, 0, sh) if t < m+.35 else 26*abs(math.sin((t-m-.35)*9))*math.exp(-(t-m-.35)*4); lid = lerp(120-52*(1-j), 0, sh)
    k = hx('d64541'); box(c, 250, 1270, 580, 220, 40, k); [ell(c, x, 1492, 24, 24, NAVY) for x in (320, 760)]
    for i in range(9):
        x = 290+i*62; h = (lid*.9+16)*(.75+.25*math.sin(i*2.2)); kk = hx(('ffd23f', '5fa8c9', 'f2f2f2', '7cc7b5', 'e98f6e')[i % 5]); ell(c, x, 1272-h*.3, 46, max(h*.62, 6), kk)
    line(c, [(236, 1300), (196+10*math.sin(t*5), 1380+op*10)], 40, hx('ffd23f')); line(c, [(196+10*math.sin(t*5), 1380+op*10), (150, 1392)], 34, hx('ffd23f'))    # a sock
    c.save(); c.translate(540, 1262-lid); c.rotate(.05*op*math.sin(t*9)); box(c, -300, -44, 600, 66, 33, shade(k, 1.12)); box(c, -60, -78, 120, 40, 18, hx('7a2320')); box(c, -46, -66, 92, 40, 12, shade(k, 1.12)); c.restore(); [box(c, x, 1270, 44, 60, 8, MARI) for x in (330, 706)]
    person(c, 'son', 540, 1190-lid-jy, .72, t, 1, hands=((-150, -330-40*j), (150, -330-40*j)), sit=False if t < m+.35 else True, seed=1, look=(0, .6), shock=0) if t < m+.35 else person(c, 'son', 540, 1196-jy, .72, t, 1, hands=((-130, -40), (130, -330)), sit=True, thumbs=True, seed=1)
    person(c, 'mother', MX(890), 1130, .84, t, 1, hands=((-66, -40), (66, -40)), look=(DX(-.5), .1), seed=3); nt = 2+int(clamp((u-.4)/1.2)*2); tins(c, MX(890), 1128, .8, nt, t, 2.4)
    badge(c, MX(880), 1196, S['snack'], hx('e8872e'), back((u-.9)/.3), -.05, 46)
    if sh > 0 and t < m+.9: v = (t-m-.4)/.45; [ell(c, 540+q*(330+130*v+30*i), 1470-30*i*v, 26*(1-v)+4, 20*(1-v)+3, (1, 1, 1, clamp(.9*(1-v)))) for q in (-1, 1) for i in range(3)]
    c.restore(); text(c, S['ill'], 540, 1690, 36, (1, 1, 1, .85), False)
# ---------------------------------------------------------------- C: the empty page
def scC(c, t):
    u = t-SCS['C']; hit = at(3, .72); sl = clamp((t-hit)/.12); sx, sy = shake(t, hit+.1, 26); c.save(); zoom(c, 1.02+.05*clamp(u/2.5), 540, 1100, dx=sx, dy=sy); grad(c, 0, 0, 0, 1300, [(0, hx('ffe1d6')), (1, hx('f0a596'))]); c.paint(); rays(c, 540, 800, t, WHITE, .22)
    mgx = 540+DX(lerp(-230, 200, eio((t-SCS['C']-.15)/max(.5, hit-SCS['C']-.35)))); mgy = 1150+22*math.sin(t*4)
    person(c, 'officer', 540, 1120, 1.16, t, -.7, legs=False, hands=((-170, -40), (170, -40)), look=((mgx-540)/300, .9), shock=.7*sl, seed=4)
    box(c, -40, 1130, W+80, 800, 0, hx('8a5a3c')); box(c, -40, 1130, W+80, 26, 0, hx('a97450')); [box(c, x, 1156, 6, 760, 0, hx('7c4f34')) for x in (180, 520, 860)]
    # open passport
    c.save(); c.translate(540, 1300); c.scale(1.12, 1.0); shadow_box(c, -390, -200, 780, 400, 26, 22, .08); box(c, -390, -200, 780, 400, 26, hx('7c2f4b')); box(c, -374, -186, 372, 372, 14, hx('f3efe2')); box(c, 2, -186, 372, 372, 14, hx('faf7ec')); a, b = (-188, 188) if not AR else (188, -188)
    c.save(); c.rectangle(a-140, -150, 190, 232); c.clip(); col(c, hx('cfe6f2')); c.paint(); person(c, 'mother', a-45, 170, .5, t*.3, .5, legs=False, seed=3, shock=.5*sl); c.restore(); [box(c, a+66, -140+i*44, 96 if i % 2 else 74, 16, 8, hx('d3c9ae')) for i in range(5)]; [text(c, '<<<<<<<<<<<<<', a, 118+i*34, 30, hx('9b9279'), latin=True, maxw=320) for i in range(2)]
    c.set_line_width(6); c.set_dash([18, 14]); rr(c, b-150, -146, 300, 292, 20); col(c, hx('cfc6ac')); c.stroke(); c.set_dash([]); text(c, S['visa'], b, -100, 44, hx('cfc6ac'), maxw=260)
    # cobweb, spider and moth: nothing here
    cx, cy = b+DX(150), -146; [line(c, [(cx, cy), (cx+DX(math.cos(z)*-150), cy+math.sin(z)*150)], 3, hx('b9b094')) for z in (.05, .5, 1.0, 1.5)]
    for r in (50, 92, 134): c.new_path(); [c.line_to(cx-DX(math.cos(z)*r*(1 if n % 2 == 0 else .9)), cy+math.sin(z)*r*(1 if n % 2 == 0 else .9)) for n, z in enumerate(np.linspace(.05, 1.5, 7))]; c.set_line_width(3); col(c, hx('b9b094')); c.stroke()
    c.restore(); v = clamp((u-.5)/1.6); bx, by = 540+DX(210-160*v+40*math.sin(t*6)), 1330-420*v+30*math.sin(t*9); fl = abs(math.sin(t*24)); [ell(c, bx+q*20*fl, by-8, 24*fl+4, 30, hx('a98f6b'), q*.4) for q in (-1, 1)]; ell(c, bx, by, 7, 24, hx('6b5437'))
    if sl < 1 or t < hit+.3: line(c, [(mgx+72, mgy+72+90), (mgx+150, mgy+150+90)], 34, hx('6b4129')); ell(c, mgx, mgy+90, 104, 104, (.8, .95, 1, .38)); ell(c, mgx, mgy+90, 104, 104); c.set_line_width(20); col(c, NAVY); c.stroke()
    if sl > 0: badge(c, 540+DX(150), 1330, S['none'], RED, lerp(2.2, 1.15, eo(sl)), DX(-.13), 76)
    c.restore(); text(c, S['ill'], 540, 1690, 36, (1, 1, 1, .85), False)
# ---------------------------------------------------------------- D: one umbrella
def scD(c, t):
    s0 = at(5, .12); q = clamp((t-s0)/.28); r = lerp(545, 178, back(q, 2.2)) if q > 0 else 545+6*math.sin(t*3); r = max(r, 150); ux = MX(604); wet = clamp((t-s0-.25)/.35); sx, sy = shake(t, s0+.1, 16); c.save(); zoom(c, 1.02, 540, 1000, dx=sx, dy=sy)
    grad(c, 0, 0, 0, 1400, [(0, mix(hx('8fb3cc'), hx('5f7f99'), q)), (1, mix(hx('d5e6ee'), hx('9db4c4'), q))]); c.paint(); [cloud(c, (x+t*sp) % 1400-160, y, s, .9) for x, y, s, sp in ((80, 260, 2.1, 14), (560, 200, 2.6, 10), (1050, 290, 2.0, 18))]
    for x, w, h, k in ((40, 200, 420, '86a2b3'), (260, 160, 300, '92acbc'), (660, 180, 360, '8aa6b6'), (860, 220, 460, '7f9bad')): box(c, x, 1390-h, w, h+10, 8, hx(k)); [box(c, x+26+(i % 3)*w*.28, 1420-h+(i//3)*80, w*.15, 40, 4, hx('e9f1c8' if (i*7+x) % 5 < 2 else '9fb9c7')) for i in range(9)]
    grad(c, 0, 1390, 0, 1920, [(0, hx('7d93a2')), (1, hx('566b7a'))]); c.rectangle(0, 1390, W, 540); c.fill(); [ell(c, x, y, rx, rx*.2, hx('a9c3d3')) for x, y, rx in ((250, 1520, 200), (820, 1500, 230), (560, 1830, 260))]
    for i in range(12): v = (t*1.7+i*.29) % 1; x = (i*197) % 1080; y = 1440+(i*83) % 260; ell(c, x, y, 40*v, 9*v); c.set_line_width(4); col(c, (1, 1, 1, .7*(1-v))); c.stroke()
    if q < 1: glow(c, 540, 1000, 560, hx('ffe9a8'), .55*(1-q))
    cov = [(ux, 640, r)]; rain(c, t, cov, -60, 1460); fx = MX(500); hw = lambda s: -430+10*math.sin(t*7+s)
    person(c, 'mother', MX(212), 1140, .84, t, lerp(1, -1, wet), hands=((-120, -40), (120, -40)) if wet < .5 else ((-90, -400), (90, -400)), look=(DX(.8), -.4), shock=.7*wet, seed=3)
    person(c, 'son', MX(872), 1140, .86, t, lerp(1, -1, wet), hands=((-120, -40), (120, -40)) if wet < .5 else ((-60, -200), (60, -160)), look=(DX(-.8), -.4), shock=.55*wet, seed=1, tilt=.05*wet*math.sin(t*30))
    umbrella(c, ux, 640, r, hx('17818f'), 1, S['visa'], pole=MX(0)*0+360, fs=int(lerp(190, 66, q)))
    person(c, 'father', fx, 1140, .88, t, lerp(1, .1, wet), hands=((-120, -40), (118, -205)) if not AR else ((-118, -205), (120, -40)), look=(0, 0) if q < 1 else (math.sin(t*3), -.2), seed=2)
    if wet > 0:
        for bx, w in ((MX(212), 3), (MX(872), 5)):
            for i in range(6): v = (t*1.5+i*.21+w) % 1; x = bx+(-80+32*i); ell(c, x, lerp(700, 1000, v), 7, 12, (*hx('5cc6e8')[:3], .95*(1-v)))
        # a fish lands on his head
        v = t-s0-.65
        if v > 0:
            y0 = 640; y = min(y0, -80+2600*v*v) if v < .53 else y0-150*abs(math.sin((v-.53)*5))*math.exp(-(v-.53)*2.6); c.save(); c.translate(MX(872)+(v-.53)*24*(v > .53), y); c.rotate(.5*math.sin(t*16)); k = hx('f2874b'); poly(c, [(-44, 0), (-92, -34), (-92, 34)], shade(k, .85)); ell(c, 0, 0, 58, 32, k); ell(c, 30, -8, 9, 9, WHITE); ell(c, 32, -8, 4, 4, NAVY); line(c, [(4, -14), (-6, 0), (4, 14)], 5, shade(k, .8)); c.restore()
    c.restore(); text(c, S['ill'], 540, 1690, 36, (1, 1, 1, .85), False)
# ---------------------------------------------------------------- E: the plane leaves
def scE(c, t):
    u = t-SCS['E']; d = SCS['F']-SCS['E']; c.save(); put(c, bg_airport(None)); q = -1 if AR else 1
    v = clamp(u/d); x = lerp(120, 1000, v**1.35); y = lerp(730, 560, clamp((v-.25)/.75)**1.5); ro = -.02-.22*clamp((v-.2)/.4)
    c.save(); c.rectangle(0, 478, W, 626); c.clip(); c.save(); c.translate(MX(x), y); c.scale(q, 1); c.rotate(ro); [ell(c, -330-46*i, 60+8*math.sin(t*20+i), 40-5*i, 26-3*i, (1, 1, 1, .75-.12*i)) for i in range(5)]; plane(c, 0, 0, 1.45); c.save(); c.translate(112, -14); c.scale(q, 1); face(c, 'father', 0, 0, 58, t, -1, .25, 2, ring=NAVY, look=(-q*.8, .8), rw=.12); c.restore(); c.restore()
    for xx in range(0, W+1, 270): box(c, xx-9, 470, 18, 650, 0, hx('f6fafc'))
    c.restore()
    # people left behind
    hop = 10*abs(math.sin(t*5)); mx, sx_ = MX(360), MX(790); person(c, 'mother', mx, 1270, .86, t, -.9, hands=((-68, 4), (68, 4)), look=(DX(lerp(-.6, .9, v)), -.8), seed=3, tilt=DX(.05))
    tins(c, mx, 1290, .78, 3, t, 1.6); badge(c, mx, 1352, S['snack'], hx('e8872e'), back((t-at(6, .5))/.3), -.05, 50)
    wv = 40*math.sin(t*11); person(c, 'son', sx_, 1270, .86, t, -.7, hands=((-120, -30), (130+wv*.5, -400)) if not AR else ((-130+wv*.5, -400), (120, -30)), palm=not AR, look=(DX(lerp(-.6, .5, v)), -.9), seed=1); suitcase(c, MX(975), 1600, .8, RED)
    # the bird helps itself
    b = u-.9
    if b > 0:
        top = 1290-.78*3*58-84; land = eo(b/.55); bx, by = lerp(mx-DX(420), mx, land), lerp(560, top, land)-70*math.sin(land*math.pi)
        if b > 1.35: w = b-1.35; bx, by = mx+DX(w*420), top-w*330
        bird(c, bx, by+(4*math.sin(t*20) if .55 < b < 1.35 else 0), 1.05, t, 1 if b < .55 or b > 1.35 else 0, q)
        if b > 1.0: ell(c, bx+q*92, by-22, 24, 20, hx('d98f3f')); ell(c, bx+q*92, by-28, 14, 7, hx('f3c27a'))
    c.restore(); text(c, S['ill'], 540, 1690, 36, (.13, .19, .29, .85), False)
# ---------------------------------------------------------------- F: back one month
def flap(c, x, y, w, h, s, turn, size, k=WHITE, bg='22304a', maxw=None, latin=None):
    box(c, x-w/2, y-h/2, w, h, 18, hx(bg)); box(c, x-w/2, y-h/2, w, h/2, 18, shade(hx(bg), 1.22)); c.save(); c.translate(x, y); c.scale(1, max(.05, abs(math.cos(turn*math.pi)))); text(c, s, 0, 0, size, k, True, 'm', LATD if latin is None else latin, maxw=maxw or w*.86); c.restore(); h > 200 and line(c, [(x-w/2, y), (x+w/2, y)], 5, (0, 0, 0, .55), C.LINE_CAP_BUTT); [box(c, x+q*w/2-7, y-16, 14, 32, 4, hx('0a1424')) for q in (-1, 1)]
def scF(c, t):
    u = t-SCS['F']; d = SCS['G']-SCS['F']; put(c, bg_sky()); rays(c, 540, 640, -t*3, WHITE, .16)
    [cloud(c, (x-(t-SCS['F'])*sp) % 1500-200, y, s) for x, y, s, sp in ((300, 150, 1.2, 420), (900, 990, 1.1, 520), (1200, 240, .9, 360))]
    r = eio((u-.55)/max(.8, d-1.15)); n = 30*r; e = back((u-.02)/.35, 1.1); c.save(); c.translate(0, -(1-e)*900); [line(c, [(x, -20), (x, 300)], 16, hx('3a4658')) for x in (260, 820)]; shadow_box(c, 110, 290, 860, 610, 44, 22, .08); box(c, 110, 290, 860, 610, 44, NAVY); box(c, 110, 290, 860, 96, 40, hx('ffd23f')); box(c, 110, 346, 860, 44, 0, hx('ffd23f')); text(c, S['dep'], 540, 340, 58, NAVY, maxw=640)
    nn = int(round(n)); ds = f'{nn:02d}'; fr = (n*1.0) % 1 if 0 < r < 1 else 0; [flap(c, 540+(-1 if i == 0 else 1)*136, 580, 246, 310, ds[i] if AR else num(ds[i]), fr if (i == 1 or nn % 10 == 0) else 0, 240, hx('ffd23f'), latin=LG != 'bn') for i in range(2)]; text(c, S['before'], 540, 820, 60, WHITE, maxw=780); [ell(c, x, 820, 12, 12, RED if int(t*5) % 2 else hx('5a1b1b')) for x in (150, 930)]; c.restore()
    if u > .45: x = lerp(1300, -400, clamp((u-.45)/1.3)); c.save(); c.translate(MX(x), 985+16*math.sin(t*4)); c.scale(-1 if AR else 1, 1); [line(c, [(190+i*24, -34+i*30), (380+i*60, -34+i*30)], 10, (1, 1, 1, .8)) for i in range(3)]; plane(c, 0, 0, 1.0, .05); face(c, 'father', 84, -18, 34, t, 0, 1, 2, ring=NAVY); c.restore()
    e = back(u/.32, 1.4); hy = -340+16*math.sin(t*8); spin = t*9; guide(c, 540, 1965+(1-e)*1100, 1.4, t, ((-190, -330+60*math.sin(spin)), (230, hy)), mood=.4, palm=True, look=(0, -.3))
# ---------------------------------------------------------------- G, P: the check point
def minis(c, k, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    if k == 0: box(c, -52, -66, 104, 132, 8, WHITE); box(c, -8, -52, 16, 44, 3, RED); box(c, -22, -38, 44, 16, 3, RED); [box(c, -36, 12+i*17, 72 if i < 2 else 44, 8, 4, hx('b9c7d3')) for i in range(3)]
    if k == 1: box(c, -14, -70, 28, 66, 14, hx('8a5a3c')); ell(c, 0, -70, 26, 22, hx('a97450')); box(c, -50, -12, 100, 42, 10, hx('6b4129')); box(c, -56, 28, 112, 16, 4, RED)
    if k == 2: [passport(c, q*30, 4+abs(q)*4, .32, hx(kk), None, q*.16) for q, kk in ((-1, '7c2f4b'), (1, 'd98f1f'), (0, '14233a'))]
    if k == 3: calendar(c, 0, 4, .56, num(6), 0, GREEN)
    if k == 4: box(c, -70, -56, 140, 92, 10, NAVY); box(c, -60, -47, 120, 74, 5, hx('bfeaf2')); ell(c, 0, -10, 24, 24, CYAN); box(c, -86, 36, 172, 14, 6, hx('8b9fb2'))
    if k == 5: box(c, -74, -58, 148, 116, 12, NAVY); [(ell(c, -46, -34+i*34, 10, 10, MARI), box(c, -26, -43+i*34, 84, 18, 5, GREEN)) for i in range(3)]
    c.restore()
def belt(c, t, pos, done):
    box(c, 0, 1716, W, 210, 0, hx('3a4658')); box(c, 0, 1696, W, 44, 0, hx('22304a')); [line(c, [((x-pos*330*(-1 if AR else 1)) % 1200-60, 1700), ((x-pos*330*(-1 if AR else 1)) % 1200-84, 1736)], 7, hx('4d5f77')) for x in range(0, 1200, 75)]; [ell(c, x, 1790, 26, 26, hx('22304a')) or ell(c, x, 1790, 9, 9, MUT) for x in range(60, W, 160)]
    for j in range(6):
        x = 540+DX((j-pos)*330)
        if not -200 < x < W+200: continue
        poly(c, [(x-120, 1640), (x+120, 1640), (x+104, 1704), (x-104, 1704)], hx('c2ccd6')); minis(c, j, x, 1610-6*abs(math.sin(t*3+j)), 1.0, t); poly(c, [(x-124, 1650), (x+124, 1650), (x+104, 1706), (x-104, 1706)], hx('e3e9ee')); box(c, x-60, 1670, 120, 16, 8, hx('b4c0cb'))
        if j < done: g = back(clamp((done-j)*3)); ell(c, x+66, 1560, 40*g, 40*g, GREEN); tick(c, x+66, 1560, 18*g, WHITE, 9)
def monitor(c, t, draw):
    [box(c, x, 980, 44, 760, 0, hx('5f7484')) for x in (16, 1020)]; shadow_box(c, 36, 176, 1008, 836, 50, 24, .07); box(c, 36, 176, 1008, 836, 50, NAVY); c.save(); rr(c, 66, 206, 948, 768, 30); c.clip(); c.translate(540, 590); draw(); c.restore(); ell(c, 540, 993, 8, 8, GREEN if int(t*3) % 2 else hx('0d4a2f'))
def xrayview(c, t):
    a = SCS['G']; grad(c, 0, -384, 0, 384, [(0, hx('07343f')), (1, hx('0c5563'))]); c.paint(); [line(c, [(x, -384), (x, 384)], 2, (.3, .9, .9, .12)) for x in range(-474, 475, 60)]; [line(c, [(-474, y), (474, y)], 2, (.3, .9, .9, .12)) for y in range(-384, 385, 60)]
    g = (.35, .95, .95, .9); o = (1., .66, .25, .55); c.save(); c.translate(0, 50); box(c, -390, -250, 780, 520, 60, (.35, .95, .95, .13)); rr(c, -390, -250, 780, 520, 60); c.set_line_width(10); col(c, g); c.stroke(); line(c, [(-80, -250), (-80, -300), (80, -300), (80, -250)], 12, g)
    XY = [(-265, -90), (-60, 100), (150, -90), (285, 120)]
    box(c, -335, -190, 140, 190, 8, o); box(c, -272, -170, 14, 60, 3, g); box(c, -295, -147, 60, 14, 3, g); [box(c, -315, -80+i*24, 100, 9, 4, g) for i in range(3)]
    box(c, -78, 0, 36, 90, 18, o); box(c, -130, 82, 140, 50, 10, o); box(c, -136, 130, 152, 18, 4, g)
    for q, r in ((-1, -.2), (0, 0), (1, .2)): c.save(); c.translate(150+q*34, -90); c.rotate(r); box(c, -56, -84, 112, 168, 12, o); ell(c, 0, -14, 30, 30); c.set_line_width(6); col(c, g); c.stroke(); c.restore()
    box(c, 215, 50, 140, 140, 14, o); [box(c, 232+i*38, 96+k*34, 26, 20, 4, g) for i in range(3) for k in range(2)]; [box(c, -330, 130+i*36, 130, 30, 8, (.6, .95, .5, .4)) for i in range(3)]
    for i, (x, y) in enumerate(XY):
        q = back((t-a-.55-i*.2)/.28)
        if q > 0: ell(c, x, y, 62*q, 62*q, WHITE); ell(c, x, y, 52*q, 52*q, RED); text(c, num(i+1), x, y, 72*q+1, WHITE)
    c.restore(); y = -384+((t-a)*420) % 768; grad(c, 0, y-90, 0, y, [(0, (.4, 1, 1, 0)), (1, (.4, 1, 1, .5))]); c.rectangle(-474, y-90, 948, 90); c.fill(); box(c, -474, y-4, 948, 8, 4, (.8, 1, 1, .95)); badge(c, 0, -318, S['four'], hx('ffd23f'), back((t-a-.15)/.3), 0, min(60, int(60*720/max(720, twidth(S['four'], 60)))), NAVY)
def hold(c, t, i):
    p = math.sin(t*5)*12; L, R = ((-170, -330+p), (120, -120)), ((-120, -120), (170, -330+p)); return (L, R, L, R, ((-190, -330+p), (190, -330-p)), R)[i]
def scG(c, t): put(c, bg_studio()); dust(c, t); guide(c, 540, 1800, 1.12, t, ((-200, -300+14*math.sin(t*5)), (200, -300+14*math.sin(t*5+1.4))), look=(0, -.4)); u = t-SCS['G']; monitor(c, t, lambda: xrayview(c, t)); belt(c, t, 0-1.6*(1-eo(u/1.1)), 0)
def scP(c, t):
    n = 6; i = max([0]+[k for k in range(n) if t >= PAN[k]]); a, b = PAN[i], PAN[i+1]; put(c, bg_studio()); dust(c, t); guide(c, 540, 1800, 1.12, t, hold(c, t, i), look=(DX(.5) if i in (1, 3) else DX(-.5) if i in (0, 2) else 0, -.7 if (t*.7) % 2 > 1.1 else 0), tilt=.04*(1 if i % 2 else -1)); sw = eio((t-a)/.34)
    def draw():
        if sw < 1: c.save(); (xrayview(c, t) if i == 0 else PF[i-1](c, t, PAN[i-1], a)); c.restore(); x = lerp(-474, 474, sw); c.rectangle(-474 if not AR else -x, -384, x+474, 768); c.clip()
        c.save(); PF[i](c, t, a, b); c.restore()
        if i < 4: q = back((t-a-.12)/.3); ell(c, -400, -310, 66*q, 66*q, WHITE); ell(c, -400, -310, 56*q, 56*q, RED); q > .3 and text(c, num(i+1), -400, -310, 76*q, WHITE)
        if sw < 1: c.reset_clip() if False else None; box(c, DX(x)-9, -384, 18, 768, 6, (.55, 1, 1, .95)); glow(c, DX(x), 0, 300, CYAN, .5)
    monitor(c, t, draw); belt(c, t, i if i == 0 else i-1+eio((t-a)/.5), i+.33*clamp((t-lerp(a, b, .75))/.2))
def idcard(c, x, y, title, name, k, nk, t, letter, rot=0., jolt=0.):
    c.save(); c.translate(x+jolt, y); c.rotate(rot); shadow_box(c, -190, -250, 380, 500, 18, 16); box(c, -190, -250, 380, 500, 18, hx('fffefb') if letter else hx('dcebf7'))
    if letter: box(c, -14, -226, 28, 76, 5, RED); box(c, -38, -202, 76, 28, 5, RED); text(c, title, 0, -112, 40, NAVY, maxw=330); [box(c, -150, 70+i*34, (300, 270, 300)[i], 13, 6, hx('d5dde4')) for i in range(3)]; line(c, [(20, 205), (50, 180), (62, 212), (92, 178), (106, 208), (140, 192)], 6, hx('2f5fb0'))
    else: box(c, -190, -250, 380, 70, 18, k); text(c, title, 0, -214, 38, hx('ffcf5a'), maxw=320); c.save(); rr(c, -75, -166, 150, 116, 10); c.clip(); col(c, hx('b9d8ea')); c.paint(); person(c, 'father', 0, 84, .44, t*.3, .3, legs=False, seed=2); c.restore(); [text(c, 'IND<<<<<<<<<<<<<<<', 0, 180+i*36, 28, MUT, latin=True, maxw=330) if i else box(c, -150, 76, 300, 13, 6, hx('b4c8d8')) or box(c, -150, 110, 230, 13, 6, hx('b4c8d8')) for i in range(2)]
    box(c, -168, -28, 336, 78, 14, nk); text(c, name, 0, 11, 54, WHITE, latin=True); c.restore()
def pn1(c, t, a, b):
    m = at(9, .55); fix = at(9, .97); bad = clamp((t-m)/.15); ok = clamp((t-fix)/.15); grad(c, 0, -384, 0, 384, [(0, hx('fff0d6')), (1, hx('ffd9a8'))]); c.paint(); rays(c, 0, 0, t, WHITE, .18); u = t-a
    e = back((u-.25)/.4, 1.1); e2 = back((u-.55)/.4, 1.1); j = 7*math.sin(t*46) if bad > 0 and ok <= 0 and t < m+.6 else 0; nk = mix(mix(NAVY, RED, bad), GREEN, ok)
    idcard(c, DX(-228), 14+(1-e)*760, S['letter'], 'SAMIR' if ok < .5 else 'SAMEER', CYAN, nk, t, True, DX(-.04), j); idcard(c, DX(228), 14+(1-e2)*760, S['passp'], 'SAMEER', NAVY, nk, t, False, DX(.04), -j)
    if bad > 0:
        p = back((t-m)/.25) if ok <= 0 else back((t-fix)/.25); ell(c, 0, 4, 74*p, 74*p, WHITE); ell(c, 0, 4, 62*p, 62*p, GREEN if ok > 0 else RED); [line(c, [(-28*p, 4+q*13*p), (28*p, 4+q*13*p)], 12, WHITE) for q in (-1, 1)]
        if ok <= 0: line(c, [(20*p, 4-36*p), (-20*p, 4+36*p)], 12, WHITE)
    elif u > .9: v = clamp((t-a-.9)/max(.3, m-a-.9)); x = lerp(-230, 230, eio(v)); line(c, [(DX(x)+62, 86), (DX(x)+120, 146)], 26, hx('6b4129')); ell(c, DX(x), 24, 88, 88, (.8, .95, 1, .3)); ell(c, DX(x), 24, 88, 88); c.set_line_width(16); col(c, NAVY); c.stroke()
def pn2(c, t, a, b):
    m = at(10, .42); h = clamp((t-m)/.09); up = eo((t-m-.22)/.4); sx, sy = shake(t, m+.08, 16); c.translate(sx, sy); grad(c, 0, -384, 0, 384, [(0, hx('d2f3ee')), (1, hx('93d6cd'))]); c.paint(); rays(c, DX(210), 0, t, WHITE, .22)
    box(c, -440, -270, 880, 570, 26, NAVY); box(c, -424, -254, 420, 538, 14, hx('dcebf7')); box(c, 4, -254, 420, 538, 14, hx('faf7ec')); A, B = DX(-214), DX(214); c.save(); rr(c, A-150, -214, 300, 330, 16); c.clip(); col(c, hx('b9d8ea')); c.paint(); person(c, 'father', A, 330, .98, t, lerp(0, 1, h), legs=False, seed=2, look=(DX(.9), .2), shock=.6*h*(1-up), hands=((-130, 80), (130, 80))); c.restore(); [box(c, A-150, 150+i*38, 300-70*i, 16, 8, hx('b4c8d8')) for i in range(3)]
    if h > 0:
        c.save(); c.translate(B, 10); c.rotate(-.14); w = 356; k = hx('c8344a'); c.set_line_width(12); rr(c, -w/2, -120, w, 240, 24); col(c, k); c.stroke(); c.set_line_width(4); rr(c, -w/2+16, -104, w-32, 208, 14); c.stroke(); mv = S['mv'].split('|'); [text(c, x, 0, (-36 if len(mv) == 1 else -66+58*j), 60 if len(mv) == 1 else 50, k, maxw=w-60) for j, x in enumerate(mv)]; tick(c, 0, 50 if len(mv) == 1 else 64, 34 if len(mv) == 1 else 28, k, 15); c.restore()
        for i in range(14): z = i*2.4; v = clamp((t-m-.08)/.7); x, y = B+math.cos(z)*(150+190*v), 10+math.sin(z)*(110+160*v)+90*v*v; ell(c, x, y, 11*(1-v)+1, 11*(1-v)+1, (*hx(('ffd23f', 'e23d38', '16c8e0')[i % 3])[:3], 1-v))
    y = lerp(lerp(-250, -190+18*math.sin(t*7), 1), -30, h*h) if up <= 0 else lerp(-30, -900, up); c.save(); c.translate(B, y); box(c, -150, -10, 300, 74, 14, hx('6b4129')); box(c, -160, 56, 320, 26, 6, RED); box(c, -34, -150, 68, 150, 30, hx('8a5a3c')); ell(c, 0, -170, 66, 52, hx('a97450')); ell(c, -18, -186, 20, 12, (1, 1, 1, .35)); c.restore()
def pn3(c, t, a, b):
    grad(c, 0, -384, 0, 384, [(0, hx('86a6bd')), (1, hx('c3d7e2'))]); c.paint(); box(c, -480, 262, 960, 140, 0, hx('6f8798')); O = [a+.1, at(11, .28), at(11, .62)]; X = [DX(-330), DX(-30), DX(270)]; q = [back((t-o)/.32, 2.4) for o in O]; cov = [(X[i]+DX(58), -166, 148) for i in range(3) if q[i] > .5]; rain(c, t, cov, -420, 300, -480, 480, 60, hx('eaf5fb'), .75)
    for i, w in enumerate(('father', 'mother', 'son')):
        o = clamp((t-O[i])/.15); ell(c, X[i], 296, 110, 18, (0, 0, 0, .16)); person(c, w, X[i], 98, .52, t, lerp(-1, 1, o), hands=((-110, -40), (112, -205)) if not AR else ((-112, -205), (110, -40)), seed=(2, 3, 1)[i], look=(0, -.6*(1-o)), shock=.5*(1-o)); tk = X[i]+DX(58)+96
        umbrella(c, X[i]+DX(58), -166, 148, hx(COATS[i]), max(q[i], .05), S['visa'], pole=166, fs=62)
        if q[i] > .5: g = back((t-O[i]-.2)/.25); ell(c, tk, -272, 36*g, 36*g, WHITE); ell(c, tk, -272, 30*g, 30*g, GREEN); g > .2 and tick(c, tk, -272, 14*g, WHITE, 8)
    badge(c, 0, 330, S['own'], NAVY, back((t-at(11, .7))/.3), 0, 54)
def pn4(c, t, a, b):
    grad(c, 0, -384, 0, 384, [(0, hx('5cbcf0')), (1, hx('ffe9c4'))]); c.paint(); glow(c, DX(330), -270, 220, hx('fff2b0'), .9); ell(c, DX(330), -270, 52, 52, hx('ffe07a')); [cloud(c, (x-(t-a)*50) % 1200-600, y, .8) for x, y in ((200, -240), (760, -180), (1100, -290))]; box(c, -480, 210, 960, 190, 0, hx('63b67c'))
    s0, s1 = a+.35, max(a+1.8, at(12, .88)); p = clamp((t-s0)/(s1-s0))*6; X = [DX(-392+i*148) for i in range(6)]
    for i in range(6): g = clamp((p-i-.3)/.25); dip = 10*math.sin(g*math.pi); calendar(c, X[i], 178+dip, .64, num(i+1), 0, mix(hx('9aa9b6'), GREEN, g)); g > 0 and (ell(c, X[i]+46, 122+dip, 24*back(g), 24*back(g), GREEN), tick(c, X[i]+46, 122+dip, 11, WHITE, 6))
    px = DX(-560+min(p, 6)*148+20*(p >= 6)) if p < 6 else X[5]; hop = 26*abs(math.sin(p*math.pi*2)) if p < 6 else 50*abs(math.sin((t-s1)*7))*math.exp(-(t-s1)*1.4); y = -50-hop; st = math.sin(p*math.pi*4)*34 if p < 6 else 0
    for q in (-1, 1): line(c, [(px+q*26, y+90), (px+q*26+q*st, y+146)], 14, NAVY); ell(c, px+q*26+q*st+DX(8), y+150, 22, 12, RED)
    c.save(); c.translate(px, y); c.rotate(DX(.06)*math.sin(p*math.pi*2)); up = p >= 6
    for q in (-1, 1): line(c, [(q*78, 10), (q*122, -46-30*math.sin(t*12) if up else 24+26*math.sin(p*6.28+q))], 13, NAVY); ell(c, q*122, -46-30*math.sin(t*12) if up else 24+26*math.sin(p*6.28+q), 15, 15, WHITE)
    box(c, -84, -112, 168, 216, 18, hx('7c2f4b')); box(c, -84, -112, 16, 216, 8, hx('5b2136')); [(ell(c, q*32, -40, 20, 22, WHITE), ell(c, q*32+DX(6), -38, 9, 11, NAVY)) for q in (-1, 1)]; c.new_path(); c.arc(0, 0, 30, .25, math.pi-.25); c.set_line_width(9); c.set_line_cap(C.LINE_CAP_ROUND); col(c, hx('ffcf5a')); c.stroke(); text(c, S['passp'], 4, 68, 26, hx('ffcf5a'), maxw=132); c.restore()
    badge(c, 0, 326, S['six'], NAVY, back((t-at(12, .55))/.3), 0, 60)
def pn5(c, t, a, b):
    m = at(13, .57); gl = eio((t-m)/.4); grad(c, 0, -384, 0, 384, [(0, hx('dfe9fb')), (1, hx('b5cdf2'))]); c.paint(); e = back((t-a-.05)/.35, 1.1); c.save(); c.scale(e, e); shadow_box(c, -420, -290, 840, 500, 28, 18); box(c, -420, -290, 840, 500, 28, WHITE); box(c, -420, -290, 840, 100, 28, hx('dbe3ec')); box(c, -420, -220, 840, 30, 0, hx('dbe3ec')); box(c, -390, -270, 780, 62, 31, WHITE)
    ell(c, -356, -239, 20, 20, GREEN); tick(c, -356, -239, 9, WHITE, 5); text(c, 'indianvisaonline.gov.in', -318, -239, 46, GREEN, True, 'l', latin=True, maxw=660)
    typ = clamp((t-a-.5)/1.6); [(box(c, -370, -160+i*86, 460, 60, 14, hx('eef3f8')), box(c, -350, -140+i*86, 420*clamp(typ*3-i)+1, 20, 10, hx('8fa6bd')), (typ*3-i >= 1) and tick(c, 128, -130+i*86, 16, GREEN, 9)) for i in range(4 if False else 3)]; box(c, -370, 104, 260, 70, 35, GREEN if typ >= 1 else hx('b4c0cb')); tick(c, -240, 139, 18, WHITE, 10); c.save(); rr(c, 200, -160, 180, 220, 14); c.clip(); col(c, hx('cfe6f2')); c.paint(); person(c, 'mother', 290, 165, .52, t, .8, legs=False, seed=3); c.restore(); c.restore()
    badge(c, 0, 296, S['off'], GREEN, back((t-at(13, .3))/.3)*(1-gl), 0, 60)
    # fake sites pop up and are thrown out
    for i, (x, y, r) in enumerate(((-250, 20, -.08), (210, 110, .07), (30, -60, -.03))):
        t0 = a+.75+.32*i; q = back((t-t0)/.2); f = max(0, t-t0-.62)
        if q <= 0 or f > .7: continue
        c.save(); c.translate(DX(x)+DX((-1, 1, 1)[i]*500*f), y+f*120-300*f+1500*f*f); c.rotate(r+f*4*(-1, 1, 1)[i]); c.scale(q, q); shadow_box(c, -170, -90, 340, 180, 16, 10); box(c, -170, -90, 340, 180, 16, hx('fff3d0')); box(c, -170, -90, 340, 46, 16, RED); text(c, 'VISA 100% !!!', 0, 14, 42, RED, latin=True, maxw=290); box(c, -80, 46, 160, 28, 14, MARI); t-t0 > .4 and cross(c, 0, 0, 70*back((t-t0-.4)/.15), RED, 26); c.restore()
    if gl > 0:
        c.save(); c.translate(0, (1-gl)*800); col(c, (.08, .14, .23, .55*gl)); c.rectangle(-480, -1200, 960, 1600); c.fill(); ell(c, 0, -40, 236, 236, WHITE); c.save(); c.new_path(); c.arc(0, -40, 220, 0, 6.2832); c.clip(); col(c, hx('4fb3e0')); c.paint()
        for i in range(9): x = ((i*190+t*120) % 860)-430; y = -40+(-120, 60, -20, 130, -150, 20, 100, -70, 150)[i]; [ell(c, x+dx, y+dy, rx, ry, hx('6cc48a')) for dx, dy, rx, ry in ((0, 0, 84, 52), (50, 34, 50, 40), (-46, 26, 44, 30))]
        c.restore(); [(line(c, [(x, y), (x, y-62)], 8, NAVY), box(c, x, y-96+4*math.sin(t*8+i), 74, 44, 6, hx(k)), text(c, ('A', 'B', 'C')[i] if LATD else ('أ', 'ب', 'ج')[i] if AR else ('ক', 'খ', 'গ')[i], x+37, y-74+4*math.sin(t*8+i), 32, WHITE)) for i, (x, y, k) in enumerate(((-150, -70, 'e23d38'), (20, -150, 'd98f1f'), (90, 40, '7c2f4b')))]
        c.restore(); badge(c, 0, 286, S['country'], hx('ffd23f'), back((t-m-.3)/.3), 0, min(58, int(58*780/max(780, twidth(S['country'], 58)))), NAVY)
def pn6(c, t, a, b):
    grad(c, 0, -384, 0, 384, [(0, hx('ffe3c2')), (1, hx('ffc99a'))]); c.paint(); box(c, -440, -350, 880, 520, 34, NAVY); G = [at(14, .45+.2*i) for i in range(3)]
    for i, w in enumerate(('father', 'mother', 'son')):
        y = -266+i*175; g = clamp((t-G[i])/.3); done = g > .5; face(c, w, DX(-345), y+2, 62, t, lerp(-.5, 1, g), 0, (2, 3, 1)[i], ring=GREEN if done else MARI); sw_ = DX(100); flap(c, sw_, y, 640, 136, S['ok'] if done else S['wait'], g if 0 < g < 1 else 0, 74, hx('7dffb0') if done else hx('ffcf5a'), '0f5c3a' if done else '22304a', 440, latin=False); X = DX(368); done and (ell(c, X, y, 34, 34, GREEN), tick(c, X, y, 16, WHITE, 9)); done or text(c, '…' if False else '', X, y, 30, WHITE)
    al = clamp((t-G[2]-.3)/.2)
    for i, (x, k) in enumerate(((-200, RED), (0, hx('17818f')), (200, hx('e8a33a')))): j = (60*abs(math.sin((t-G[2])*8+i))*al) or 5*abs(math.sin(t*6+i*2)); suitcase(c, x, 372-j, .62, k, .05*math.sin(t*7+i)); [ell(c, x+q*17, 372-j-104, 11, 13, WHITE) or ell(c, x+q*17, 372-j-108, 5, 6, NAVY) for q in (-1, 1)]
PF = [pn1, pn2, pn3, pn4, pn5, pn6]
# ---------------------------------------------------------------- H: together
def scH(c, t):
    u = t-SCS['H']; c.save(); zoom(c, 1.06-.03*clamp(u/3), 540, 950, dy=5*math.sin(t*3)); put(c, bg_cabin()); ph = u*1.1
    for i, x in enumerate((190, 540, 890)):
        box(c, x-138, 484, 276, 330, 110, hx('c6d5e0')); c.save(); rr(c, x-116, 506, 232, 286, 92); c.clip(); grad(c, 0, 500, 0, 800, [(0, hx('4fb3ec')), (1, hx('d8f3fb'))]); c.paint(); [cloud(c, (k*330+400-u*170) % 1400-160, 700+30*(k % 2), .8) for k in range(4)]
        if i == 2: bird(c, x-6+14*math.sin(t*3), 640+16*math.sin(t*5), 1.15, t, 1, -1)
        c.restore()
    for x in (190, 540, 890): box(c, x-158, 770, 316, 690, 60, hx('2f6f94')); box(c, x-118, 744, 236, 120, 44, hx('3f86ae')); box(c, x-150, 1200, 300, 250, 40, hx('3a7da3'))
    chew = lambda s: .5+.5*math.sin(t*13+s); g = [clamp((u-.7-.55*i)/.5) for i in range(2)]; f_, s_ = MX(190), MX(890)
    eat = [g[0] >= 1, g[1] >= 1]; person(c, 'father', f_, 1180, .82, t, 1, talk=.5*chew(0)*eat[0], hands=((-90, 0), (90, -150)) if not AR else ((-90, -150), (90, 0)), sit=True, look=(DX(.8), .3), seed=2); person(c, 'son', s_, 1180, .84, t, 1, talk=.5*chew(2)*eat[1], hands=((-100, -160), (90, 0)) if not AR else ((-90, 0), (100, -160)), sit=True, look=(DX(-.8), .3), seed=1)
    a1 = math.sin(clamp((u-.4)/.5)*math.pi); a2 = math.sin(clamp((u-.95)/.5)*math.pi); person(c, 'mother', 540, 1180, .84, t, 1, hands=((lerp(-66, -170, a2 if AR else a1), lerp(-60, -190, a2 if AR else a1)), (lerp(66, 170, a1 if AR else a2), lerp(-60, -190, a1 if AR else a2))), sit=True, look=(DX(-.7 if u < .95 else .7 if u < 1.7 else 0), .2), seed=3); tins(c, 540, 1256, .78, 3, t, 1.2); badge(c, 540, 1290, S['snack'], hx('e8872e'), back((u-.25)/.3), -.04, 46)
    for i, tx in enumerate((f_, s_)):
        if 0 < g[i] < 1: x = lerp(540, tx, g[i]); y = lerp(1030, 905, g[i])-190*math.sin(g[i]*math.pi); ell(c, x, y, 34, 28, hx('d98f3f')); ell(c, x-6, y-10, 18, 8, hx('f3c27a'))
        if g[i] >= 1 and u < 4: [ell(c, tx+18*math.cos(z)*(1+(u*2) % 1), 915+18*math.sin(z)*(1+(u*2) % 1)+20*((u*2) % 1), 5, 5, hx('d98f3f')) for z in (0, 1.2, 2.4, 3.6)]
    for i, x in enumerate((f_, 540, s_)): e = back((u-.1-.14*i)/.3); c.save(); c.translate(x, 454); c.scale(e, e); w = twidth(S['visa'], 44)+126; box(c, -w/2-6, -46, w+12, 92, 46, WHITE); box(c, -w/2, -40, w, 80, 40, GREEN); d = 1 if AR else -1; tick(c, d*(w/2-44), 0, 17, WHITE, 9); text(c, S['visa'], -d*24, 0, 44, WHITE); c.restore()
    c.restore()
# ---------------------------------------------------------------- K: the bridge
def scK(c, t):
    u = t-SCS['K']; put(c, bg_sky()); [cloud(c, (x+t*sp) % 1300-110, y, s) for x, y, s, sp in ((100, 250, 1.1, 22), (620, 180, .8, 34), (980, 330, .9, 16))]; q = -1 if AR else 1; dk = 860
    grad(c, 0, 880, 0, 1200, [(0, hx('4fb3e0')), (1, hx('2f86b8'))]); c.rectangle(0, 900, W, 330); c.fill(); [line(c, [((x+t*40*(1+y % 3)) % 1200-60, y), ((x+t*40*(1+y % 3)) % 1200, y)], 7, (1, 1, 1, .5)) for x in range(0, 1200, 170) for y in (985, 1050, 1120)]
    for x, r in ((-10, 250), (1090, 270)): ell(c, x, 1090, r, 240, hx('63b67c'))
    hospital(c, MX(960), 862, .86, hx('5fa8c9'), back((u-.05)/.4), 4); hs = back((u-.05)/.4); c.save(); c.translate(MX(105), 862); c.scale(hs, hs); box(c, -86, -150, 172, 150, 8, hx('ffe3c2')); poly(c, [(-116, -146), (0, -246), (116, -146)], hx('d64541')); box(c, -26, -84, 52, 84, 6, hx('8a5a3c')); box(c, 38, -110, 36, 36, 4, hx('8fd0f0')); c.restore()
    g = eo((u-.1)/.6); box(c, 270, dk-330*g, 50, 330*g+250, 16, CYAN); box(c, 760, dk-330*g, 50, 330*g+250, 16, CYAN); c.new_path(); c.move_to(MX(150), dk); c.curve_to(MX(360), dk-420*g, MX(720), dk-420*g, MX(930), dk); c.set_line_width(26); c.set_line_cap(C.LINE_CAP_ROUND); col(c, MARI); c.stroke(); [line(c, [(x, dk), (x, dk-lerp(0, 1, g)*300*math.sin((x-150)/780*math.pi)**.8)], 6, (1, 1, 1, .85)) for x in range(230, 900, 80)]; box(c, 40, dk-4, 1000, 40, 14, NAVY)
    w = clamp((t-T[16]-.1)/(E[16]-T[16]+.2))
    for i, (who, sd) in enumerate((('father', 2), ('mother', 3), ('son', 1))):
        x = lerp(-60, 720, w)+i*92+60; bob = 12*abs(math.sin(t*8+i*1.3)); person(c, who, MX(x), dk-150-bob, .38, t, 1, hands=((-110, -60+40*math.sin(t*8+i)), (110, -60-40*math.sin(t*8+i))), seed=sd, look=(DX(.8), 0))
    suitcase(c, MX(lerp(-60, 720, w)-10), dk-2, .36, RED, DX(-.2))
    for i, (s, tt, y) in enumerate(((S['s1'], .34, 400), (S['s2'], .76, 290))):
        e = back((t-at(16, tt))/.3); x = MX(310+390*i); fs = min(46, int(46*380/max(380, twidth(s, 46)))) if e > 0 else 46
        if e > 0: c.save(); c.translate(x, 0); [line(c, [(z, 400), (z, 440)], 6, NAVY) for z in (-90, 90)] if False else None; c.restore(); badge(c, x, y+6*math.sin(t*3+i), s, GREEN if i == 0 else hx('17818f'), e, (-.04, .04)[i], fs, pad=26)
    c.rectangle(0, 1190, W, 730); grad(c, 0, 1190, 0, 1920, [(0, hx('63b67c')), (1, hx('3f9460'))]); c.fill(); guide(c, 540, 1840, 1.2, t, ((-200, -320+12*math.sin(t*5)), (200, -320+12*math.sin(t*5+1.5))), mood=1, look=(0, -.4 if (t*.7) % 2 > 1.2 else 0))
SCN.update(A=scA, B=scB, C=scC, D=scD, E=scE, F=scF, G=scG, P=scP, H=scH, K=scK, I=endcard)
# ---------------------------------------------------------------- sound
def s_buzz(d=.5): x = tt_(d); return np.sign(np.sin(2*np.pi*118*x))*.5*np.minimum(1, x*60)*np.minimum(1, (d-x)*30)*(.7+.3*np.sign(np.sin(2*np.pi*9*x)))
def s_rain(d=3.): x = tt_(d); n = noise(x); return (n-lp(n, 9))*.5*np.minimum(1, x*4)*np.minimum(1, (d-x)*4)
def s_flap(): x = tt_(.05); n = noise(x); return lp(n, 4)*np.exp(-x*90)*1.4
def s_chirp(): x = tt_(.16); return np.sin(2*np.pi*(2300*x+5200*x*x))*np.exp(-x*14)
def s_boing(): x = tt_(.35); return np.sin(2*np.pi*(180*x+260*x*x+3*np.sin(2*np.pi*13*x)/13))*np.exp(-x*7)
MUSIC += [(0, SCS['C'], 'soft'), (SCS['C'], SCS['F']-.05, 'tense'), (SCS['F'], END-.9, 'pop')]
FX += [('pop', .2, .5), ('pop', .6, .5, 640), ('thud', M0+.1, 1.), ('buzz', M0+.14, .16), ('pop', T[1]+.35, .5, 420), ('pop', T[1]+.45, .5, 480), ('pop', T[1]+.55, .5, 540)]
m2 = at(2, .5); FX += [('boing', SCS['B']+.05+i*.507, .22) for i in range(8) if SCS['B']+.05+i*.507 < m2+.2]+[('ding', T[2]+.6, .16, 90), ('thud', m2+.42, 1.), ('pop', m2+.6, .5, 300)]
FX += [('thud', at(3, .72)+.06, 1.), ('buzz', at(3, .72)+.12, .14, .4)]
s0 = at(5, .12); FX += [('rain', SCS['D'], .10, SCS['E']-SCS['D']), ('pop', s0+.05, .9, 300), ('whoosh', s0-.05, .5), ('thud', s0+1.18, .5), ('boing', s0+1.2, .3)]+[('wah', s0+.45+i*.24, .08, m, d) for i, (m, d) in enumerate(((58, .22), (56, .22), (54, .5)))]
FX += [('plane', SCS['E']+.1, .5, min(2.6, SCS['F']-SCS['E'])), ('chirp', SCS['E']+1.4, .22), ('chirp', SCS['E']+1.62, .2), ('chirp', SCS['E']+2.3, .2)]
r0, r1 = SCS['F']+.55, SCS['G']-.6; FX += [('flap', lerp(r0, r1, i/22), .6) for i in range(23)]+[('scratch', SCS['F'], .35), ('ding', r1+.05, .2, 91)]
FX += [('pop', SCS['G']+.55+i*.2, .6, 480+90*i) for i in range(4)]
for i, a in enumerate(PAN[:6]): FX += [('whoosh', a, .38, .34)]+([('ding', a+.14, .15, 84+i*2)] if i < 4 else [])
FX += [('buzz', at(9, .55), .12, .3), ('ding', at(9, .97)+.03, .25, 93), ('thud', at(10, .42)+.06, 1.), ('ding', at(10, .42)+.3, .14, 88)]+[('pop', o+.02, .7, 380+80*i) for i, o in enumerate((PAN[2]+.1, at(11, .28), at(11, .62)))]
p0, p1 = PAN[3]+.35, max(PAN[3]+1.8, at(12, .88)); FX += [('pop', lerp(p0, p1, (i+.45)/6), .4, 420+60*i) for i in range(6)]+[('ding', p1, .2, 96)]
FX += [('pop', PAN[4]+.75+.32*i, .5, 700) for i in range(3)]+[('thud', PAN[4]+1.17+.32*i, .55) for i in range(3)]+[('whoosh', at(13, .57), .35)]
for i in range(3): g = at(14, .45+.2*i); FX += [('flap', g+k*.07, .7) for k in range(4)]+[('ding', g+.22, .18, 86+4*i)]
FX += [('pop', SCS['H']+.12+.14*i, .4, 600+80*i) for i in range(3)]+[('whoosh', SCS['H']+.7+.55*i, .2, .4) for i in range(2)]+[('chirp', SCS['H']+1.9, .18), ('chirp', SCS['H']+2.1, .16)]
FX += [('pop', at(16, .34), .5, 520), ('pop', at(16, .76), .5, 620)]+[('ding', SCS['I']+.25+i*.07, .12, m) for i, m in enumerate((84, 88, 91, 96))]+[('whoosh', T[17]+.6, .35, .8)]

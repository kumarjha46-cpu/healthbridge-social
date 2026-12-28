# The cheaper hospital cost them more. Scenes A-I, see story.json for the words.
SCS = dict(SC)
ASK = ['icu', 'knee', 'pill', 'cal']
PAN = [T[11]-.16, T[12]-.16, T[13]-.16, T[14]-.16, T[15]-.16, T[16]-.14]
def scA(c, t):
    c.save(); sx, sy = shake(t, T[1]+.35, 22); zoom(c, 1.05+.008*t, dx=sx, dy=sy); put(c, bg_room()); hit = clamp((t-T[1]-.3)/.18); put(c, bg_sofa())
    pick = eio((t-1.05)/.4); m = lerp(.8, -.8, hit)
    h1, _ = person(c, 'father', 850, 1250, .8, t, m, hands=((-60, 60), (75, 20)), sit=True, look=(-.6, -.6), shock=hit, seed=2);
    _, h = person(c, 'father', 850, 1250, .8, t, m, hands=((-60, 60), (75, 20)), sit=True, look=(-.6, -.6), shock=hit, seed=2) if False else (h1, _); stick(c, h, 1490)
    person(c, 'son', 230, 1250, .8, t, m, hands=((-90, 30), (lerp(120, 170, pick), lerp(-200, -330, pick))) if hit < .5 else ((-105, -395), (105, -395)), sit=True, look=(.7, -.7), shock=hit, seed=1); c.restore()
    b = math.sin(t*3)*8; ap = eo((t+.35)/.35)
    if pick < 1: paper(c, 690, 672+b+pick*900, 240, 316, .06+pick*.8, S['est'], [None]*4, (S['tot'], '₹ ₹ ₹'), head=MARI)
    ax, ay, asz = lerp(398, 540, pick), lerp(672, 745, pick)-b, lerp(1, 1.42, pick)*(1+.07*math.sin(hit*math.pi)); paper(c, ax, ay, 250, 330, lerp(-.06, -.02, pick)+hit*.03*math.sin(t*40)*(1-clamp((t-T[1]-.5)/.5)), S['est'], [None]*4, (S['tot'], '₹' if hit < .5 else '₹ ₹ ₹ ₹', MARI if hit < .5 else hx('ff8f87')), sc=asz, head=GREEN if hit < .5 else RED)
    if hit < .5: badge(c, ax-6, ay-asz*165-8, S['cheap'], GREEN, back((t-.35)/.25)*(.72+.2*pick), -.07)
    if hit > 0:
        u = t-T[1]-.3
        for i in range(12): a = -math.pi*(.12+.76*((i*.618) % 1)); v = 620+90*(i % 4); x = ax+math.cos(a)*v*u; y = ay+math.sin(a)*v*u+900*u*u; coin(c, x, y, 34, t*9+i)
    y0 = 250; shadow_box(c, 70, 168, 940, 262, 40, 14); box(c, 70, 168, 940, 262, 40, WHITE); text(c, S['h1'], 540, 238, 84 if not AR else 88, NAVY, maxw=860); p = 1+.06*math.sin(clamp((t-T[1])/.3)*math.pi); text(c, S['ill'], 540, 1660, 34, (1, 1, 1, .8), False); w = min(twidth(S['h2'], 88), 820)+70; c.save(); c.translate(540, 354); c.scale(p, p); box(c, -w/2, -58, w, 116, 26, RED); text(c, S['h2'], 0, 0, 84, WHITE, maxw=800); c.restore()
def scB(c, t):
    u = t-SCS['B']; c.save(); zoom(c, 1.5+.03*u, 540, 900); put(c, bg_room()); c.restore(); rays(c, 560, 1180, t, hx('fff3c0'), .22);
    person(c, 'father', 800, 1500, 1.18, t, 1, hands=((-120, -20), (150, -290)), look=(-.7, .3), seed=2, thumbs=True); person(c, 'son', 300, 1500, 1.3, t, 1, hands=((-70, -80), (180, -150)), look=(.7, .5), seed=1)
    paper(c, 560, 1235+math.sin(t*2.5)*6, 330, 430, -.04+.02*math.sin(t*2), S['est'], [None]*4, (S['tot'], '₹ ₹'), head=GREEN)
    for i, (k, tt) in enumerate(((S['p1'], .42), (S['p2'], .7))): badge(c, 330+i*420, 400+math.sin(t*3+i)*8, k, GREEN if i == 0 else hx('17818f'), back((t-lerp(T[2], E[2], tt))/.25)*1.05, -.05+.1*i, 62)
    for i in range(16): a = i*2.4; r = 200+((t*220+i*97) % 460); al = 1-(r-200)/460; x, y = 560+math.cos(a)*r, 1180+math.sin(a)*r*1.1; poly(c, [(x, y-16), (x+5, y-5), (x+16, y), (x+5, y+5), (x, y+16), (x-5, y+5), (x-16, y), (x-5, y-5)], (*hx('ffd23f')[:3], al))
def scC(c, t):
    dg = clamp((t-T[4])/(T[8]-T[4])); c.save(); sx = sy = 0
    for i in range(4): a, b = shake(t, T[4+i], 26); sx += a; sy += b
    k8 = eo((t-T[8]+.1)/.6); zoom(c, 1.07+.03*dg, dx=sx, dy=sy); put(c, bg_hall(False)); c.set_source_surface(bg_hall(True), 0, 0); c.paint_with_alpha(dg)
    pops = [back((t-T[4+i]+.05)/.24) if t > T[4+i]-.05 else 0 for i in range(4)]; L0 = 220*eo((t-SCS['C'])/.5); Ln = L0+sum(150*eo((t-T[4+i]+.12)/.3) for i in range(4)); y0 = 405; sh = clamp((t-T[4])/.2); m = lerp(.6, -1, sh)
    look = (.5, -.8+.5*dg); jump = [40*math.sin(clamp((t-T[4+i])/.3)*math.pi) for i in range(4)]; j = sum(jump)
    _, h = person(c, 'father', 872+14*dg, 1165-j*.7, .68, t, m, hands=((-90, -60), (70, 60)) if sh < .5 else ((-70, -330), (70, 60)), look=(-look[0], look[1]), shock=sh*(1-.75*k8), seed=2, tilt=.07*dg); stick(c, h, 1440)
    person(c, 'son', 205-14*dg, 1165-j, .7, t, m, hands=((-90, -20), (95, -40)) if sh < .5 else ((-100, -400), (100, -400)) if k8 < .5 else ((-80, 0), (85, 0)), look=look, shock=sh*(1-.75*k8), seed=1, tilt=-.05*dg)
    # bill strip
    c.save(); wv = [math.sin(t*5+i*.7)*5 for i in range(12)]; xx = 540; ww = 235; n = 24; pl = [(xx-ww+wv[int(i/n*11)]*i/n, y0+Ln*i/n) for i in range(n+1)]; pr = [(xx+ww+wv[int(i/n*11)]*i/n, y0+Ln*i/n) for i in range(n+1)]
    poly(c, [(p[0]+14, p[1]+16) for p in pl]+[(p[0]+14, p[1]+16) for p in pr[::-1]], (0, 0, 0, .12)); poly(c, pl+pr[::-1], hx('fffefa')); yb = y0+Ln; box(c, xx-ww-10, yb-20, 2*ww+20, 62, 31, hx('e9e4d8')); c.save(); c.translate(xx+ww+2, yb+11); c.rotate(Ln*.03); ell(c, 0, 0, 30, 30, hx('fffefa')); c.new_sub_path(); [c.line_to(math.cos(a)*a*2.1, math.sin(a)*a*2.1) for a in np.linspace(0, 12, 40)]; c.set_line_width(4); col(c, hx('b8b09d')); c.stroke(); c.restore()
    text(c, S['tot'], xx+(ww-34 if AR else -ww+34), y0+92, 40, MUT, False, 'r' if AR else 'l'); text(c, '₹'+' ₹'*int(round(1+1.0*sum(p > .4 for p in pops))), xx+(-ww+34 if AR else ww-34), y0+92, 44, GREEN if dg == 0 else RED, True, 'l' if AR else 'r', latin=True); line(c, [(xx-ww+30, y0+136), (xx+ww-30, y0+136)], 4, hx('d9dde2'))
    for i in range(4):
        if pops[i] <= 0: continue
        y = y0+210+150*i-20; c.save(); c.translate(xx, y); q = pops[i]; c.scale(q, q); d = 1 if AR else -1; box(c, d*(ww-60)-46, -50, 92, 100, 20, hx('eaf4f8')); icon(c, ICON[i], d*(ww-60), 0, .72, t); text(c, S['items'][i], d*(ww-118), -26, 42, INK, True, 'r' if AR else 'l', maxw=330); ew = twidth(S['ex'], 34)+36; c.save(); c.translate(d*(ww-118)-d*ew/2, 30); c.rotate(-.05); box(c, -ew/2, -25, ew, 50, 12, RED); text(c, S['ex'], 0, 0, 34, WHITE); c.restore(); c.restore()
    c.restore(); shadow_box(c, 250, 300, 580, 120, 26, 12); box(c, 250, 300, 580, 120, 26, NAVY); box(c, 285, 396, 510, 14, 7, hx('0a1424')); text(c, S['bill'], 540, 350, 62, WHITE); ell(c, 790, 335, 10, 10, RED if int(t*6) % 2 else hx('5a1b1b'))
    if k8 > 0:   # paper pile
        for r in range(3):
            y = 1500-90*r*k8+(1-k8)*500; c.move_to(-40, y+60)
            for i in range(28): c.curve_to(-40+i*42+14, y-34+18*math.sin(i*1.7+r), -40+i*42+28, y+34+18*math.sin(i*2.3+r), -40+(i+1)*42, y+6*math.sin(i+t*2+r))
            c.line_to(1140, 1960); c.line_to(-40, 1960); c.close_path(); col(c, shade(hx('fffaf0'), .90+.05*(2-r) if False else 1-.05*(2-r))); c.fill_preserve(); c.set_line_width(4); col(c, hx('d8cfbd')); c.stroke()
    c.restore(); text(c, S['ill'], 540, 1660, 34, (.13, .19, .29, .75), False)
def scD(c, t):
    t0 = SCS['D']; u = t-t0; d = SCS['E']-t0; hold = .5
    r = clamp((u-hold)/(d-hold-.12)); tt = lerp(SCS['D']-.05, .1, eio(r)); (scC if tt >= SCS['C'] else scB if tt >= SCS['B'] else scA)(c, tt)
    c.set_source_rgba(.05, .1, .2, .45); c.paint(); FR['vhs'] = u > hold
    if u > hold:
        for i in range(3): yy = (t*1500+i*640) % H; box(c, 0, yy, W, 60, 0, (1, 1, 1, .14))
        q = 1+.05*math.sin(t*30); c.save(); c.translate(540, 520); c.scale(q, q); [poly(c, [(-150+i*130+120, -70), (-150+i*130, 0), (-150+i*130+120, 70)], WHITE) for i in range(2)]; c.restore(); text(c, S['rew'], 540, 670, 84, WHITE, stroke=8, sk=NAVY)
    e = back(u/.32, 1.4); guide(c, 540, 1890+(1-e)*1100, 1.5, t, ((-170, -60), (230, -330+12*math.sin(t*8))), mood=.3, palm=True)
def icons4(c, t, y, t0, cur=-1):
    for i in range(4):
        q = back((t-t0-i*.17)/.28); x = 540+(1 if AR else -1)*(375-250*i)
        if q <= 0: continue
        c.save(); c.translate(x, y+math.sin(t*3+i)*7); c.scale(q, q); shadow_box(c, -108, -125, 216, 250, 36, 14); box(c, -108, -125, 216, 250, 36, WHITE); icon(c, ASK[i], 0, 22, 1.12, t); ell(c, 0, -128, 42, 42, RED); text(c, num(i+1), 0, -128, 52, WHITE); c.restore()
def scE(c, t):
    put(c, bg_studio()); rays(c, 540, 1000, t, CYAN, .07); dust(c, t); t0 = SCS['E']; badge(c, 540, 300, S['four'], NAVY, back((t-t0-.1)/.3), 0, 66); icons4(c, t, 610, T[10]+.9*(E[10]-T[10])-.75)
    guide(c, 540, 1690, 1.38, t, ((-210, -300+14*math.sin(t*5)), (210, -300+14*math.sin(t*5+1.4))), look=(0, -.35), legs=False); box(c, 0, 1700, W, 260, 0, hx('9fe0e0')); box(c, 120, 1640, 840, 90, 30, WHITE); box(c, 120, 1700, 840, 260, 0, hx('e7f7f7'))
def pan1(c, t, a, b):
    m = lerp(T[11], E[11], .56); icu = eio((t-m)/.35); grad(c, 0, -400, 0, 400, [(0, mix(hx('fff0d6'), hx('b9d9ec'), icu)), (1, mix(hx('ffdcb0'), hx('7fb3d1'), icu))]); c.paint(); box(c, -480, 205, 960, 200, 0, mix(hx('d9a878'), hx('5f86a3'), icu))
    if icu < 1: c.save(); c.translate(-300, -150-icu*400); box(c, -90, -110, 180, 200, 12, WHITE); box(c, -78, -98, 156, 176, 6, hx('8fd0f0')); ell(c, 30, -50, 26, 26, hx('ffe07a')); line(c, [(0, -98), (0, 78)], 8, WHITE); c.restore()
    if icu > 0:
        c.save(); c.translate(-300, -190-(1-icu)*400); box(c, -130, -90, 260, 170, 20, NAVY); ecg(c, -112, 0, 224, 48, t, hx('5ff0a0'), 7); c.restore(); X = 60; line(c, [(X, -330-(1-icu)*300), (X, 220)], 10, hx('dfe8ee')); box(c, X-34, -320-(1-icu)*300, 68, 100, 16, (.75, .93, 1, .95)); box(c, X-34, -275-(1-icu)*300+8*math.sin(t), 68, 55, 14, hx('5cc6e8')); u = (t*1.4) % 1; ell(c, X, -205+u*50, 6, 9, hx('5cc6e8'))
    # bed
    box(c, -440, 40, 36, 250, 10, hx('8aa0b3')); box(c, 390, 110, 30, 180, 10, hx('8aa0b3')); box(c, -420, 200, 830, 40, 14, hx('b8c8d6')); box(c, -410, 130, 810, 80, 26, WHITE); box(c, -400, 70, 190, 80, 34, hx('dfeaf2'))
    c.save(); c.translate(60, 92); c.rotate(-math.pi/2); person(c, 'father', 0, 0, .74, t*.6, .2-.5*icu, seed=2, legs=False, hands=((-60, -40), (60, -40))); c.restore()
    c.move_to(-120, 170); c.curve_to(-120, 20, -60, 10+4*math.sin(t*2), 40, 20); c.curve_to(200, 0, 330, 40, 395, 80); c.line_to(400, 190); c.line_to(-120, 190); c.close_path(); col(c, mix(hx('f08a5d'), hx('2f9fb3'), icu)); c.fill(); box(c, -128, 40, 40, 150, 18, WHITE)
    base = m if t >= m else a+.2; k = max(0, (t-base)/.36); n = int(k)+1; last = 3 if t >= m else 5; done = n > last; calendar(c, 330, -190, 1.25, QM if done else num(n), 0 if done else k % 1, hx('2f7fb0') if t >= m else RED, S['day'])
    badge(c, -20, 325, S['icu'] if t >= m else S['room'], hx('1f6f9f') if t >= m else hx('d4693c'), .7+.25*back((t-(m if t >= m else a))/.3), 0, 60)
def pan2(c, t, a, b):
    grad(c, 0, -400, 0, 400, [(0, hx('d6f1f5')), (1, hx('a5d8e2'))]); c.paint(); rays(c, 0, -40, t, WHITE, .16); u = (t-a-.25)
    d1, d2, d3 = back(u/.4, 1.2), back((u-.35)/.4, 1.2), eo((u-.8)/.3); cl = clamp((u-1.05)/.35)
    for q in (-1, 1): c.move_to(q*150, -420); c.curve_to(q*140, -200, q*185, -90, q*170, -30); c.curve_to(q*190, 60, q*130, 200, q*120, 420); c.line_to(0, 420); c.line_to(0, -420); c.close_path(); col(c, (.93, .7, .55, .55)); c.fill()
    bone(c, 0, -175-20*(1-cl), 150, 1); bone(c, 0, 165+20*(1-cl), 150, -1)
    y1 = -110-20*(1-cl)-(1-d1)*420; c.move_to(-112, y1-26); c.curve_to(-118, y1+72, -40, y1+92, 0, y1+46); c.curve_to(40, y1+92, 118, y1+72, 112, y1-26); c.curve_to(84, y1+20, 40, y1+22, 0, y1-2); c.curve_to(-40, y1+22, -84, y1+20, -112, y1-26); c.close_path(); grad(c, -110, 0, 110, 0, [(0, hx('7f93a6')), (.35, hx('eef4f8')), (.7, hx('a9bac9')), (1, hx('6f8397'))]); c.fill()
    y2 = 62+20*(1-cl)+(1-d2)*420; box(c, -118, y2, 236, 26, 10, hx('8b9fb2')); box(c, -118, y2, 236, 9, 5, hx('dfe8ef')); poly(c, [(-22, y2+24), (22, y2+24), (12, y2+110), (-12, y2+110)], hx('8b9fb2')); x3 = (1-d3)*-560; box(c, -108+x3, 22+8*(1-cl), 216, 38, 16, CYAN); box(c, -108+x3, 22+8*(1-cl), 216, 12, 6, hx('8fecf7'))
    if 0 < cl < 1: ell(c, 0, 20, 120+260*cl, 60+200*cl); c.set_line_width(16*(1-cl)); col(c, WHITE); c.stroke()
    toggles(c, t, a, S['inc'], 320, b)
def pan3(c, t, a, b):
    grad(c, 0, -400, 0, 400, [(0, hx('ffeccb')), (1, hx('ffd59a'))]); c.paint()
    for y in (-215,): box(c, -430, y, 860, 22, 8, hx('b9794a')); [box(c, -400+i*105, y-(80+20*(i % 3)), 62, 80+20*(i % 3), 12, hx(['7cc7b5', 'f29b7f', '8fb4e8', 'f3c55c'][i % 4])) for i in range(8)]; [box(c, -392+i*105, y-52, 46, 26, 4, (1, 1, 1, .8)) for i in range(8)]
    box(c, -480, 260, 960, 160, 0, hx('d99b62')); sq = 0
    def item(i, x0):
        nonlocal sq
        t0 = a+.2+i*.24; u = (t-t0)/.42
        if u < 0: return None
        y = lerp(-480, 95-(i % 2)*46-(i//4)*30, min(1, u)**2) if u < 1 else 95-(i % 2)*46-(i//4)*30-24*abs(math.sin((u-1)*5))*math.exp(-(u-1)*3); sq += max(0, .12*math.exp(-(u-1)*6)) if u > 1 else 0; return x0, y, (1-min(1, u))*3+.3*math.sin(i*2)
    X = (-150, 20, 150, -60, 95, -175, 180, 0)
    for i in range(8):
        r = item(i, X[i])
        if not r: continue
        x, y, ro = r; c.save(); c.translate(x, y); c.rotate(ro); k = i % 4
        if k == 0: capsule(c, 0, 0, 74, .5, RED, WHITE)
        if k == 1: box(c, -48, -52, 96, 124, 18, hx('e8872e')); box(c, -54, -82, 108, 38, 10, WHITE); box(c, -48, -18, 96, 58, 0, WHITE); box(c, -10, -8, 20, 38, 3, RED); box(c, -19, 1, 38, 20, 3, RED)
        if k == 2: box(c, -24, -90, 48, 180, 24, (.85, .95, 1, .9)); box(c, -24, 0, 48, 90, 24, hx('c8344a')); box(c, -32, -98, 64, 24, 8, hx('5b7ee0'))
        if k == 3: box(c, -70, -48, 140, 96, 14, hx('c2ccd6')); [ell(c, -42+42*p, -20+40*q_, 15, 15, hx('5cc6e8')) for p in range(3) for q_ in range(2)]
        c.restore()
    c.save(); c.translate(0, 270); c.scale(1+sq*.4, 1-sq); poly(c, [(-265, -170), (265, -170), (205, 0), (-205, 0)], hx('d64541')); [line(c, [(-215+i*72, -150), (-172+i*57, -20)], 9, hx('a92f2c')) for i in range(7)]; box(c, -285, -188, 570, 34, 17, hx('ef6a60')); c.restore(); toggles(c, t, a, S['inc'], 330, b)
def pan4(c, t, a, b):
    u = t-a; grad(c, 0, -400, 0, 400, [(0, hx('ffd9b8')), (1, hx('f7b48c'))]); c.paint(); box(c, -480, 240, 960, 200, 0, hx('a8643f')); box(c, -420, -330, 380, 300, 18, WHITE); c.save(); rr(c, -404, -314, 348, 268, 8); c.clip(); dn = .5+.5*math.sin(u*4.2); grad(c, 0, -314, 0, -40, [(0, mix(hx('1f2f5e'), hx('62bdf0'), dn)), (1, mix(hx('5b4a86'), hx('dff4fb'), dn))]); c.paint(); a_ = u*4.2-1.57; ell(c, -230+150*math.cos(a_), -90-150*max(-.6, math.sin(u*4.2)), 28, 28, hx('ffe07a')); plane(c, -420+(u*190) % 520, -200-(u*60) % 120, .5, -.2); c.restore(); line(c, [(-230, -330), (-230, -30)], 10, WHITE)
    c.save(); c.translate(90, -210); shadow_box(c, -95, -95, 190, 190, 95); ell(c, 0, 0, 95, 95, NAVY); ell(c, 0, 0, 80, 80, WHITE); [ell(c, 66*math.cos(k*math.pi/6), 66*math.sin(k*math.pi/6), 5, 5, NAVY) for k in range(12)]; line(c, [(0, 0), (56*math.cos(u*11), 56*math.sin(u*11))], 8, NAVY); line(c, [(0, 0), (36*math.cos(u*1.6), 36*math.sin(u*1.6))], 11, RED); ell(c, 0, 0, 9, 9, NAVY); c.restore()
    n = min(4, 1+int(max(0, u-.3)/.42)); calendar(c, 340, -210, 1.12, '+'+num(n), ((u-.3)/.42) % 1 if n < 4 and u > .3 else 0, RED, S['day']); _, h = person(c, 'father', 40, 96, .52, t, -.6, hands=((-70, -20), (76, 40)), look=(.6, -.6), seed=2); stick(c, h, 300); person(c, 'son', -230, 96, .54, t, -.6, hands=((-90, 0), (110, -110)), look=(.8, -.3), seed=1)
    box(c, 200, 120, 150, 180, 22, hx('2f7f8c')); [line(c, [(225+i*33, 135), (225+i*33, 285)], 7, hx('25636e')) for i in range(4)]; line(c, [(240, 118), (240, 70), (310, 70), (310, 118)], 11, NAVY); ell(c, 228, 304, 11, 11, NAVY); ell(c, 322, 304, 11, 11, NAVY)
    for i in range(7): v = (u*.9+i/7) % 1; coin(c, -160+90*math.sin(i*2.1)*v, 20-330*v, 24*(1-.4*v), t*7+i) if u > .4 else None
    badge(c, 0, 345, S['more'], RED, back((u-.8)/.3)*.95, 0, 58)
def pan5(c, t, a, b):
    u = t-a; grad(c, 0, -400, 0, 400, [(0, hx('dff5e6')), (1, hx('aee0c0'))]); c.paint(); rays(c, 0, 0, t, WHITE, .2)
    for q, x, nm, hd in ((0, -225, S['A'], CYAN), (1, 225, S['B'], MARI)):
        e = back((u-.05-.12*q)/.35, 1.2); mk = [('ok', clamp((u-.6-.17*i-.08*q)/.2)) for i in range(4)]; paper(c, (1 if not AR else -1)*x*1.0, -40+(1-e)*600, 400, 560, (-.03 if q == 0 else .03), nm, S['rows'], None, head=hd, marks=mk)
    g = u-1.6
    if g > 0: x = 225*math.sin(g*2.4); y = -10+110*math.sin(g*3.7); line(c, [(x+66, y+66), (x+140, y+140)], 30, hx('6b4129')); ell(c, x, y, 92, 92, (.8, .95, 1, .35)); ell(c, x, y, 92, 92); c.set_line_width(18); col(c, NAVY); c.stroke()
    badge(c, 0, 325, S['cmp'], GREEN, back((t-lerp(T[15], E[15], .52))/.3), 0, 64)
def scH(c, t):
    u = t-SCS['H']; put(c, bg_sky()); [cloud(c, (x+t*sp) % 1300-110, y, s) for x, y, s, sp in ((100, 330, 1.1, 22), (620, 250, .8, 34), (900, 520, .9, 16))]; plane(c, -200+u*260, 250-u*10, .72, -.05)
    HX = [(170, 'e98f6e'), (540, '5fa8c9'), (910, 'e3b04b')]; [hospital(c, x, 860, .92, hx(k), back((u-.1-.13*i)/.4), 4) for i, (x, k) in enumerate(HX)]
    t0 = lerp(T[16], E[16], .22); px, py, pw, ph = 715, 1160, 400, 560; e = back((u-.35)/.4, 1.2); py += (1-e)*900
    shadow_box(c, px-pw/2, py-ph/2, pw, ph, 56, 20, .07); box(c, px-pw/2, py-ph/2, pw, ph, 56, hx('16202e')); box(c, px-pw/2+16, py-ph/2+16, pw-32, ph-32, 42, hx('eef6fa')); box(c, px-60, py-ph/2+28, 120, 22, 11, hx('16202e')); logo(c, px-30, py-ph/2+66, 60); text(c, S['wr'], px, py-ph/2+168, 38, NAVY, maxw=340)
    for i in range(3):
        k = clamp((t-t0-.55*i)/.6); arrive = t-t0-.55*i-.6; y = py-42+i*112
        if arrive > 0: q = back(arrive/.25); c.save(); c.translate(px, y); c.scale(q, q); box(c, -166, -48, 332, 96, 22, WHITE); d = 1 if AR else -1; box(c, d*126-28, -32, 56, 64, 8, hx(HX[i][1])); text(c, (S['A'], S['B'], S['C'])[i], d*84, 0, 36, INK, True, 'r' if AR else 'l', maxw=180); tick(c, -d*128, 0, 17, GREEN, 9); c.restore()
        if 0 < k < 1: x = lerp(HX[i][0], px, eio(k)); yy = lerp(640, y, eio(k))-260*math.sin(k*math.pi); paper(c, x, yy, 150, 200, k*6.283, None, [None]*3, None, head=hx(HX[i][1]), sc=1.1-.4*k)
    guide(c, 225, 1400, .92, t, ((-120, -30), (190, -320+10*math.sin(t*5))), look=(.6, 0), legs=True); fs = 74 if twidth(S['free'], 74) < 270 else 56; fw = (twidth(S['free'], fs)+68)*1.3; badge(c, min(px+110, 1050-fw/2), py-ph/2+6, S['free'], RED, back((t-(E[16]-.55))/.28)*1.3, .08, fs)
def scF(c, t): panels(c, t, PAN, [pan1, pan2, pan3, pan4, pan5], 4)
SCN.update(A=scA, B=scB, C=scC, D=scD, E=scE, F=scF, H=scH, I=endcard)
MUSIC += [(0, SCS['C'], 'soft'), (SCS['C'], T[8]-.05, 'tense'), (SCS['E'], END-.9, 'pop')]
FX += [('pop', .35, .6), ('thud', .4, .5), ('whoosh', 1., .35), ('cash', T[1]+.28, .5), ('thud', T[1]+.3, .9)]+[('ding', T[1]+.42+i*.08, .12, 90+i % 3*2) for i in range(6)]
FX += [('pop', lerp(T[2], E[2], k), .6, 600) for k in (.42, .7)]+[('paper', SCS['C']+.05, .25)]
for i in range(4): FX += [('cash', T[4+i]-.06, .42), ('thud', T[4+i]-.02, .9)]
FX += [('wah', T[8]+.02+i*.28, .10, m, d) for i, (m, d) in enumerate(((58, .26), (57, .26), (56, .26), (55, .75)))]
FX += [('scratch', SCS['D']-.03, .5), ('rewind', SCS['D']+.5, .13, max(.25, SCS['E']-SCS['D']-.62))]
FX += [('pop', T[10]+.9*(E[10]-T[10])-.71+i*.17, .6, 480+90*i) for i in range(4)]
for i, a in enumerate(PAN[:5]): FX += ([('whoosh', a-.14, .45, .3)] if i else [])+([('ding', a+.1, .16, 84+i*2)] if i < 4 else [])
mid = lerp(T[11], E[11], .56); FX += [('pop', PAN[0]+.2+.36*(k+1), .22, 700) for k in range(5) if PAN[0]+.2+.36*(k+1) < mid]+[('ding', mid+.1+k*.42, .06, 93) for k in range(4)]
FX += [('thud', PAN[1]+.45, .6), ('thud', PAN[1]+.8, .6), ('ding', PAN[1]+1.35, .2, 96)]+[('thud', PAN[2]+.6+i*.24, .38) for i in range(8)]+[('pop', PAN[3]+.7+i*.42, .35, 650) for i in range(3)]+[('pop', PAN[4]+.66+i*.17, .4, 900+70*i) for i in range(4)]+[('ding', lerp(T[15], E[15], .52), .2, 88)]
FX += [('pop', SCS['H']+.15+.13*i, .5, 330+60*i) for i in range(3)]; t0 = lerp(T[16], E[16], .22)
for i in range(3): FX += [('whoosh', t0+i*.55, .2, .5), ('ding', t0+i*.55+.62, .2, 84+i*4)]
FX += [('thud', E[16]-.45, .9), ('cash', E[16]-.45, .2)]+[('ding', SCS['I']+.25+i*.07, .12, m) for i, m in enumerate((84, 88, 91, 96))]+[('whoosh', T[17]+.6, .35, .8)]

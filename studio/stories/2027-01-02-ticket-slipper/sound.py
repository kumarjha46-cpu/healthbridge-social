# night jazz: walking bass, finger snaps, ride cymbal, vibraphone, muted trumpet; a disco for the flexible ticket. Times come from the spoken lines
def env(y, a=.004, dec=6., r=.02): x = np.arange(len(y))/SR; n = len(y)/SR; return y*np.minimum(1, x/a)*np.exp(-x*dec)*np.minimum(1, (n-x)/r)
def bass(m, d): x = x_(d); f = hz(m); return env(np.sin(2*np.pi*f*x)+.45*np.sin(4*np.pi*f*x)*np.exp(-x*9)+.2*np.sin(6*np.pi*f*x)*np.exp(-x*16), .006, 3.2)
def vib(m, d=1.3): x = x_(d); f = hz(m); return env((np.sin(2*np.pi*f*x)+.28*np.sin(8*np.pi*f*x)*np.exp(-x*9))*(1+.22*np.sin(2*np.pi*5.2*x)), .002, 2.8)
def snap(): n = noise(int(.07*SR)); return env(n-lp(n, 5), .001, 60)*1.1+env(np.sin(2*np.pi*1900*x_(.07)), .001, 90)*.5
def ride(v=1.): n = noise(int(.22*SR)); return env(n-lp(n, 3), .001, 17)*.34*v
def kick(): x = x_(.2); return env(np.sin(2*np.pi*(48*x+(1-np.exp(-x*34))*3)), .002, 13)
def clap(): o = np.zeros(int(.16*SR)); [add(o, env(lp(noise(int(.1*SR)), 2)-lp(noise(int(.1*SR)), 14)*.2, .001, 34), t, .6) for t in (0, .011, .022)]; return o
def horn(m, d): x = x_(d); f = hz(m)*(1+.006*np.sin(2*np.pi*5.6*x)*np.minimum(1, x*5)); p = 2*np.pi*np.cumsum(f)/SR; y = sum(np.sin(k*p)*w for k, w in ((1, .5), (2, .8), (3, 1), (4, .9), (5, .5), (6, .3), (7, .2))); return y*np.minimum(1, x*28)*np.minimum(1, (d-x)*16)*.22
PROG = dict(night=[(38, [60, 65, 69]), (38, [60, 65, 69]), (43, [59, 65, 69]), (45, [61, 64, 67])], ad=[(48, [64, 67, 72]), (45, [64, 67, 72]), (41, [65, 69, 72]), (43, [65, 71, 74])], duel=[(40, [59, 64, 67]), (40, [59, 64, 67]), (41, [60, 65, 69]), (40, [56, 62, 64])], disco=[(45, [64, 69, 72]), (41, [65, 69, 72]), (48, [64, 67, 72]), (43, [62, 67, 71])], dawn=[(48, [64, 67, 71]), (41, [64, 69, 72]), (50, [65, 69, 72]), (43, [65, 71, 74])])
TUNE = dict(night=[74, None, 77, 76, None, 74, None, 72, 69, None, None, None, 70, None, 69, None], ad=[79, 79, None, 76, 79, None, 84, None, 81, 81, None, 77, 79, None, 74, None], duel=[76, None, None, None, 75, 76, None, None, 77, None, None, 76, 74, None, None, None], disco=[76, None, 76, 77, 76, 74, 72, None, 69, None, 72, None, 74, 76, 74, None], dawn=[79, None, 76, None, 83, None, 81, 79, 76, None, None, 72, 74, None, 76, None])
def band(mu, t0, t1, st, bpm):
    b = 60/bpm; t = t0; k = 0; W_ = [0, 7, 9, 4]
    while t < t1-.05:
        r, ch = PROG[st][(k//8) % 4]; s = k % 8; sw = b*.16 if s % 2 and st != 'disco' else 0; tt = t+sw; m = TUNE[st][k % 16]; rest = (k//16) % 3 == 2
        if st == 'disco': add(mu, bass(r-(0 if s % 2 == 0 else -12), b*.45), tt, .8); (s % 2 == 0) and add(mu, kick(), tt, .95); (s % 4 == 2) and add(mu, clap(), tt, .5); (s % 2) and add(mu, ride(1.2), tt, .55)
        else:
            if s % 2 == 0: add(mu, bass(r+W_[s//2]-(12 if r > 44 else 0), b*.95), tt, .95)
            if s % 4 == 2: add(mu, snap(), tt, .55)
            add(mu, ride(1 if s % 2 == 0 else .6), tt, .30 if s % 4 != 1 else 0)
            if st in ('ad', 'dawn') and s in (0, 4): add(mu, kick(), tt, .55)
        if s in ((1, 4, 7) if st in ('ad', 'disco', 'dawn') else (3, 6)): [add(mu, vib(c, .7 if st != 'dawn' else 1.1), tt+i*.008, .15) for i, c in enumerate(ch)]
        if m and not rest: (add(mu, horn(m-12 if st in ('night', 'duel') else m, b*.46), tt, .34) if st in ('ad', 'disco', 'duel') else add(mu, vib(m, 1.2), tt, .42))
        t += b/2; k += 1
def s_stampit(): o = np.zeros(int(.5*SR)); add(o, s_thud(58), 0, 1.3); add(o, kick(), 0, 1.2); add(o, knock(180), .005, .8); return o
def s_step(k=0): return env(lp(noise(int(.16*SR)), 9), .004, 22)*1.6+env(np.sin(2*np.pi*(150+18*k)*x_(.16)), .002, 26)*.7
def s_snore(d=.9): x = x_(d); return lp(noise(len(x)), 10)*(.5+.5*np.sign(np.sin(2*np.pi*27*x)))*np.sin(np.pi*x/d)**2*1.4+.25*np.sin(2*np.pi*(70+20*x)*x)*np.sin(np.pi*x/d)**2
def s_plane(d=1.5): x = x_(d); n = noise(len(x)); q = np.sin(np.pi*np.minimum(1, x/d))**1.5; return (lp(n, 14)*2.2+np.sin(2*np.pi*(210-60*x/d)*x)*.25)*q
def s_skid(d=.9): x = x_(d); return np.sin(2*np.pi*np.cumsum(900-380*x/d+40*np.sin(2*np.pi*13*x))/SR)*np.minimum(1, x*30)*np.minimum(1, (d-x)*8)*(.5+.5*np.sin(2*np.pi*31*x)*.6)*.4
def s_rubber(up=1, d=.35): x = x_(d); return np.sin(2*np.pi*np.cumsum((160+420*(x/d if up else 1-x/d))*(1+.12*np.sin(2*np.pi*17*x)))/SR)*np.sin(np.pi*x/d)**.5*.7
def s_crumple(d=.5): x = x_(d); n = noise(len(x)); g = np.repeat(rng.uniform(0, 1, len(x)//400+1)**3, 400)[:len(x)]; return (n-lp(n, 4))*g*np.minimum(1, (d-x)*8)*1.5
def s_roll(d=.6): x = x_(d); return lp(noise(len(x)), 3)*(.5+.5*np.sin(2*np.pi*(18+30*x)*x))*np.minimum(1, x*20)*np.minimum(1, (d-x)*10)*.8
def s_horns(): o = np.zeros(int(1.1*SR)); [add(o, horn(m, .9), .0, .5) for m in (67, 72, 76, 79)]; add(o, kick(), 0, .8); return o
def s_sad(): o = np.zeros(int(1.5*SR)); [add(o, horn(m, .36 if i < 2 else .6), i*.3, .9) for i, m in enumerate((65, 64, 62))]; return o
def s_chime(ms=(84, 88, 91)): o = np.zeros(int(1.6*SR)); [add(o, vib(m, 1.2), i*.07, .6) for i, m in enumerate(ms)]; return o
s0, s1, s3, s4, s6, s7, s8, s9, s11, s12, s14 = [sent(i) for i in (0, 1, 3, 4, 6, 7, 8, 9, 11, 12, 14)]; g = lambda s, i, d: s[i] if len(s) > i else d
b0, kn, st, nc, nr, hos = g(s0, 1, T[0]+1.2), g(s1, 1, T[1]+.8)-.1, g(s3, 1, T[3]+1)-.05, g(s4, 1, T[4]+1.2), g(s4, 2, T[4]+2), g(s6, 1, T[6]+.8); q7 = g(s7, 1, T[7]+.7); e7 = max(q7+.8, q7+.62*(E[7]-q7)); q8 = g(s8, 1, T[8]+.7); e8 = q8+.35*(E[8]-q8)
h9 = T[9]+.02; n9 = g(s9, 3, h9+.8*(E[9]-h9)); b11 = g(s11, 1, T[11]+1); b12 = g(s12, 1, T[12]+1)-.05; m12 = g(s12, 2, b12+.8); f12 = g(s12, 3, m12+.6); c12 = g(s12, 4, f12+.6); h14 = g(s14, 1, T[14]+1.2)+.12; c0, c1 = E[5]+.08, T[6]-.1; dd = max(.9, E[3]-st); d15 = E[15]-T[15]; wake = T[17]-.05
MUSIC_GAIN = .55
MUSIC = [(0, T[4]-.06, 'night', 126), (T[4]-.05, T[5]-.1, 'ad', 150), (T[5]-.08, T[6]-.05, 'duel', 138), (T[6]+.5, T[9]-.25, 'night', 120), (T[9]+.35, E[10]-.1, 'duel', 144), (T[12]-.1, T[14]-.12, 'disco', 128), (h14+.05, wake-.05, 'dawn', 124), (wake+1.0, END-.4, 'dawn', 132)]
FX = [('horns', .0, .5), ('chime', b0-.15, .25), ('boing', .55, .2), ('snore', .2, .3), ('boing', T[1]-.06, .5), ('pop', T[1]-.05, .6)]+[('stampit', kn+.1+i*.449, .35) for i in range(int((T[2]-kn-.1)/.449))]
FX += [('slide', T[2]+.15, .25, 0, .25), ('boing', T[2]+.37, .5, 210), ('snore', T[2]+.75, .4), ('pop', T[3]-.08, .5)]+[('step', st+dd/4*(i+.62), .9, i) for i in range(4)]+[('pop', st+dd/4*(i+.64), .6, 500+90*i) for i in range(4)]+[('slide', E[3]+.02, .22, 0, .35)]
FX += [('coins', T[4], .22, 16, 1.6), ('stampit', nc, .8), ('stampit', nr, .8), ('ding', E[4]-.1, .25, 96), ('whoosh', T[5]-.25, .6), ('stampit', T[5]+.18, .5)]+[('tick', c0+i*(c1-c0)/3, .7, 1) for i in range(3)]+[('ding', c0+i*(c1-c0)/3, .32, 79+2*i) for i in range(3)]+[('tick', c0+(i+.5)*(c1-c0)/3, .35, 1) for i in range(3)]
FX += [('slide', T[6]-.28, .3, 0, .28), ('stampit', T[6]+.02, 1.3), ('ring', T[6]+.02, .12, .4), ('whoosh', T[6]+.08, .7, .5), ('pop', hos-.05, .7, 380), ('chime', hos, .3)]
FX += [('chime', T[7]-.05, .35, (79, 84)), ('roll', q7, .45, max(.4, e7-q7)), ('boing', e7-.05, .35), ('pop', e7+.02, .6), ('chime', T[8]-.05, .35, (81, 86)), ('slide', e8, .2, 1, .55), ('pop', e8+.52, .7), ('ding', e8+.56, .25, 91)]
FX += [('slide', h9-.22, .3, 0, .22), ('stampit', h9, 1.6), ('chime', g(s9, 1, h9+.7), .35, (83, 88)), ('whoosh', n9-.05, .8, .35), ('slide', n9+.12, .35, 1, .5), ('plane', T[10]-.15, .42, max(1.2, E[10]-T[10]+.4)), ('skid', E[10]-.1, .55, .75)]
FX += [('sad', T[11]-.42, .36), ('crumple', T[11]-.3, .6, .5), ('coins', b11, .3, 10, .8), ('whoosh', b11+.1, .4, .6), ('rubber', T[12]-.1, .6, 1, .3), ('rubber', b12, .8, 1, .35), ('pop', b12+.1, .6), ('rubber', m12-.12, .7, 1, .25), ('ding', m12, .35, 88), ('rubber', f12-.12, .7, 1, .25), ('ding', f12, .35, 91), ('whoosh', c12, .6, .45), ('boing', c12+.35, .35)]
FX += [('roll', T[13]-.2, .5, .5), ('paper', T[13]+.5, .4), ('chime', T[14]+.1, .3, (84, 88)), ('chime', T[14]+.5, .3, (86, 91)), ('slide', h14-.34, .3, 1, .3), ('stampit', h14, 1.6), ('horns', h14+.05, .7), ('chime', h14+.1, .5, (84, 88, 91, 96))]
FX += [('whoosh', T[15]-.1, .5), ('chime', T[15]+.1, .3)]+[('pop', T[15]+k*d15, .7, 400+80*i) for i, k in enumerate((.34, .58, .82))]+[('whoosh', T[16]-.1, .4), ('horns', T[16]-.05, .25), ('snore', T[16]+1.2, .35), ('snore', E[16]-.5, .55), ('boing', wake+.02, .6, 240), ('pop', wake, .6), ('chime', E[17]+.1, .5, (79, 84, 88, 91))]

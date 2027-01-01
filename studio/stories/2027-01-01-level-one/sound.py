# 8-bit music and game sounds
def pulse(f, d, w=.5, v=1.): x = x_(d); f = f if np.ndim(f) else np.full(len(x), f); p = np.cumsum(f)/SR % 1; return lp(np.where(p < w, 1., -1.), 3)*v
def tri(f, d): x = x_(d); return 2*np.abs(2*((x*f) % 1)-1)-1
def ad(y, a=.004, r=.03, dec=0.): x = np.arange(len(y))/SR; n = len(y)/SR; return y*np.minimum(1, x/a)*np.minimum(1, (n-x)/r)*np.exp(-x*dec)
TH = dict(
 play=(150, [(48, 0), (55, 0), (45, 0), (53, 0)], [72, 76, 79, 84, 79, 76, 79, None, 74, 79, 83, 86, 83, 79, 74, None, 72, 76, 81, 84, 81, 76, 72, None, 77, 81, 84, 89, 88, 84, 79, None]),
 tense=(168, [(45, 1), (45, 1), (41, 0), (40, 0)], [69, None, 69, 72, 71, None, 69, None, 69, None, 69, 76, 75, None, 72, None, 65, None, 69, 72, 71, None, 65, None, 64, None, 68, 71, 74, 71, 68, None]),
 night=(112, [(41, 0), (48, 0), (43, 0), (45, 1)], [77, None, None, 76, None, 72, None, None, 79, None, 76, None, 74, None, None, None, 71, None, 74, None, 79, None, 77, None, 76, None, 72, None, 69, None, None, None]),
 boss=(176, [(40, 1), (40, 1), (41, 0), (43, 0)], [64, 64, None, 67, 64, None, 70, 69, 64, 64, None, 67, 64, None, 62, 63, 65, 65, None, 69, 65, None, 72, 71, 67, 67, None, 71, 67, None, 74, 76]),
 win=(160, [(48, 0), (53, 0), (55, 0), (48, 0)], [84, 84, None, 84, 88, None, 91, None, 89, 88, 86, 84, 86, None, 81, None, 83, 86, 91, 86, 83, 86, 91, 95, 96, None, 91, None, 96, None, None, None]))
def band(mu, t0, t1, style):
    bpm, CH, ML = TH[style]; b = 60/bpm/2; k = 0; t = t0
    while t < t1-.04:
        r, mi = CH[(k//8) % 4]; s = k % 8; m = ML[k % 32]; d = min(b, t1-t)
        if m: add(mu, ad(pulse(hz(m), d*.92, .25 if style != 'night' else .5), .003, .02, 5), t, .22)
        if m and k % 2 == 0: add(mu, ad(pulse(hz(m), d*.8, .25), .003, .02, 7), t+b*1.5, .07)
        add(mu, ad(tri(hz(r-12 if s in (0, 1, 4, 5) else r), d*.85), .003, .02), t, .55)
        for a, z in enumerate((0, 3 if mi else 4, 7)): add(mu, ad(pulse(hz(r+12+z), d/3*.9, .125), .002, .008), t+a*d/3, .075)
        if style != 'night' or s in (0, 4): add(mu, ad(np.sin(2*np.pi*(50*x_(.1)+2.2*(1-np.exp(-x_(.1)*40)))), .002, .02, 16), t, .75 if s in (0, 3, 4) else 0)
        if s in (2, 6): add(mu, ad(np.repeat(noise(1100), 4)[:int(.09*SR)], .001, .02, 30), t, .17)
        add(mu, ad(noise(int(.02*SR)), .001, .006, 60), t, .07)
        t += b; k += 1
def arp(ms, g=.06, w=.25, d=.09): o = np.zeros(int((len(ms)*g+.3)*SR)); [add(o, ad(pulse(hz(m), d, w), .002, .02, 8), i*g, .6) for i, m in enumerate(ms)]; return o
def s_coin(): return arp([83, 88], .07, .5, .16)
def s_heart(): return arp([76, 79, 84], .05)
def s_lose(): x = x_(.55); return ad(pulse(620*np.exp(-x*3.4)+60*np.sign(np.sin(2*np.pi*18*x)), .55, .5), .002, .1)*.5+.3*ad(np.repeat(noise(7000), 4)[:int(.55*SR)], .001, .1, 9)
def s_right(): return arp([72, 76, 79, 84, 88, 91], .055, .25, .12)
def s_pick(): return arp([60, 72], .05, .5, .07)
def s_blip(m=76): return ad(pulse(hz(m), .07, .5), .002, .02, 6)*.6
def s_jump(): x = x_(.18); return ad(pulse(260+1500*x/.18*.4, .18, .25), .002, .04)*.5
def s_hit(): return ad(np.repeat(noise(3000), 5)[:int(.3*SR)], .001, .05, 11)*.7+ad(tri(70, .3), .001, .05, 8)
def s_alarm8(n=3): return arp([81, 76]*n, .12, .5, .11)
def s_engine(d=.9): x = x_(d); return ad(pulse(70+14*np.sign(np.sin(2*np.pi*9*x)), d, .3), .02, .1)*.4
def s_open(): x = x_(.7); return ad(pulse(120+500*(x/.7)**2, .7, .5), .01, .1)*.35
def s_fan(): return arp([72, 72, 72, 76, 79, 76, 79, 84, 84], .085, .25, .14)
def s_drop(d=1.1): x = x_(d); return ad(pulse(1300-900*x/d, d, .5), .01, .08)*.28
def s_warp(): x = x_(.5); return ad(pulse(300+900*np.abs(np.sin(2*np.pi*6*x)), .5, .25), .005, .1)*.35
land = sent(0)[1] if len(sent(0)) > 1 else 1.6; h1, h2 = E[2]-.05, E[8]+.02; m3, m9, m14 = sent(3)[-1], (sent(9)[1] if len(sent(9)) > 1 else T[9]+.5), (sent(14)[1] if len(sent(14)) > 1 else T[14]+1.2)
MUSIC_GAIN = .46   # pulse waves are loud: keep them about 13 dB under the voices
MUSIC = [(0, E[1]+.02, 'play'), (E[1]+.05, T[2]-.12, 'tense'), (T[3], E[4]+.02, 'play'), (E[4]+.05, T[5]-.12, 'tense'), (T[5]-.1, T[7]-.15, 'play'), (T[7]-.1, E[7]+.02, 'night'), (E[7]+.05, T[8]-.12, 'tense'), (T[8], h2-.02, 'night'), (T[9]+.1, T[10]-.15, 'night'), (T[10]-.1, T[13]-.15, 'boss'), (T[13]-.1, END-.9, 'win')]
FX = [('drop', .0, .35, max(.5, land)), ('hit', land, .35)]+[('heart', land+.3*i+.05, .55) for i in range(3)]
for q, s in ((1, sent(1)[-1]), (4, T[4]+.45), (7, sent(7)[-1])):
    c0, c1 = E[q]+.05, T[q+1]-.12; FX += [('warp', T[q]-.35, .5), ('blip', s, .7, 72), ('blip', s+.12, .7, 76)]+[('blip', c0+i*(c1-c0)/3, 1.0, 79+2*i) for i in range(3)]+[('blip', c0+(i+.5)*(c1-c0)/3, .35, 67) for i in range(3)]+[('pick', c1, .9)]
d = E[3]-m3; FX += [('alarm8', T[1]+.1, .3), ('lose', h1, 1.0), ('lose', T[3]-.02, .3), ('jump', m3+.15*d, .5), ('coin', m3+.15*d+.45, .6), ('jump', m3+.42*d, .5), ('coin', m3+.42*d+.45, .6)]
FX += [('engine', T[4]-.05, .5, 1.3), ('right', T[6]-.02, .8)]+[('jump', max(sent(5)[-1], T[5]+.55)+i*(E[5]+.25-max(sent(5)[-1], T[5]+.55))/5, .45) for i in range(5)]+[('coin', T[6]+.45+i*.1, .35) for i in range(4)]+[('pick', sent(6)[-1]+(E[6]-sent(6)[-1])*.28, .6), ('pick', sent(6)[-1]+(E[6]-sent(6)[-1])*.86, .6)]
d = (sent(9)[-1] if len(sent(9)) > 2 else E[9])-m9; FX += [('jump', T[8]+i*.19, .25) for i in range(4)]+[('hit', h2-.02, .6), ('lose', h2+.02, .9), ('lose', T[9]-.02, .3), ('alarm8', m9+.05, .3, 2), ('coin', m9+.36*d, .5), ('heart', m9+.7*d, .5)]
FX += [('warp', T[10]-.35, .5), ('alarm8', T[10]+.1, .35, 4), ('hit', T[11]-.03, .9), ('hit', T[11]+.3, .5)]+[('right' if i == 3 else 'coin', t+.12, .6) for i, t in enumerate(sent(12))]+[('open', T[13]-.35, .5), ('fan', E[13]-.1, .6)]
d = E[14]-m14; FX += [('warp', T[14]-.35, .5), ('drop', T[14]+.2, .4, .5), ('hit', T[14]+.72, .35), ('heart', m14, .5)]+[('coin', m14+k*d, .6) for k in (.36, .62, .84)]+[('blip', T[15]+.1+.12*i, .6, 84-3*i) for i in range(4)]+[('fan', sent(15)[-1], .5), ('right', END-1.0, .6)]

"""python3 clay/timeline.py stories/<slug> <lang|all>  -> $HB_WORK/<slug>/tl_<lang>.json (times, mouth movement) and <lang>.wav (voices, music, sounds from the story's sound.py)."""
import sys, json, os, re, numpy as np, soundfile as sf
SR = 44100; W = os.environ.get('HB_WORK', '/home/claude/hb_work'); rng = np.random.default_rng(3)
x_ = lambda d: np.arange(int(d*SR))/SR; hz = lambda m: 440*2**((m-69)/12); lp = lambda x, n: np.convolve(x, np.ones(n)/n, 'same'); noise = lambda n: rng.normal(0, 1, n)
def add(b, a, t, g=1.): i = int(max(0, t)*SR); a = np.asarray(a, np.float32)[:max(0, len(b)-i)]; b[i:i+len(a)] += a*g
# ---- plucked strings, whistle, brushes: a small street band instead of the old marimba
_pl = {}
def pluck(m, d=.5, damp=.992, soft=3):
    k = (m, d, damp, soft)
    if k not in _pl:
        n = int(SR/hz(m)); b = lp(rng.uniform(-1, 1, n), soft); N = int(d*SR); y = np.zeros(N+n+1); y[:n] = b
        for s in range(n, N, n-1 if n > 2 else 1): seg = y[s-n:s-n+n-1]; seg2 = y[s-n-1:s-n+n-2] if s-n-1 >= 0 else np.r_[0, seg[:-1]]; L = min(len(seg), N-s); y[s:s+L] = damp*.5*(seg+seg2)[:L]
        y = y[:N]*np.minimum(1, (N-np.arange(N))/(.03*SR)); _pl[k] = y/max(1e-6, np.abs(y).max())
    return _pl[k]
def whistle(m, d): x = x_(d); f = hz(m)*(1+.008*np.sin(2*np.pi*5.5*x)*np.minimum(1, x*6)); return (np.sin(2*np.pi*np.cumsum(f)/SR)+.04*lp(noise(len(x)), 3))*np.minimum(1, x*30)*np.minimum(1, (d-x)*18)*.5
def clarinet(m, d): x = x_(d); p = 2*np.pi*hz(m)*x; return (np.sin(p)+.42*np.sin(3*p)+.18*np.sin(5*p))*np.minimum(1, x*40)*np.minimum(1, (d-x)*25)*.4
def brush(d=.09): n = noise(int(d*SR)); x = x_(d); return (n-lp(n, 6))*np.sin(np.pi*x/d)*.5
def knock(f=220): x = x_(.12); return np.sin(2*np.pi*f*x)*np.exp(-x*45)+.3*noise(len(x))*np.exp(-x*120)
def boom(): x = x_(.25); return np.sin(2*np.pi*(52*x+(1-np.exp(-x*30))*2.6))*np.exp(-x*13)
def band(mu, t0, t1, style, bpm):
    b = 60/bpm; t = t0; k = 0
    PR = dict(sneaky=[(38, [62, 65, 69]), (38, [62, 65, 69]), (43, [62, 67, 70]), (45, [61, 64, 67])], sunny=[(36, [60, 64, 67]), (45, [60, 64, 69]), (41, [60, 65, 69]), (43, [59, 62, 67])], party=[(43, [59, 62, 67]), (36, [60, 64, 67]), (38, [57, 62, 66]), (43, [59, 62, 67])], calm=[(41, [60, 65, 69]), (43, [59, 62, 67]), (40, [59, 64, 67]), (45, [60, 64, 69])])[style]
    ML = dict(sneaky=[74, None, 73, 74, 77, None, 74, None, 70, None, 69, 70, 74, None, 73, 69], sunny=[76, 79, None, 76, 74, None, 72, None, 69, 72, 74, None, 76, None, None, None], party=[79, None, 79, 81, 83, None, 79, 76, 74, 76, 78, None, 79, None, None, None], calm=[72, None, None, 76, None, None, 74, None, 71, None, None, 72, None, None, None, None])[style]
    while t < t1-.05:
        r, ms = PR[(k//8) % 4]; s = k % 8; sw = .33*b/2 if s % 2 and style != 'calm' else 0; tt = t+sw*.5
        if s % 4 == 0: add(mu, pluck(r, .55, .99, 6), tt, .95)
        if s % 4 == 2 and style != 'calm': add(mu, pluck(r+7 if s == 2 else r+12, .4, .985, 6), tt, .75)
        if style in ('sunny', 'party', 'calm') and s in ((2, 3, 6, 7) if style != 'calm' else (2, 6)): [add(mu, pluck(m, .5, .99, 2), tt+i*.012*(1 if s % 2 == 0 else -1)+.02, .30) for i, m in enumerate(ms)]
        if style == 'sneaky' and s % 2: [add(mu, pluck(m, .16, .96, 2), tt, .22) for m in ms]
        m = ML[k % 16]; rest = (k//16) % 3 == 2
        if m and not rest: add(mu, clarinet(m-12, b*.42) if style == 'sneaky' else whistle(m, b*.46), tt, .30 if style == 'sneaky' else .22)
        if style in ('sneaky', 'party'): add(mu, knock(300 if s % 4 else 210), tt, .16 if s % 2 else .26)
        if style == 'party' and s in (0, 4): add(mu, boom(), tt, .7)
        if style != 'calm' and s % 2: add(mu, brush(), tt, .22)
        t += b/2; k += 1
# ---- sounds
def s_pop(f=430): x = x_(.1); return np.sin(2*np.pi*(f*x+1500*x*x))*np.exp(-x*32)
def s_boing(f=170): x = x_(.45); return np.sin(2*np.pi*(f*x+240*x*x)+5*np.sin(2*np.pi*11*x)*np.exp(-x*3))*np.exp(-x*6)
def s_thud(f=80): x = x_(.28); return np.sin(2*np.pi*(f*x-90*x*x))*np.exp(-x*15)+.5*lp(noise(len(x)), 12)*np.exp(-x*38)
def s_whoosh(d=.4): x = x_(d); n = noise(len(x)); return (lp(n, 7)-lp(n, 60))*np.sin(np.pi*x/d)**2*1.6
def s_ding(m=86): x = x_(1.); return (np.sin(2*np.pi*hz(m)*x)+.5*np.sin(2*np.pi*hz(m)*2.76*x)*np.exp(-x*7))*np.exp(-x*5)
def s_flag(k=0): o = np.zeros(int(.7*SR)); add(o, s_thud(95), 0, .9); add(o, s_ding(79+2*k), .03, .55); return o
def s_alarm(d=.8): x = x_(d); return np.sign(np.sin(2*np.pi*23*x))*(np.sin(2*np.pi*2100*x)+np.sin(2*np.pi*2630*x))*.3*np.minimum(1, (d-x)*20)
def s_tick(n=6, g=.11): o = np.zeros(int((n*g+.1)*SR)); [add(o, knock(1500 if i % 2 else 1150), i*g, .6) for i in range(n)]; return o
def s_coins(n=14, d=1.1): o = np.zeros(int((d+1)*SR)); [add(o, s_ding(96+int(rng.integers(0, 9)))*np.exp(-x_(1.)*14), i*d/n, .35) for i in range(n)]; return o
def s_run(d=.7): o = np.zeros(int((d+.2)*SR)); [add(o, knock(320+i*18), i*.045, .8*(1-i*.045/d)) for i in range(int(d/.045))]; add(o, s_whoosh(d), 0, .9); return o
def s_slide(up=1, d=.45): x = x_(d); f = (500+900*x/d) if up else (1400-900*x/d); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.minimum(1, x*40)*np.minimum(1, (d-x)*20)*.5
def s_gulp(): x = x_(.2); return np.sin(2*np.pi*(330*x-700*x*x))*np.sin(np.pi*x/.2)
def s_squeak(f=1500): x = x_(.14); return np.sin(2*np.pi*(f*x+2400*x*x))*np.sin(np.pi*x/.14)*.5
def s_ring(d=.9): x = x_(d); return (np.sin(2*np.pi*880*x)+np.sin(2*np.pi*1108*x))*(.5+.5*np.sign(np.sin(2*np.pi*16*x)))*np.minimum(1, (d-x)*20)*.35
def s_trumpet(d=.7): x = x_(d); f = 300+240*np.minimum(1, x*5)+22*np.sin(2*np.pi*9*x); p = 2*np.pi*np.cumsum(f)/SR; return lp(sum(np.sin(p*k)/k for k in range(1, 9)), 5)*np.minimum(1, x*25)*np.minimum(1, (d-x)*9)*.5
def s_knock(): o = np.zeros(int(.5*SR)); [add(o, knock(250), i*.14, 1) for i in range(3)]; return o
def s_strum(up=1): o = np.zeros(int(1.5*SR)); [add(o, pluck(m, 1.4, .996, 2), i*.035, .5) for i, m in enumerate((60, 64, 67, 72, 76)[::up])]; return o
def s_paper(d=.4): x = x_(d); return lp(noise(len(x)), 4)*(.5+.5*np.sign(np.sin(2*np.pi*24*x)))*np.sin(np.pi*x/d)
def main(story, l):
    J = json.load(open(story+'/story.json')); out = f"{W}/{J['slug']}"; L = J['lines'][l]; V = [sf.read(f'{out}/voice/{l}_{i:02d}.wav')[0].astype(np.float32) for i in range(len(L))]; T, E = [], []; q = .1
    for v, g in zip(V, J['gaps']): v *= .92/max(.05, np.abs(v).max()); r = np.sqrt(np.mean(v[np.abs(v) > .03]**2)); v *= min(2.4, .2/r); v[:] = np.tanh(v*1.05)/1.05; T.append(q); q += len(v)/SR; E.append(q); q += g
    END = q; n = SR//30; env = np.zeros(int(END*30)+40)
    for t, v in zip(T, V):
        for k in range(len(v)//n): env[int(round(t*30))+k] = np.sqrt(np.mean(v[k*n:(k+1)*n]**2))
    env = np.clip(env/.2, 0, 1)**.8; st = []   # start of every sentence
    for i, s in enumerate(L):
        ws = re.sub(r' ([!?:;»])', '\u00a0\\1', s).split(' '); wt = [len(w)+1.5+(3 if re.search('[.!?؟।]$', w) else 1.5 if re.search('[,،]$', w) else 0) for w in ws]; t = T[i]; o = [t]
        for a, w in zip(wt, ws): t += a/sum(wt)*(E[i]-T[i]); o += [t] if re.search('[.!?؟।]$', w) else []
        st.append(o[:-1] if len(o) > 1 else o)
    json.dump(dict(T=T, E=E, END=END, who=J['who'], lines=L, env=[round(float(e), 3) for e in env]), open(f'{out}/tl_{l}.json', 'w'), ensure_ascii=False)
    N = int((END+1)*SR); vo, mu, fx = [np.zeros(N, np.float32) for _ in range(3)]; [add(vo, v, t) for v, t in zip(V, T)]; ns = dict(globals(), T=T, E=E, END=END, sent=lambda i: st[i]); exec(compile(open(story+'/sound.py').read(), 'sound.py', 'exec'), ns)
    for m in ns['MUSIC']: ns['band'](mu, *m)   # a story can bring its own band() and s_... sounds in sound.py
    for nme, t, g, *a in ns['FX']: add(fx, ns['s_'+nme](*a), t, g)
    e = np.convolve(np.abs(vo)[::50], np.ones(106)/106, 'same').repeat(50)[:N]; e = np.pad(e, (0, N-len(e))); mu *= 1-.55*np.clip(e/.06, 0, 1); x = (vo*.98+fx*.36+mu*.34*ns.get('MUSIC_GAIN', 1))[:int(END*SR)]; f = int(.35*SR); x[-f:] *= np.linspace(1, 0, f); x = np.tanh(x*1.1)/np.tanh(1.1); x *= .9/np.abs(x).max(); sf.write(f'{out}/{l}.wav', x, SR); print(l, 'length', round(END, 1), 's')
if __name__ == '__main__': J = json.load(open(sys.argv[1]+'/story.json')); [main(sys.argv[1], l) for l in (J['lines'] if sys.argv[2] == 'all' else [sys.argv[2]])]

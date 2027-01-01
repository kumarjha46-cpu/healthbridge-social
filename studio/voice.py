"""python3 voice.py stories/<slug> <lang|all> [line numbers]  -> voice files in $HB_WORK/<slug>/voice, each checked by speech recognition.
A story with several speakers has "who" (one role name per line) and "cast": {"fox": {"sid": 7, "speed": 1.05, "pitch": 0, "bn": {"pitch": -3}}}. sid 0-4 are women, 5-9 men (9 is the deepest); Bangla has one voice, so its roles differ by pitch (semitones)."""
import sys, os, re, json, glob, difflib, subprocess, numpy as np, soundfile as sf, sherpa_onnx as s
M = os.environ.get('HB_MODELS', '/home/claude/hb_models')+'/'; W = os.environ.get('HB_WORK', '/home/claude/hb_work')
SPEED = dict(en=1.04, ar=1.12, ru=1.02, fr=1.04, bn=1.06)
def tts_multi():
    d = glob.glob(M+'sherpa-onnx-supertonic-3*/')[0]; m = s.OfflineTtsSupertonicModelConfig(duration_predictor=d+'duration_predictor.int8.onnx', text_encoder=d+'text_encoder.int8.onnx', vector_estimator=d+'vector_estimator.int8.onnx', vocoder=d+'vocoder.int8.onnx', tts_json=d+'tts.json', unicode_indexer=d+'unicode_indexer.bin', voice_style=d+'voice.bin')
    return s.OfflineTts(s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(supertonic=m, num_threads=2)))
def tts_bn(): b = M+'vits-coqui-bn-custom_female/'; return s.OfflineTts(s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(vits=s.OfflineTtsVitsModelConfig(model=b+'model.onnx', lexicon='', tokens=b+'tokens.txt'), num_threads=2)))
def asr(l):
    if l == 'bn': o = glob.glob(M+'sherpa-onnx-omnilingual*/')[0]; return s.OfflineRecognizer.from_omnilingual_asr_ctc(model=o+'model.int8.onnx', tokens=o+'tokens.txt', num_threads=2)
    w = M+'sherpa-onnx-whisper-small/small-'; return s.OfflineRecognizer.from_whisper(encoder=w+'encoder.int8.onnx', decoder=w+'decoder.int8.onnx', tokens=w+'tokens.txt', num_threads=2, language=l)
def trim(a, sr):
    e = np.convolve(np.abs(a), np.ones(int(.01*sr))/int(.01*sr), 'same'); i = np.where(e > .02*np.abs(a).max())[0]; y = a[max(0, i[0]-int(.02*sr)):i[-1]+int(.05*sr)].copy(); f = int(.02*sr); y[-f:] *= np.linspace(1, 0, f); return y
def pitch(y, sr, st):   # higher or lower voice, same length
    if not st: return y
    r = subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(sr), '-ac', '1', '-i', '-', '-af', f'rubberband=pitch={2**(st/12):.5f}:formant=shifted:pitchq=quality', '-f', 'f32le', '-ar', str(sr), '-'], input=y.astype(np.float32).tobytes(), stdout=subprocess.PIPE, check=True); return np.frombuffer(r.stdout, np.float32).copy()
def bn_latin(x):   # the Bangla checker sometimes answers in Devanagari: compare on a common script
    return ''.join(chr(ord(c)-0x80) if 0x980 <= ord(c) <= 0x9ff else c for c in x)
DIG = {'en': 'zero one two three four'.split(), 'fr': 'zéro un deux trois quatre'.split(), 'ru': [], 'ar': [], 'bn': []}
def norm(x, l):
    x = x.lower(); x = re.sub(r'\b([0-4])\b', lambda m: (DIG[l]+[''])[int(m[1])] if DIG[l] else m[1], x); x = re.sub('[\u064b-\u0652]', '', x)
    for a, b in (('أ', 'ا'), ('إ', 'ا'), ('آ', 'ا'), ('ى', 'ي'), ('ة', 'ه'), ('ё', 'е')): x = x.replace(a, b)
    return re.sub(r'[^\w\u0900-\u09ff]', '', bn_latin(x) if l == 'bn' else x)
def main(story, l, only=None):
    J = json.load(open(story+'/story.json')); SPEED.update(J.get('speed', {})); lines = J['lines'][l]; say = J.get('say', {}).get(l, {}); out = f"{W}/{J['slug']}/voice"; os.makedirs(out, exist_ok=True); T = tts_bn() if l == 'bn' else tts_multi(); R = asr(l); bad = []; tot = 0
    for i, t in enumerate(lines):
        if only and i not in only: continue
        t = say.get(str(i), t).replace('\u00a0', ' '); best = None; who = J.get('cast', {}).get((J.get('who') or ['']*99)[i], {}); who = {**who, **who.get(l, {})}; sid, sp, st = who.get('sid', 0), SPEED[l]*who.get('speed', 1), who.get('pitch', 0)
        for k in range(6):
            if l == 'bn': a = T.generate(t, sid=0, speed=sp*(1-.03*k))
            else: g = s.GenerationConfig(); g.sid = sid; g.num_steps = 12; g.speed = sp*(1-.02*k); g.extra = {'lang': l}; a = T.generate(t, g)
            sr = a.sample_rate; y = trim(pitch(np.array(a.samples, dtype=np.float32), sr, st), sr); y = y/np.abs(y).max()*.9; q = R.create_stream()
            if l != 'bn': q.set_option('max_tokens_per_second', '20')
            q.accept_waveform(sr, np.concatenate([y, np.zeros(int(.3*sr), np.float32)])); R.decode_stream(q); x = q.result.text; r = difflib.SequenceMatcher(None, norm(t, l), norm(x, l)).ratio()
            if best is None or r > best[0]: best = (r, y, sr, x)
            if r > .95: break
        r, y, sr, x = best
        if who.get('robot'): n = np.arange(len(y))/sr; y = (.62*y+.5*y*np.sin(2*np.pi*who['robot']*n)).astype(np.float32); y = y/np.abs(y).max()*.9   # metal voice, after the check
        if sr != 44100: n = int(len(y)*44100/sr); y = np.interp(np.arange(n)*sr/44100, np.arange(len(y)), y).astype(np.float32); sr = 44100
        sf.write(f'{out}/{l}_{i:02d}.wav', y, sr); tot += len(y)/sr; ok = r > (.62 if l == 'bn' else .86); bad += [] if ok else [i]; print('LINE', l, i, round(r, 2), '' if ok else 'CHECK', '|', t, '|', x, flush=True)
    print('TOTAL', l, round(tot, 1), 's, lines to check:', bad, flush=True)
if __name__ == '__main__':
    J = json.load(open(sys.argv[1]+'/story.json')); [main(sys.argv[1], l, [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else None) for l in (J['lines'] if sys.argv[2] == 'all' else [sys.argv[2]])]

// node clay/render.js stories/<slug> <lang> still [t1,t2,...] [width]  -> contact sheet frames $HB_WORK/<slug>/still_<lang>.jpg
// node clay/render.js stories/<slug> <lang> render                    -> $HB_WORK/<slug>/<lang>.mp4 (run voice.py and clay/timeline.py first)
// node clay/render.js <page.js> <lang> still 0,1,2 540                 -> tries out a single module (for example a new cast)
const http = require('http'), fs = require('fs'), path = require('path'), {spawn, execFileSync} = require('child_process'), {chromium} = require('playwright');
const [,, STORY, LG, MODE, TS, WD] = process.argv, ST = path.resolve(__dirname, '..'), WORK = process.env.HB_WORK || '/home/claude/hb_work', THREE = process.env.HB_THREE || WORK+'/three/node_modules/three';
const mod = STORY.endsWith('.js'), dir = path.resolve(STORY), J = mod ? {slug: 'test'} : JSON.parse(fs.readFileSync(dir+'/story.json')), OUT = `${WORK}/${J.slug}`; fs.mkdirSync(OUT, {recursive: true}); const FPS = J.fps || 15;   // 15 = stop-motion, 30 = smooth
const MIME = {'.js': 'text/javascript', '.html': 'text/html', '.json': 'application/json', '.woff2': 'font/woff2', '.ttf': 'font/ttf'};
const srv = http.createServer((q, s) => { const u = decodeURIComponent(q.url.split('?')[0]), p = path.normalize(u.startsWith('/three/') ? THREE+u.slice(6) : u.startsWith('/work/') ? WORK+u.slice(5) : ST+u.replace('/studio', '')); fs.readFile(p, (e, d) => { if (e) { s.writeHead(404); return s.end(); } s.writeHead(200, {'content-type': MIME[path.extname(p)] || 'application/octet-stream', 'cache-control': 'no-store'}); s.end(d); }); });
srv.listen(0, async () => {
  const url = `http://localhost:${srv.address().port}/studio/clay/index.html?lang=${LG}&scenes=/studio/${path.relative(ST, mod ? dir : dir+'/scenes.js')}`+(mod ? '' : `&tl=/work/${J.slug}/tl_${LG}.json`);
  const bs = [], launch = async () => { const b = await chromium.launch({args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist']}); bs.push(b); return b; };
  const open = async () => { const p = await (await launch()).newPage();   // one browser per core: a single one draws on one core only
    p.setDefaultTimeout(600000); p.on('console', m => /GPU stall|GL Driver|willReadFrequently/.test(m.text()) || console.log('page:', m.text())); p.on('pageerror', e => { console.log('ERROR', e.message, (e.stack || '').split('\n').slice(0, 4).join(' | ')); process.exit(1); }); await p.goto(url); await p.waitForFunction('window.ready'); return p; };
  const grab = async (p, t, k, w) => Buffer.from((await p.evaluate(a => window.draw(...a), [t, k, w])).split(',')[1], 'base64');
  const TL = mod ? {END: 9} : JSON.parse(fs.readFileSync(`${OUT}/tl_${LG}.json`));
  if (MODE === 'still') {
    const ts = TS ? TS.split(',').map(Number) : [0, ...TL.T.flatMap((a, i) => [.3, .85].map(k => a+k*(TL.E[i]-a))), TL.END-.3], w = +(WD || 270), p = await open(), d = `${OUT}/st_${LG}`; fs.rmSync(d, {recursive: true, force: true}); fs.mkdirSync(d); const t0 = Date.now(); let n = 0; for (const t of ts) fs.writeFileSync(`${d}/${String(n++).padStart(3, '0')}.jpg`, await grab(p, t, .9, w)); const cols = Math.min(n, w > 400 ? 4 : 8);
    execFileSync('ffmpeg', ['-v', 'error', '-y', '-framerate', '1', '-i', `${d}/%03d.jpg`, '-vf', `tile=${cols}x${Math.ceil(n/cols)}`, '-frames:v', '1', '-q:v', '3', `${OUT}/still_${LG}.jpg`]); console.log('sheet', `${OUT}/still_${LG}.jpg`, n, 'frames', ((Date.now()-t0)/n/1000).toFixed(2), 's per frame, length', TL.END?.toFixed(1));
  } else {
    const N = Math.floor(TL.END*FPS), ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-', '-i', `${OUT}/${LG}.wav`, '-r', '30', '-c:v', 'libx264', '-preset', 'medium', '-crf', '23', '-maxrate', '4300k', '-bufsize', '8600k', '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-color_range', 'tv', '-vf', 'scale=in_range=pc:out_range=tv', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', `${OUT}/${LG}.mp4`], {stdio: ['pipe', 'inherit', 'inherit']});
    const K = require('os').cpus().length, ps = await Promise.all(Array.from({length: K}, open)), buf = {}; let next = 0, wr = 0; const t0 = Date.now(); const flush = async () => { while (buf[wr]) { const d = buf[wr]; delete buf[wr++]; if (!ff.stdin.write(d)) await new Promise(r => ff.stdin.once('drain', r)); } };
    await Promise.all(ps.map(async p => { while (next < N) { const n = next++; buf[n] = await grab(p, n/FPS, .94); if (n === wr) await flush(); if (n%100 === 0) console.log(LG, n, '/', N, ((Date.now()-t0)/1000).toFixed(0)+' s'); } })); await flush(); ff.stdin.end(); await new Promise(r => ff.on('close', r)); console.log('DONE', `${OUT}/${LG}.mp4`, TL.END.toFixed(1), 's', (fs.statSync(`${OUT}/${LG}.mp4`).size/1e6).toFixed(1), 'MB', ((Date.now()-t0)/1000).toFixed(0)+' s of work');
  }
  await Promise.all(bs.map(b => b.close())); srv.close();
});

// Render gaya Blotato (tech, newsprint, glass) ke MP4 menegak 1080x1920.
//
// Guna:
//   node render.mjs                 # semua tema, 30 fps -> out/<tema>.mp4 + pratonton.png
//   node render.mjs tech 15         # satu tema, 15 fps (draf cepat)
//   node render.mjs --lihat         # hanya buka pelayan; buka URL yang dicetak dalam pelayar
//   node render.mjs --pegun         # bingkai pegun setiap adegan sahaja (semakan pantas, tanpa MP4)
//
// Perlu: Node 18+, Playwright (Chromium) dan ffmpeg.
// Sebelum render, data dalam adegan.json disemak (jumlah, peratus kumulatif, jumlah donat = 100).
// Jika ada yang tidak sepadan, skrip berhenti dan tiada video dihasilkan.
import {createServer} from 'node:http';
import {readFileSync, writeFileSync, mkdirSync, existsSync, statSync, rmSync} from 'node:fs';
import {spawn, spawnSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
import {dirname, join, normalize, extname, sep} from 'node:path';
import {createRequire} from 'node:module';

const here = dirname(fileURLToPath(import.meta.url));
const TEMA = ['tech', 'newsprint', 'glass'];
const args = process.argv.slice(2);
const lihat = args.includes('--lihat'), pegun = args.includes('--pegun');
const pos = args.filter(a => !a.startsWith('--'));
const pilihan = pos[0] && pos[0] !== 'semua' ? [pos[0]] : TEMA;
const fps = Number(pos[1] || 30);
if (pilihan.some(t => !TEMA.includes(t))) { console.error(`Tema tidak dikenali. Pilih: ${TEMA.join(', ')} atau semua.`); process.exit(1); }

// ---------------------------------------------------------------- semakan data
const cerita = JSON.parse(readFileSync(join(here, 'adegan.json'), 'utf8'));
function semakData() {
  const L = ['# Semakan data (gaya Blotato)', '', 'Semua angka ialah **data rekaan** untuk menguji gaya. Bukan statistik rasmi.', '',
    `Sasaran: ${cerita.sasaran.toLocaleString('en-US')} pertubuhan`, ''];
  let gagal = 0;
  const semak = (ok, teks) => { L.push(`- ${ok ? 'LULUS' : '**GAGAL**'}: ${teks}`); if (!ok) gagal++; };
  const nombor = s => Number(String(s).replace(/,/g, ''));
  for (const tema of TEMA) {
    const ad = cerita.tema[tema], cari = p => ad.find(a => a.piece === p);
    L.push(`## ${tema}`, '', '| # | Carta | Angka dipaparkan |', '|---|---|---|');
    ad.forEach((a, i) => {
      const p = a.props, v = [];
      if (p.value !== undefined) v.push(String(p.value));
      for (const it of p.items ?? []) if (it.value !== undefined) v.push(`${it.label} ${it.value}`);
      if (p.values) v.push(p.values.join(', '));
      if (p.a?.value !== undefined) v.push(`${p.a.label ?? p.a.name} ${p.a.value}`, `${p.b.label ?? p.b.name} ${p.b.value}`);
      for (const r of p.rows ?? []) v.push(`${r.label}: ${(r.values ?? [r.a, r.b]).join(' / ')}`);
      L.push(`| ${i + 1} | ${a.piece} | ${v.join('; ') || '(teks sahaja)'} |`);
    });
    L.push('');
    const bar = cari('d3/bar-chart')?.props.items.map(d => d.value) ?? [];
    const jumlah = bar.reduce((a, b) => a + b, 0);
    const besar = cari('d3/big-number');
    if (besar) semak(nombor(besar.props.value) === jumlah, `jumlah borang mingguan ${jumlah.toLocaleString('en-US')} = nombor besar ${besar.props.value}`);
    const garis = cari('d3/line-chart')?.props;
    const nilaiGaris = garis ? (garis.values ?? garis.items.map(d => d.value)) : [];
    let kum = 0;
    const jangka = bar.map(v => +((kum += v) / cerita.sasaran * 100).toFixed(1));
    semak(JSON.stringify(nilaiGaris) === JSON.stringify(jangka), `kadar respons kumulatif ${nilaiGaris.join(', ')} = jumlah kumulatif / sasaran x 100 (${jangka.join(', ')})`);
    const donat = cari('d3/donut')?.props;
    if (donat?.items) semak(donat.items.reduce((a, b) => a + b.value, 0) === 100, `peratus kaedah respons berjumlah 100`);
    if (donat?.value !== undefined) semak(donat.value === jangka[jangka.length - 1], `kadar donat ${donat.value}% = kadar minggu terakhir ${jangka[jangka.length - 1]}%`);
    L.push('');
  }
  L.push(`Formula kadar respons: jumlah borang kumulatif / ${cerita.sasaran} x 100, dibundarkan 1 titik perpuluhan.`, '');
  return {gagal, teks: L.join('\n')};
}

// ---------------------------------------------------------------- pelayan statik (akar = folder ini)
const MIME = {'.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.json': 'application/json; charset=utf-8',
  '.ttf': 'font/ttf', '.png': 'image/png', '.jpg': 'image/jpeg', '.txt': 'text/plain; charset=utf-8', '.md': 'text/plain; charset=utf-8'};
const server = createServer((req, res) => {
  const url = decodeURIComponent(new URL(req.url, 'http://x').pathname);
  const fail = normalize(join(here, url === '/' ? 'pentas.html' : url));
  if (!fail.startsWith(here + sep) || !existsSync(fail) || !statSync(fail).isFile()) { res.writeHead(404); res.end('Tiada'); return; }
  res.writeHead(200, {'Content-Type': MIME[extname(fail)] ?? 'application/octet-stream'});
  res.end(readFileSync(fail));
});
await new Promise(ok => server.listen(0, '127.0.0.1', ok));
const base = `http://127.0.0.1:${server.address().port}`;

if (lihat) {
  console.log(`Buka dalam pelayar:\n${TEMA.map(t => `  ${base}/pentas.html?tema=${t}`).join('\n')}\nTekan Ctrl+C untuk berhenti.`);
} else {
  const sd = semakData();
  mkdirSync(join(here, 'out'), {recursive: true});
  writeFileSync(join(here, 'out', 'semakan-data.md'), sd.teks);
  if (sd.gagal) { console.error(`BERHENTI: ${sd.gagal} semakan data gagal. Lihat out/semakan-data.md. Tiada video dirender.`); server.close(); process.exit(3); }
  console.log('Semakan data: semua lulus (out/semakan-data.md)');

  const require = createRequire(import.meta.url);
  const {chromium} = require(process.env.PLAYWRIGHT_PATH || 'playwright');
  const browser = await chromium.launch({executablePath: process.env.CHROMIUM_PATH || undefined, args: ['--no-sandbox']});
  const pratonton = [];
  for (const tema of pilihan) {
    const page = await browser.newPage({viewport: {width: 1080, height: 1920}, deviceScaleFactor: 1});
    const ralat = [];
    page.on('pageerror', e => ralat.push(e.message));
    page.on('console', m => { if (m.type() === 'error') ralat.push(m.text()); });
    await page.addInitScript(() => { window.__RENDER__ = true; });
    await page.goto(`${base}/pentas.html?tema=${tema}`);
    try { await page.evaluate(() => window.ready); } catch (e) { console.error(`Ralat tema ${tema}:`, e.message, ralat); process.exit(4); }
    const total = await page.evaluate(() => window.TOTAL), scenes = await page.evaluate(() => window.SCENES);
    const frames = pegun ? 0 : Math.round(total * fps), out = join(here, 'out', `${tema}.mp4`);
    const ff = pegun ? null : spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-i', '-',
      '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20', '-movflags', '+faststart', out], {stdio: ['pipe', 'inherit', 'inherit']});
    for (let f = 0; f < frames; f++) {
      await page.evaluate(t => window.draw(t), f / fps);
      const buf = await page.screenshot({type: 'png'});
      if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
      if (f % fps === 0) process.stdout.write(`\r${tema}: ${f}/${frames}`);
    }
    if (ff) { ff.stdin.end(); await new Promise(r => ff.on('close', r)); }
    // Satu bingkai pegun bagi setiap adegan, selepas animasi masuk selesai (sebelum pudar keluar).
    for (const [i, s] of scenes.entries()) {
      const fail = join(here, 'out', `${tema}-adegan${i + 1}.png`);
      await page.evaluate(t => window.draw(t), s.start + s.dur - (cerita.tahan ?? 1.5) * .6);
      await page.screenshot({path: fail});
      if (['d3/bar-chart', 'd3/line-chart', 'd3/ranking'].includes(s.piece)) pratonton.push(fail);
    }
    if (ralat.length) console.warn(`\nAmaran ${tema}:`, [...new Set(ralat)].join(' | '));
    console.log(`\r${tema}: siap ${pegun ? 'bingkai pegun' : out} (${total.toFixed(1)} s, ${fps} fps, ${scenes.length} adegan)`);
    await page.close();
  }
  await browser.close();
  // Pratonton: 3 carta setiap tema (bar, garis, ranking), satu baris setiap tema.
  if (pilihan.length === TEMA.length && pratonton.length === 9) {
    const tmp = join(here, 'out', '_p');
    mkdirSync(tmp, {recursive: true});
    pratonton.forEach((f, i) => writeFileSync(join(tmp, `${String(i).padStart(2, '0')}.png`), readFileSync(f)));
    const r = spawnSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', '1', '-i', join(tmp, '%02d.png'),
      '-vf', 'scale=360:640,tile=3x3', '-frames:v', '1', join(here, 'pratonton.png')], {stdio: 'inherit'});
    rmSync(tmp, {recursive: true, force: true});
    if (r.status === 0) console.log('Pratonton: pratonton.png');
  }
}
if (!lihat) server.close();

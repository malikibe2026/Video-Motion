// Sari kata mengikut suara.
//   node ../../.claude/skills/motion-video/scripts/video.mjs transcribe --language ms   (menulis out/voice/words.json)
//   node tools/sarikata.mjs
//   node tools/timeline.mjs 3.5                                                        (panjang babak ikut suara)
// Membaca sarikata.json (teks setiap kiu, mengikut susunan suara) dan out/voice/words.json (masa setiap perkataan,
// jam video). Kiu yang ada "masa" (saat fail suara, satu pasang setiap perkataan) mengatasi masa Whisper: untuk baris
// yang Whisper salah dengar.
// Menulis:
//   out/voice/words.json  masa perkataan yang sudah dibetulkan, untuk trek kapsyen (data-captions)
//   out/subtitles.srt     fail sari kata
//   out/subtitles.vtt
import { readFileSync, writeFileSync } from "node:fs";

const video = JSON.parse(readFileSync("video.json", "utf8"));
const mulaSuara = video.voiceover?.start ?? 0;
const { kiu } = JSON.parse(readFileSync("sarikata.json", "utf8"));
const fail = "out/voice/words.json";
const { words, ...lain } = JSON.parse(readFileSync(fail, "utf8"));

const norm = (s) => s.toLowerCase().normalize("NFKD").replace(/[^\p{L}\p{N}]/gu, "");
let i = 0;
const rows = kiu.map((k, n) => {
  const teks = k.teks.split(/\s+/).filter(Boolean);
  const ws = words.slice(i, i + teks.length);
  i += teks.length;
  teks.forEach((t, j) => {
    if (!ws[j] || norm(ws[j].text) !== norm(t)) throw new Error(`Kiu ${n + 1}: perkataan "${t}" tidak sepadan dengan suara ("${ws[j]?.text}"). Jalankan transcribe semula selepas mengubah teks.`);
  });
  if (k.masa) {
    if (k.masa.length !== ws.length) throw new Error(`Kiu ${n + 1}: "masa" perlu ${ws.length} pasang, satu setiap perkataan`);
    k.masa.forEach(([a, b], j) => Object.assign(ws[j], { start: +(a + mulaSuara).toFixed(3), end: +(b + mulaSuara).toFixed(3) }));
  }
  return { teks: k.teks, ws };
});
if (i !== words.length) throw new Error(`sarikata.json ada ${i} perkataan, suara ada ${words.length}`);
writeFileSync(fail, JSON.stringify({ words, ...lain }, null, 1));

const LINE = 42;
// Pecah teks kepada baris <= 42 aksara, lebih suka memecah selepas tanda baca.
function wrap(s) {
  if (s.length <= LINE) return [s];
  const ws = s.split(" ");
  let best = null;
  for (let k = 1; k < ws.length; k++) {
    const a = ws.slice(0, k).join(" "), b = ws.slice(k).join(" ");
    const lebih = Math.max(0, a.length - LINE) + Math.max(0, b.length - LINE);
    const score = lebih * 100 + Math.abs(a.length - b.length) - (/[.,:;?!]["”’]?$/.test(a) ? 12 : 0);
    if (!best || score < best.score) best = { score, lines: [a, b] };
  }
  return best.lines;
}
// Kiu melebihi dua baris dipecah dua di antara perkataan, di tanda baca terdekat tengah.
function pecah(ws) {
  const teks = ws.map((w) => w.text).join(" ");
  if (teks.length <= LINE * 2) return [ws];
  let best = null;
  for (let j = 1; j < ws.length; j++) {
    const a = ws.slice(0, j).map((w) => w.text).join(" ");
    const score = Math.abs(a.length - teks.length / 2) - (/[,:;?!.]["”’]?$/.test(a) ? 40 : 0);
    if (!best || score < best.score) best = { score, j };
  }
  return [...pecah(ws.slice(0, best.j)), ...pecah(ws.slice(best.j))];
}
const kumpulan = rows.flatMap((r) => pecah(r.ws));
const cues = kumpulan.map((ws, k) => {
  const seterusnya = kumpulan[k + 1]?.[0].start ?? Infinity;
  return { start: ws[0].start, end: Math.min(ws.at(-1).end + 0.5, seterusnya - 0.05), lines: wrap(ws.map((w) => w.text).join(" ")) };
});
const ts = (t, sep) => {
  const ms = Math.round(t * 1000);
  const p = (n, w = 2) => String(n).padStart(w, "0");
  return `${p(Math.floor(ms / 3600000))}:${p(Math.floor(ms / 60000) % 60)}:${p(Math.floor(ms / 1000) % 60)}${sep}${p(ms % 1000, 3)}`;
};
writeFileSync("out/subtitles.srt", cues.map((r, k) => `${k + 1}\n${ts(r.start, ",")} --> ${ts(r.end, ",")}\n${r.lines.join("\n")}\n`).join("\n"));
writeFileSync("out/subtitles.vtt", "WEBVTT\n\n" + cues.map((r) => `${ts(r.start, ".")} --> ${ts(r.end, ".")}\n${r.lines.join("\n")}\n`).join("\n"));
console.log(`${words.length} perkataan, ${cues.length} kiu, suara tamat ${words.at(-1).end.toFixed(2)} s (jam video)`);
const pendek = words.filter((w) => w.end - w.start < 0.1);
if (pendek.length) console.log(`Semak masa (perkataan < 0.1 s): ${pendek.map((w) => `${w.text} @${w.start.toFixed(2)}`).join(", ")}`);

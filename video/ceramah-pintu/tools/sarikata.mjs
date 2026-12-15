// Sari kata daripada sarikata.json (tiada suara: masa ditetapkan dengan tangan).
//   node tools/sarikata.mjs
// Menulis:
//   out/voice/words.json  masa setiap perkataan, untuk trek kapsyen dalam adegan (data-captions)
//   out/subtitles.srt     fail sari kata, satu kiu setiap baris sarikata.json
//   out/subtitles.vtt
// Dalam satu kiu, masa dibahagi ikut panjang perkataan. Perkataan terakhir tamat 0.45 s sebelum kiu tamat,
// kerana trek kapsyen menahan baris 0.6 s selepas perkataan terakhir.
import { readFileSync, writeFileSync, mkdirSync } from "node:fs";

const { kiu } = JSON.parse(readFileSync("sarikata.json", "utf8"));
const words = [];
kiu.forEach((k, i) => {
  if (!(k.tamat > k.mula)) throw new Error(`Kiu ${i + 1}: tamat mesti selepas mula`);
  if (kiu[i + 1] && kiu[i + 1].mula < k.tamat) throw new Error(`Kiu ${i + 1} bertindih dengan kiu ${i + 2}`);
  const ws = k.teks.split(/\s+/).filter(Boolean);
  const berat = ws.map((w) => 2 + w.replace(/[^\p{L}\p{N}]/gu, "").length);
  const jumlah = berat.reduce((a, b) => a + b, 0);
  const akhir = k.tamat - 0.45;
  let t = k.mula;
  ws.forEach((w, j) => {
    const d = ((akhir - k.mula) * berat[j]) / jumlah;
    words.push({ text: w, start: +t.toFixed(3), end: +(t + d - 0.02).toFixed(3) });
    t += d;
  });
});

mkdirSync("out/voice", { recursive: true });
writeFileSync("out/voice/words.json", JSON.stringify({ words }, null, 1));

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
// Kiu melebihi dua baris dipecah dua di tanda baca terdekat tengah; masa dibahagi ikut panjang.
function pecah(k) {
  if (k.teks.length <= LINE * 2) return [k];
  const ws = k.teks.split(" ");
  let best = null;
  for (let j = 1; j < ws.length; j++) {
    const a = ws.slice(0, j).join(" ");
    const score = Math.abs(a.length - k.teks.length / 2) - (/[,:;?!.]["”’]?$/.test(a) ? 40 : 0);
    if (!best || score < best.score) best = { score, j };
  }
  const a = ws.slice(0, best.j).join(" "), b = ws.slice(best.j).join(" ");
  const tengah = k.mula + ((k.tamat - k.mula) * a.length) / k.teks.length;
  return [...pecah({ mula: k.mula, tamat: tengah, teks: a }), ...pecah({ mula: tengah + 0.04, tamat: k.tamat, teks: b })];
}
const ts = (t, sep) => {
  const ms = Math.round(t * 1000);
  const p = (n, w = 2) => String(n).padStart(w, "0");
  return `${p(Math.floor(ms / 3600000))}:${p(Math.floor(ms / 60000) % 60)}:${p(Math.floor(ms / 1000) % 60)}${sep}${p(ms % 1000, 3)}`;
};
const rows = kiu.flatMap(pecah).map((k) => ({ start: k.mula, end: k.tamat, lines: wrap(k.teks) }));
writeFileSync("out/subtitles.srt", rows.map((r, i) => `${i + 1}\n${ts(r.start, ",")} --> ${ts(r.end, ",")}\n${r.lines.join("\n")}\n`).join("\n"));
writeFileSync("out/subtitles.vtt", "WEBVTT\n\n" + rows.map((r) => `${ts(r.start, ".")} --> ${ts(r.end, ".")}\n${r.lines.join("\n")}\n`).join("\n"));
const panjang = rows.filter((r) => r.lines.some((l) => l.length > LINE));
console.log(`${words.length} perkataan, ${rows.length} kiu, tamat ${rows.at(-1).end.toFixed(1)} s` + (panjang.length ? `; AMARAN: ${panjang.length} kiu melebihi ${LINE} aksara sebaris` : ""));
const laju = kiu.map((k, i) => ({ i: i + 1, wps: k.teks.split(/\s+/).length / (k.tamat - k.mula) })).filter((x) => x.wps > 3.1);
if (laju.length) console.log("Terlalu laju (>3.1 perkataan/s): " + laju.map((x) => `kiu ${x.i} ${x.wps.toFixed(2)}`).join(", "));

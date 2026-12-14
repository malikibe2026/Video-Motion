// Isi teks daripada teks.js ke dalam adegan, dan lukis jam rakaman serta bar kemajuan daripada masa video.
// Muatkan di hujung <body>: ia berjalan sebelum DOMContentLoaded, jadi data-split motion.js memecah teks yang sudah diisi.
(() => {
  const T = window.TEKS;
  const ambil = (jalan) => jalan.split('.').reduce((o, k) => (o == null ? o : o[k]), T);
  const lepas = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
  const tanda = (s) => lepas(s)
    .replace(/\*([^*]+)\*/g, '<em>$1</em>')
    .replace(/\(([^)]+)\)/g, '<span class="kurung">($1)</span>');

  for (const el of document.querySelectorAll('[data-teks]')) {
    const v = ambil(el.dataset.teks);
    if (v == null) { console.error('teks.js: tiada ' + el.dataset.teks); continue; }
    el.innerHTML = tanda(v);
  }
  for (const el of document.querySelectorAll('[data-nombor]')) {
    const v = ambil(el.dataset.nombor);
    if (v != null) el.dataset.count = v;
  }
  for (const el of document.querySelectorAll('[data-dari]')) {
    const v = ambil(el.dataset.dari);
    if (v != null) el.dataset.from = v;
  }

  // Jam "REC mm:ss" dan bar kemajuan: masa video = data-mula adegan + ms.
  const mula = Number(document.body.dataset.mula ?? 0);
  const jumlah = Number(document.body.dataset.jumlah ?? 60);
  const jam = document.querySelector('[data-jam]');
  const bar = document.querySelector('.kaki .bar i');
  const dua = (n) => String(n).padStart(2, '0');
  window.__video.on((ms) => {
    const s = mula + ms / 1000;
    if (jam) jam.textContent = `REC ${dua(Math.floor(s / 60))}:${dua(Math.floor(s % 60))}`;
    if (bar) bar.style.width = `${Math.min(100, (s / jumlah) * 100)}%`;
  });
})();

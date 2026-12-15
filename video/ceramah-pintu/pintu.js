// Isi teks daripada teks.js ke dalam adegan, dan lukis bar kemajuan kepala daripada masa video.
// Muatkan di hujung <body>: ia berjalan sebelum DOMContentLoaded, jadi data-split motion.js memecah teks yang sudah diisi.
//   *perkataan*  kata kunci (tajuk: merah serif condong)
//   (kurungan)   tambahan penterjemah, kelabu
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
    el.innerHTML = el.namespaceURI === 'http://www.w3.org/2000/svg' ? lepas(v) : tanda(v);
  }
  for (const el of document.querySelectorAll('[data-nombor]')) {
    const v = ambil(el.dataset.nombor);
    if (v != null) el.dataset.count = v;
  }

  // Kepala: bar kemajuan = (mula babak + ms) / jumlah video. Mula dan jumlah datang daripada out/anchors.js
  // (tools/timeline.mjs, ikut suara); tanpanya, data-mula pada <body> dan jumlah 114.5 s.
  const S = window.__SCENES;
  const id = decodeURIComponent(location.pathname.split('/').pop().replace(/\.html$/, ''));
  const mula = S?.[id] ? S[id].start : Number(document.body.dataset.mula ?? 0);
  const jumlah = S ? Object.values(S).reduce((n, b) => n + b.dur, 0) : Number(document.body.dataset.jumlah ?? 114.5);
  const bar = document.querySelector('.kepala .maju');
  if (bar) window.__video.on((ms) => {
    bar.style.width = `${Math.min(100, ((mula + ms / 1000) / jumlah) * 100)}%`;
  });
})();

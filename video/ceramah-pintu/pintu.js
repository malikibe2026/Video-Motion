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

  // Kepala: "01 / 08" dan bar kemajuan = (data-mula adegan + ms) / data-jumlah.
  const mula = Number(document.body.dataset.mula ?? 0);
  const jumlah = Number(document.body.dataset.jumlah ?? 95);
  const bar = document.querySelector('.kepala .maju');
  if (bar) window.__video.on((ms) => {
    bar.style.width = `${Math.min(100, ((mula + ms / 1000) / jumlah) * 100)}%`;
  });
})();

/* Drop-in IME Cosmos Edition 3.1 Explorer Widget (CC BY 4.0 / MIT)
 * Usage on adventuressmalik.com or storklife.org:
 *   <div id="ime-cosmos-portal"></div>
 *   <script src="ime-cosmos-widget.js" data-source="ime-cosmos-data.json"></script>
 */
(function () {
  const scriptEl = document.currentScript;
  const targetId = (scriptEl && scriptEl.dataset.target) || "ime-cosmos-portal";
  const dataUrl = (scriptEl && scriptEl.dataset.source) || "ime-cosmos-data.json";
  const host = document.getElementById(targetId);
  if (!host) return;

  function esc(s) {
    return String(s || "").replace(/[&<>"]/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c];
    });
  }

  host.innerHTML = '<div style="font-family:system-ui,sans-serif;padding:1rem;border:1px solid #dfe6f0;border-radius:12px;">Loading IME Cosmos Edition 3.1 Explorer...</div>';

  fetch(dataUrl)
    .then(function (r) {
      if (!r.ok) throw new Error("HTTP " + r.status);
      return r.json();
    })
    .then(function (data) {
      const postulates = data.postulates || [];
      const papers = (data.papers || []).filter(function (p) { return p.status === "published"; });
      const book = papers.find(function (p) { return p.id === "ime-cosmos-edition3"; });
      const sc = (data.ledger && data.ledger.summary_counts) || {};
      host.innerHTML = `
        <div style="font-family:system-ui,-apple-system,sans-serif;color:#172338;border:1px solid #dfe6f0;border-radius:14px;padding:1.25rem;background:#fff;">
          <div style="font-size:.75rem;text-transform:uppercase;letter-spacing:.1em;color:#1d4ed8;font-weight:700;">IME Cosmos &middot; Edition 3.1 (CC BY 4.0)</div>
          <h2 style="margin:.25rem 0 .4rem;font-size:1.35rem;">One Medium, Three Levels, and the Physics of the Plenum</h2>
          <p style="margin:0 0 1rem;color:#5a6982;font-size:.92rem;">Dr. Satinder Singh Malik &middot; ${postulates.length} Postulates &middot; The author classifies ${sc.met_total || 54} of ${sc.total_constraints || 76} constraints as met.</p>
          <p><a href="https://www.youtube.com/playlist?list=PLQch_V0fjvcA" target="_blank" rel="noopener">Watch the IME Cosmos lectures on YouTube</a></p>
          <input aria-label="Search postulates" id="ime-w-search" type="search" placeholder="Search 36 postulates..." style="width:100%;box-sizing:border-box;padding:.55rem .8rem;border:1px solid #cbd5e1;border-radius:8px;margin-bottom:1rem;font:inherit;">
          <div id="ime-w-list" style="display:grid;gap:.75rem;max-height:460px;overflow-y:auto;"></div>
          ${book ? `<div style="margin-top:1rem;padding-top:.75rem;border-top:1px solid #e2e8f0;font-size:.88rem;"><strong>Published Monograph:</strong> ${esc(book.title)}</div>` : ""}
        </div>`;

      const listEl = host.querySelector("#ime-w-list");
      const searchEl = host.querySelector("#ime-w-search");
      function render() {
        const q = (searchEl.value || "").trim().toLowerCase();
        const filtered = postulates.filter(function (p) {
          return !q || (p.title + " " + p.in_plain_words + " " + p.ime_cosmos + " " + p.standard_physics).toLowerCase().includes(q);
        });
        listEl.innerHTML = filtered.map(function (p) {
          return `
            <div style="border:1px solid #e2e8f0;border-radius:10px;padding:.8rem;background:#f8fafd;">
              <div style="font-weight:700;margin-bottom:.25rem;">Postulate ${p.number}. ${esc(p.title)}</div>
              <div style="font-size:.88rem;margin-bottom:.35rem;">${esc(p.in_plain_words)}</div>
              <div style="font-size:.8rem;color:#475569;"><em>Standing:</em> ${esc(p.standing)}</div>
            </div>`;
        }).join("");
      }
      searchEl.addEventListener("input", render);
      render();
    })
    .catch(function (err) {
      host.innerHTML = '<div style="font-family:system-ui,sans-serif;padding:1rem;border:1px solid #fecaca;border-radius:12px;color:#991b1b;">Could not load IME Cosmos data (' + esc(err.message) + ').</div>';
    });
}());

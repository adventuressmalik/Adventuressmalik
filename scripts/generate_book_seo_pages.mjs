import fs from "node:fs";
import path from "node:path";

const root = "D:/Adventuressmalik";
const catalog = JSON.parse(fs.readFileSync(path.join(root, "content/books/catalog.json"), "utf8"));
const base = "https://www.adventuressmalik.com";
const esc = (s) =>
  String(s ?? "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
const rightsMap = {
  "free-read": "Free Online Read",
  "free-download": "Free Download & Read",
  preview: "Online Preview",
  "purchase-only": "Published Edition",
  "coming-soon": "Upcoming Edition",
};
const canonicals = {};
let count = 0;

for (const b of catalog) {
  const slug = (b.slug || "").trim();
  if (!slug) continue;
  const title = b.title;
  const subtitle = b.subtitle || "";
  const author = b.author || "Dr Satinder Singh Malik";
  const lang = b.language || "en";
  const langLabel = lang === "hi" ? "Hindi (हिन्दी)" : "English";
  const category = b.category || "Books";
  const desc = (b.description || subtitle || title).trim();
  const edition = b.edition || "";
  const year = String(b.year || "");
  const isbn = (b.isbn || "").trim();
  const rights = b.rights || "free-read";
  const rightsLabel = rightsMap[rights] || rights;
  const cover = (b.cover || "").replace(/^\/+/, "");
  const chapters = Number(b.chapter_count || 0);
  const purchase = (b.purchase_url || "").trim();
  const audio = (b.audiobook_url || "").trim();
  const audioLen = (b.audiobook_length || "").trim();
  const hasReader = Boolean(b.chapters_dir || b.pdf || b.epub) && rights !== "purchase-only";
  const lm = b.last_updated || "2026-12-06";
  const canonical = `${base}/library/${slug}/`;
  const pageTitle = `${title} — Book by ${author}`;
  const metaDesc = `${desc} ${subtitle}`.trim().slice(0, 160);
  const coverAbs = cover ? `${base}/${cover}` : `${base}/assets/brand-logo.png`;

  const bookLd = {
    "@context": "https://schema.org",
    "@type": "Book",
    name: title,
    author: { "@type": "Person", name: author, url: `${base}/journey/` },
    inLanguage: lang,
    genre: category,
    url: canonical,
    description: desc,
    image: coverAbs,
    ...(year ? { datePublished: year } : {}),
    ...(isbn ? { isbn } : {}),
    ...(edition ? { bookEdition: edition } : {}),
  };
  const crumbLd = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    itemListElement: [
      { "@type": "ListItem", position: 1, name: "Home", item: `${base}/` },
      { "@type": "ListItem", position: 2, name: "Open Library", item: `${base}/library/` },
      { "@type": "ListItem", position: 3, name: title, item: canonical },
    ],
  };

  const ctas = [];
  if (hasReader) {
    ctas.push(`<a class="btn-primary" href="../read/?slug=${esc(slug)}">Read Online Free</a>`);
  }
  if (purchase) {
    ctas.push(`<a class="btn-secondary" href="${esc(purchase)}" target="_blank" rel="noopener noreferrer">Print / Store Edition</a>`);
  }
  if (audio) {
    ctas.push(`<a class="btn-secondary" href="${esc(audio)}" target="_blank" rel="noopener noreferrer">${esc(audioLen ? `Audiobook (${audioLen})` : "Listen Audiobook")}</a>`);
  }
  ctas.push(`<a class="btn-secondary" href="../">Back to Library</a>`);

  const meta = [
    `<span><strong>Language:</strong> ${esc(langLabel)}</span>`,
    `<span><strong>Category:</strong> ${esc(category)}</span>`,
    `<span><strong>Access:</strong> ${esc(rightsLabel)}</span>`,
  ];
  if (edition) meta.push(`<span><strong>Edition:</strong> ${esc(edition)}</span>`);
  if (year) meta.push(`<span><strong>Year:</strong> ${esc(year)}</span>`);
  if (chapters > 0) meta.push(`<span><strong>Chapters:</strong> ${chapters}</span>`);
  if (isbn) meta.push(`<span><strong>ISBN:</strong> ${esc(isbn)}</span>`);

  const html = `<!DOCTYPE html>
<html lang="${esc(lang)}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>${esc(pageTitle)}</title>
<meta name="description" content="${esc(metaDesc)}">
<link rel="canonical" href="${esc(canonical)}">
<meta name="robots" content="index, follow">
<meta property="og:type" content="book">
<meta property="og:title" content="${esc(pageTitle)}">
<meta property="og:description" content="${esc(metaDesc)}">
<meta property="og:url" content="${esc(canonical)}">
<meta property="og:image" content="${esc(coverAbs)}">
<meta name="theme-color" content="#E2F2FC">
<link rel="icon" href="../../favicon.ico?v=20261206g" sizes="any">
<link rel="apple-touch-icon" href="../../apple-touch-icon.png?v=20261206g">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Libre+Baskerville:ital,wght@0,400;0,700;1,400&family=Literata:ital,opsz,wght@0,7..72,400;0,7..72,600;1,7..72,400&family=Source+Sans+3:wght@400;600;700&display=swap">
<link rel="stylesheet" href="../../assets/css/site.css?v=20261227a">
<style>
.book-detail{max-width:62rem;margin:2rem auto 4rem;padding:0 1.25rem;display:grid;gap:2rem;grid-template-columns:minmax(0,280px) minmax(0,1fr);align-items:start}
@media(max-width:48rem){.book-detail{grid-template-columns:1fr}.book-cover img{max-width:240px;margin:0 auto}}
.book-cover img{width:100%;height:auto;border-radius:12px;box-shadow:0 12px 32px rgba(11,42,79,.18);display:block}
.book-kicker{font-size:.8rem;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#2B4865;margin:0 0 .5rem}
.book-meta{display:flex;flex-wrap:wrap;gap:.65rem 1.25rem;font-size:.92rem;margin:1.1rem 0 1.4rem;padding:.85rem 1rem;border-radius:10px;border:1px solid rgba(11,61,107,.16);background:rgba(255,255,255,.65)}
.book-actions{display:flex;flex-wrap:wrap;gap:.7rem;margin-top:1.4rem}
.btn-primary,.btn-secondary{display:inline-flex;align-items:center;padding:.68rem 1.25rem;border-radius:999px;font-weight:700;text-decoration:none;font-size:.94rem}
.btn-primary{background:#0B3D6B;color:#fff}.btn-secondary{background:#fff;color:#0B3D6B;border:1.5px solid rgba(11,61,107,.28)}
.crumbs{max-width:62rem;margin:1.25rem auto 0;padding:0 1.25rem;font-size:.88rem;color:#2B4865}.crumbs a{color:inherit}
</style>
<script type="application/ld+json">${JSON.stringify(bookLd)}</script>
<script type="application/ld+json">${JSON.stringify(crumbLd)}</script>
</head>
<body>
<a class="skip-link" href="#main-content">Skip to content</a>
<header class="topbar"><a class="brand" href="../../index.html"><img src="../../assets/brand-logo.png" alt="Dr Satinder Singh Malik" width="40" height="40" decoding="async"><span class="brand-text"><span class="brand-name">Dr Satinder Singh Malik</span><span class="brand-sub">Aviator · Author · Researcher</span></span></a>
<nav class="topnav" aria-label="Primary"><ul class="navlinks"><li><a href="../../index.html">Home</a></li><li><a href="../" aria-current="page">Open Library</a></li><li><a href="../../science/">Science &amp; IME Cosmos</a></li><li><a href="../../philosophy/">Philosophy</a></li></ul></nav></header>
<nav class="crumbs" aria-label="Breadcrumb"><a href="../../">Home</a> › <a href="../">Open Library</a> › <span>${esc(title)}</span></nav>
<main id="main-content" class="book-detail">
<div class="book-cover">${cover ? `<img src="../../${esc(cover)}" alt="${esc(title)} book cover" width="320" height="480" loading="eager">` : ""}</div>
<div>
<p class="book-kicker">${esc(category)} · ${esc(rightsLabel)}</p>
<h1>${esc(title)}</h1>
${subtitle ? `<p style="font-size:1.12rem;color:#2B4865;margin-top:.35rem">${esc(subtitle)}</p>` : ""}
<p style="font-size:1.02rem;line-height:1.7;margin-top:1rem">${esc(desc)}</p>
<div class="book-meta">${meta.join("")}</div>
<p style="font-size:.86rem;color:#2B4865">Author: <a href="../../journey/">${esc(author)}</a> · Updated ${esc(lm)}</p>
<div class="book-actions">${ctas.join(" ")}</div>
</div></main></body></html>`;

  const dir = path.join(root, "library", slug);
  fs.mkdirSync(dir, { recursive: true });
  fs.writeFileSync(path.join(dir, "index.html"), html, "utf8");
  canonicals[slug] = [canonical, lm];
  count += 1;
}

const smPath = path.join(root, "sitemap.xml");
let xml = fs.readFileSync(smPath, "utf8");
xml = xml.replace(
  /<url><loc>https:\/\/www\.adventuressmalik\.com\/library\/read\/\?slug=([a-z0-9\-]+)<\/loc><lastmod>[^<]+<\/lastmod><priority>[^<]+<\/priority><\/url>/g,
  (m, slug) => {
    if (canonicals[slug]) {
      return `<url><loc>${canonicals[slug][0]}</loc><lastmod>${canonicals[slug][1]}</lastmod><priority>0.7</priority></url>`;
    }
    return m;
  },
);
fs.writeFileSync(smPath, xml, "utf8");
console.log("GENERATED_BOOKS:", count);

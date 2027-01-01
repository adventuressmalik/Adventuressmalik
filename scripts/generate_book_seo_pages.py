#!/usr/bin/env python3
"""
Generate static, self-canonical SEO landing pages for every book in
content/books/catalog.json at /library/<slug>/index.html, and update
sitemap.xml so all book URLs point at unique canonical landing pages
instead of generic /library/read/?slug=... query shells.

Preserves /library/read/?slug=... reader and Hanle film/article entries verbatim.
"""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG_PATH = ROOT / "content" / "books" / "catalog.json"
LIBRARY_DIR = ROOT / "library"
SITEMAP_PATH = ROOT / "sitemap.xml"
BASE_URL = "https://www.adventuressmalik.com"

RIGHTS_LABELS = {
    "free-read": "Free Online Read",
    "free-download": "Free Download & Read",
    "preview": "Online Preview",
    "purchase-only": "Published Edition",
    "coming-soon": "Upcoming Edition",
}


def render_book_page(book: dict) -> str:
    slug = book["slug"]
    title = book["title"]
    subtitle = book.get("subtitle") or ""
    author = book.get("author") or "Dr Satinder Singh Malik"
    lang = book.get("language") or "en"
    lang_label = "Hindi (हिन्दी)" if lang == "hi" else "English"
    category = book.get("category") or "Books"
    desc = (book.get("description") or subtitle or title).strip()
    edition = book.get("edition") or ""
    year = str(book.get("year") or "")
    isbn = (book.get("isbn") or "").strip()
    rights = book.get("rights") or "free-read"
    rights_label = RIGHTS_LABELS.get(rights, rights.replace("-", " ").title())
    cover = (book.get("cover") or "").lstrip("/")
    chapter_count = int(book.get("chapter_count") or 0)
    purchase_url = (book.get("purchase_url") or "").strip()
    audiobook_url = (book.get("audiobook_url") or "").strip()
    audiobook_len = (book.get("audiobook_length") or "").strip()
    has_reader = bool(book.get("chapters_dir") or book.get("pdf") or book.get("epub")) and rights != "purchase-only"
    last_updated = book.get("last_updated") or "2026-12-06"

    canonical = f"{BASE_URL}/library/{slug}/"
    page_title = f"{title} — Book by {author}"
    meta_desc = f"{desc} {subtitle}".strip()[:160]
    cover_abs = f"{BASE_URL}/{cover}" if cover else f"{BASE_URL}/assets/brand-logo.png"

    book_schema = {
        "@context": "https://schema.org",
        "@type": "Book",
        "name": title,
        "author": {"@type": "Person", "name": author, "url": f"{BASE_URL}/journey/"},
        "inLanguage": lang,
        "genre": category,
        "url": canonical,
        "description": desc,
        "image": cover_abs,
    }
    if year:
        book_schema["datePublished"] = year
    if isbn:
        book_schema["isbn"] = isbn
    if edition:
        book_schema["bookEdition"] = edition

    breadcrumb_schema = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{BASE_URL}/"},
            {"@type": "ListItem", "position": 2, "name": "Open Library", "item": f"{BASE_URL}/library/"},
            {"@type": "ListItem", "position": 3, "name": title, "item": canonical},
        ],
    }

    cta_buttons = []
    if has_reader:
        cta_buttons.append(
            f'<a class="btn-primary" href="../read/?slug={html.escape(slug, quote=True)}">Read Online Free</a>'
        )
    if purchase_url:
        cta_buttons.append(
            f'<a class="btn-secondary" href="{html.escape(purchase_url, quote=True)}" target="_blank" rel="noopener noreferrer">Print / Store Edition</a>'
        )
    if audiobook_url:
        lbl = f"Audiobook ({audiobook_len})" if audiobook_len else "Listen Audiobook"
        cta_buttons.append(
            f'<a class="btn-secondary" href="{html.escape(audiobook_url, quote=True)}" target="_blank" rel="noopener noreferrer">{html.escape(lbl)}</a>'
        )
    cta_buttons.append('<a class="btn-secondary" href="../">Back to Library</a>')

    meta_rows = [
        f"<span><strong>Language:</strong> {html.escape(lang_label)}</span>",
        f"<span><strong>Category:</strong> {html.escape(category)}</span>",
        f"<span><strong>Access:</strong> {html.escape(rights_label)}</span>",
    ]
    if edition:
        meta_rows.append(f"<span><strong>Edition:</strong> {html.escape(edition)}</span>")
    if year:
        meta_rows.append(f"<span><strong>Year:</strong> {html.escape(year)}</span>")
    if chapter_count > 0:
        meta_rows.append(f"<span><strong>Chapters:</strong> {chapter_count}</span>")
    if isbn:
        meta_rows.append(f"<span><strong>ISBN:</strong> {html.escape(isbn)}</span>")

    cover_html = (
        f'<img src="../../{html.escape(cover, quote=True)}" alt="{html.escape(title, quote=True)} book cover" width="320" height="480" loading="eager">'
        if cover
        else ""
    )

    return f"""<!DOCTYPE html>
<html lang="{html.escape(lang, quote=True)}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(page_title)}</title>
<meta name="description" content="{html.escape(meta_desc, quote=True)}">
<link rel="canonical" href="{html.escape(canonical, quote=True)}">
<meta name="robots" content="index, follow">
<meta property="og:type" content="book">
<meta property="og:title" content="{html.escape(page_title, quote=True)}">
<meta property="og:description" content="{html.escape(meta_desc, quote=True)}">
<meta property="og:url" content="{html.escape(canonical, quote=True)}">
<meta property="og:image" content="{html.escape(cover_abs, quote=True)}">
<meta name="theme-color" content="#E2F2FC">
<link rel="icon" href="../../favicon.ico?v=20261206g" sizes="any">
<link rel="apple-touch-icon" href="../../apple-touch-icon.png?v=20261206g">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Libre+Baskerville:ital,wght@0,400;0,700;1,400&family=Literata:ital,opsz,wght@0,7..72,400;0,7..72,600;1,7..72,400&family=Source+Sans+3:wght@400;600;700&display=swap">
<link rel="stylesheet" href="../../assets/css/site.css?v=20261227a">
<style>
  .book-detail {{ max-width: 62rem; margin: 2rem auto 4rem; padding: 0 1.25rem; display: grid; gap: 2rem; grid-template-columns: minmax(0, 280px) minmax(0, 1fr); align-items: start; }}
  @media (max-width: 48rem) {{ .book-detail {{ grid-template-columns: 1fr; }} .book-cover img {{ max-width: 240px; margin: 0 auto; }} }}
  .book-cover img {{ width: 100%; height: auto; border-radius: 12px; box-shadow: 0 12px 32px rgba(11, 42, 79, 0.18); display: block; }}
  .book-kicker {{ font-size: 0.8rem; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase; color: var(--muted, #2B4865); margin: 0 0 0.5rem; }}
  .book-meta {{ display: flex; flex-wrap: wrap; gap: 0.65rem 1.25rem; font-size: 0.92rem; margin: 1.1rem 0 1.4rem; padding: 0.85rem 1rem; border-radius: 10px; border: 1px solid var(--line, rgba(11,61,107,0.16)); background: rgba(255,255,255,0.65); }}
  .book-actions {{ display: flex; flex-wrap: wrap; gap: 0.7rem; margin-top: 1.4rem; }}
  .btn-primary, .btn-secondary {{ display: inline-flex; align-items: center; padding: 0.68rem 1.25rem; border-radius: 999px; font-weight: 700; text-decoration: none; font-size: 0.94rem; }}
  .btn-primary {{ background: #0B3D6B; color: #FFFFFF; }}
  .btn-secondary {{ background: #FFFFFF; color: #0B3D6B; border: 1.5px solid rgba(11,61,107,0.28); }}
  .crumbs {{ max-width: 62rem; margin: 1.25rem auto 0; padding: 0 1.25rem; font-size: 0.88rem; color: var(--muted, #2B4865); }}
  .crumbs a {{ color: inherit; }}
</style>
<script type="application/ld+json">{json.dumps(book_schema, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(breadcrumb_schema, ensure_ascii=False)}</script>
</head>
<body>
<a class="skip-link" href="#main-content">Skip to content</a>
<header class="topbar">
  <a class="brand" href="../../index.html">
    <img src="../../assets/brand-logo.png" alt="Dr Satinder Singh Malik" width="40" height="40" decoding="async">
    <span class="brand-text">
      <span class="brand-name">Dr Satinder Singh Malik</span>
      <span class="brand-sub">Aviator · Author · Researcher</span>
    </span>
  </a>
  <nav class="topnav" aria-label="Primary">
    <ul class="navlinks">
      <li><a href="../../index.html">Home</a></li>
      <li><a href="../" aria-current="page">Open Library</a></li>
      <li><a href="../../science/">Science &amp; IME Cosmos</a></li>
      <li><a href="../../philosophy/">Philosophy</a></li>
    </ul>
  </nav>
</header>
<nav class="crumbs" aria-label="Breadcrumb">
  <a href="../../">Home</a> › <a href="../">Open Library</a> › <span>{html.escape(title)}</span>
</nav>
<main id="main-content" class="book-detail">
  <div class="book-cover">{cover_html}</div>
  <div>
    <p class="book-kicker">{html.escape(category)} · {html.escape(rights_label)}</p>
    <h1>{html.escape(title)}</h1>
    {f'<p style="font-size:1.12rem;color:#2B4865;margin-top:0.35rem;">{html.escape(subtitle)}</p>' if subtitle else ''}
    <p style="font-size:1.02rem;line-height:1.7;margin-top:1rem;">{html.escape(desc)}</p>
    <div class="book-meta">{''.join(meta_rows)}</div>
    <p style="font-size:0.86rem;color:#2B4865;">Author: <a href="../../journey/">{html.escape(author)}</a> · Updated {html.escape(last_updated)}</p>
    <div class="book-actions">{' '.join(cta_buttons)}</div>
  </div>
</main>
</body>
</html>
"""


def main() -> None:
    catalog = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
    generated = 0
    canonical_urls = {}

    for book in catalog:
        slug = book.get("slug", "").strip()
        if not slug:
            continue
        out_dir = LIBRARY_DIR / slug
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "index.html").write_text(render_book_page(book), encoding="utf-8")
        canonical_urls[slug] = (f"{BASE_URL}/library/{slug}/", book.get("last_updated") or "2026-12-06")
        generated += 1

    # Update sitemap.xml: replace ?slug=... URLs with canonical /library/<slug>/ URLs
    xml = SITEMAP_PATH.read_text(encoding="utf-8")
    def repl(m: re.Match) -> str:
        slug = m.group(1)
        if slug in canonical_urls:
            loc, lm = canonical_urls[slug]
            return f"<url><loc>{loc}</loc><lastmod>{lm}</lastmod><priority>0.7</priority></url>"
        return m.group(0)

    new_xml = re.sub(
        r"<url><loc>https://www\.adventuressmalik\.com/library/read/\?slug=([a-z0-9\-]+)</loc><lastmod>[^<]+</lastmod><priority>[^<]+</priority></url>",
        repl,
        xml,
    )
    SITEMAP_PATH.write_text(new_xml, encoding="utf-8")
    print(f"Generated {generated} static canonical book landing pages and updated sitemap.xml.")


if __name__ == "__main__":
    main()

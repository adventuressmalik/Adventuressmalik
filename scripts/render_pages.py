#!/usr/bin/env python3
"""
Renders all static HTML pages for adventuressmalik.com (D:\Adventuressmalik)
using a shared header, streamlined navigation, breadcrumbs, footer, Hindi/English i18n, GTM, and SEO JSON-LD.
"""
import html
import json
from pathlib import Path

APEX_DIR = Path(__file__).resolve().parent.parent
ASSET_VER = "20261227a"
GOOGLE_FONTS = (
    "https://fonts.googleapis.com/css2?"
    "family=Libre+Baskerville:ital,wght@0,400;0,700;1,400&"
    "family=Literata:ital,opsz,wght@0,7..72,400;0,7..72,600;1,7..72,400&"
    "family=Tiro+Devanagari+Hindi:ital@0;1&"
    "family=Noto+Sans+Devanagari:wght@400;600;700&"
    "family=Source+Sans+3:wght@400;600;700&display=swap"
)

GTM_HEAD = """<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-N2K72DXR"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
</script>"""


def page_head(title: str, description: str, canonical_path: str, prefix: str = "", extra_head: str = "", schema_json: str = ""):
    canon = f"https://www.adventuressmalik.com{canonical_path}"
    schema_tag = f'<script type="application/ld+json">\n{schema_json}\n</script>' if schema_json else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(description)}">
<meta name="author" content="Dr Satinder Singh Malik">
<link rel="canonical" href="{canon}">
<meta name="theme-color" content="#E2F2FC">
<link rel="icon" href="{prefix}favicon.ico?v=20261206g" sizes="any">
<link rel="icon" href="{prefix}favicon-48x48.png?v=20261206g" type="image/png" sizes="48x48">
<link rel="icon" href="{prefix}favicon-192x192.png?v=20261206g" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="{prefix}apple-touch-icon.png?v=20261206g">
<meta property="og:site_name" content="Dr Satinder Singh Malik">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(description)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="https://www.adventuressmalik.com/assets/hero-malik-1240.webp">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{html.escape(title)}">
<meta name="twitter:description" content="{html.escape(description)}">
{GTM_HEAD}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{GOOGLE_FONTS}">
<link rel="stylesheet" href="{prefix}assets/css/site.css?v={ASSET_VER}">
<script>(function(){{try{{var t=localStorage.getItem('mtg-theme');if(t==='dark')document.documentElement.setAttribute('data-theme','dark');}}catch(e){{}}}})();</script>
{schema_tag}
{extra_head}
</head>
<body>
<a class="skip-link" href="#main-content">Skip to content</a>
"""


def site_header(active: str = "", prefix: str = ""):
    def cur(name):
        return ' aria-current="page"' if active == name else ""

    return f"""<header class="topbar">
  <a class="brand" href="{prefix}index.html">
    <img src="{prefix}assets/brand-logo.png" alt="Dr Satinder Singh Malik" width="46" height="46" decoding="async">
    <span class="brand-text">
      <span class="brand-name" data-i18n="brand.name">Dr Satinder Singh Malik</span>
      <span class="brand-sub" data-i18n="brand.sub">Aviator · Author · Researcher</span>
    </span>
  </a>
  <nav class="topnav" aria-label="Primary">
    <ul class="navlinks" id="navlinks">
      <li><a href="{prefix}index.html"{cur("home")} data-i18n="nav.home">Home</a></li>
      <li><a href="{prefix}library/"{cur("library")} data-i18n="nav.library">Open Library</a></li>
      <li><a href="{prefix}science/"{cur("science")} data-i18n="nav.science">Science &amp; IME Cosmos</a></li>
      <li><a href="{prefix}philosophy/"{cur("philosophy")} data-i18n="nav.philosophy">Philosophy</a></li>
    </ul>
    <a class="icon-btn" href="{prefix}search/" aria-label="Search site" title="Search">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5" stroke-linecap="round"/></svg>
    </a>
    <button class="icon-btn lang-btn" id="lang-toggle" type="button" aria-label="हिन्दी में देखें" title="Switch English / Hindi">हिन्दी</button>
    <button class="icon-btn navtoggle" id="nav-toggle" type="button" aria-label="Menu" aria-expanded="false" aria-controls="navlinks">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16" stroke-linecap="round"/></svg>
    </button>
    <button class="icon-btn" id="theme-toggle" type="button" aria-label="Switch colour theme">
      <svg class="i-sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9 6.3 6.3M17.7 17.7l1.4 1.4M19.1 4.9 17.7 6.3M6.3 17.7 4.9 19.1" stroke-linecap="round"/></svg>
      <svg class="i-moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true" style="display:none"><path d="M21 13.5A9 9 0 1 1 10.5 3a7 7 0 0 0 10.5 10.5Z" stroke-linejoin="round"/></svg>
    </button>
  </nav>
</header>
"""


def site_footer(prefix: str = ""):
    return f"""<footer class="site-footer">
  <div class="wrap-wide">
    <div class="footer-grid">
      <div>
        <strong style="font-family:var(--display);font-size:1.08rem;color:var(--text);" data-i18n="brand.name">Dr Satinder Singh Malik</strong>
        <p style="margin:.5rem 0 0;max-width:30rem;" data-i18n="footer.tagline">Aviator, mountaineer, author, consciousness &amp; plenum physics researcher, and musician. Knowledge belongs to everyone.</p>
      </div>
      <div>
        <strong style="color:var(--text);" data-i18n="footer.explore">Explore</strong>
        <ul class="footer-links">
          <li><a href="{prefix}library/" data-i18n="nav.library">Open Library</a></li>
          <li><a href="{prefix}science/" data-i18n="nav.science">Science &amp; IME Cosmos</a></li>
          <li><a href="{prefix}philosophy/" data-i18n="nav.philosophy">Philosophy &amp; Yoga</a></li>
          <li><a href="{prefix}journey/" data-i18n="nav.my_journey">My Journey</a></li>
          <li><a href="{prefix}ventures/" data-i18n="nav.ventures">Ventures</a></li>
        </ul>
      </div>
      <div>
        <strong style="color:var(--text);" data-i18n="footer.connect">Connect</strong>
        <ul class="footer-links">
          <li><a href="{prefix}contact/" data-i18n="nav.contact">Contact</a></li>
          <li><a href="mailto:admin@adventuressmalik.com">admin@adventuressmalik.com</a></li>
          <li><a href="tel:+919373043000">+91 93730 43000</a></li>
          <li><a href="https://storklife.org" target="_blank" rel="noopener">storklife.org</a></li>
          <li><a href="{prefix}search/">Site Search</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <span>© <span id="year">2026</span> <span data-i18n="footer.rights">Dr Satinder Singh Malik. All rights reserved. Free online reading does not relinquish copyright.</span></span>
      <span>Open Digital Library &amp; Research Archive</span>
    </div>
  </div>
</footer>
<script src="{prefix}assets/js/site.js?v={ASSET_VER}"></script>
</body>
</html>
"""


def breadcrumbs(items, prefix=""):
    parts = [f'<a href="{prefix}index.html" data-i18n="nav.home">Home</a>']
    for label, href in items:
        if href:
            parts.append(f'<a href="{prefix}{href}">{html.escape(label)}</a>')
        else:
            parts.append(f'<span aria-current="page">{html.escape(label)}</span>')
    return '<nav class="breadcrumbs" aria-label="Breadcrumb">' + ' <span aria-hidden="true">/</span> '.join(parts) + "</nav>"


def venture_card_html(v, prefix=""):
    img_src = f"{prefix}{v['image']}?v={ASSET_VER}"
    return f"""<a class="venture-card" href="{html.escape(v["url"])}" target="_blank" rel="noopener">
  <div class="venture-stage">
    <div class="venture-browser">
      <div class="venture-chrome" aria-hidden="true"><i></i><i></i><i></i></div>
      <div class="venture-thumb">
        <img src="{html.escape(img_src)}" alt="{html.escape(v["name"])} website preview" width="960" height="540" loading="lazy" decoding="async">
      </div>
    </div>
  </div>
  <div class="venture-body">
    <span class="venture-cat">{html.escape(v["category"])}</span>
    <span class="venture-name">{html.escape(v["name"])}</span>
    <span class="venture-desc">{html.escape(v["description"])}</span>
    <span class="venture-visit">Visit website →</span>
  </div>
</a>"""


def render_home(books, papers, ventures):
    free_books = [b for b in books if b["rights"] == "free-read"]
    current_papers = [p for p in papers if p.get("status") != "superseded"]

    # Single-row 3D standing books (5 books)
    featured_books_html = []
    for b in books[:5]:
        if b.get("cover"):
            cover_el = f'<div class="cover3d"><img src="{b["cover"]}?v={ASSET_VER}" alt="Cover of {html.escape(b["title"])}" loading="lazy"></div>'
        else:
            cover_el = f'<div class="cover3d no-art"><span>{html.escape(b["title"])}</span></div>'
        cta = (
            f'<a class="btn btn-primary btn-sm" href="library/read/?slug={b["slug"]}">Read Free</a>'
            if b["rights"] == "free-read"
            else f'<a class="btn btn-secondary btn-sm" href="{b.get("purchase_url","#")}" target="_blank" rel="noopener">View Edition</a>'
        )
        featured_books_html.append(f"""<article class="book-card">
  <div class="book-stage">{cover_el}</div>
  <div class="book-title">{html.escape(b["title"])}</div>
  <div class="book-meta">{html.escape(b["category"])}</div>
  <div class="book-actions">{cta}</div>
</article>""")

    featured_papers_html = []
    for p in current_papers[:4]:
        featured_papers_html.append(f"""<article class="card paper-card">
  <span class="paper-orb" aria-hidden="true"></span>
  <span class="badge">{html.escape(p["category"])}</span>
  <h3><a href="science/?paper={p["slug"]}" style="text-decoration:none;color:inherit;">{html.escape(p["title"])}</a></h3>
  <p>{html.escape(p["abstract"][:170])}…</p>
  <div style="margin-top:auto;padding-top:.4rem;">
    <a class="btn btn-secondary btn-sm" href="science/?paper={p["slug"]}">Read Paper</a>
  </div>
</article>""")

    ventures_html = [venture_card_html(v, "") for v in ventures]

    schema = json.dumps({
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Person",
                "@id": "https://www.adventuressmalik.com/#person",
                "name": "Dr Satinder Singh Malik",
                "alternateName": "डॉ. सत्येंद्र सिंह मलिक",
                "url": "https://www.adventuressmalik.com/",
                "image": "https://www.adventuressmalik.com/assets/hero-malik-1240.webp",
                "description": "Former Indian Air Force Su-30 MKI fighter pilot, commercial airline captain, mountaineer, author, and consciousness & IME Cosmos plenum physics researcher.",
                "jobTitle": ["Airline Captain", "Author", "Researcher", "Philosopher"],
                "alumniOf": {"@type": "Organization", "name": "Indian Air Force"},
                "knowsAbout": ["Aviation", "Mountaineering", "Vedic Philosophy", "Purushartha", "Yoga", "IME Cosmos", "Plenum Physics"],
                "sameAs": [
                    "https://youtube.com/@ssmalik",
                    "https://scholar.google.com/scholar?q=Satinder+Singh+Malik",
                    "https://kuk.academia.edu/SatinderMalik",
                    "https://linkedin.com/in/adventuressmalik",
                    "https://open.spotify.com/artist/2gb6LIbWjl6OdGxrbIaUmn",
                    "https://elevenreader.io/authors/satinder-singh-malik-audiobooks/2wmoa1O31QBUEZqiZcEj",
                ],
            },
            {
                "@type": "WebSite",
                "@id": "https://www.adventuressmalik.com/#website",
                "url": "https://www.adventuressmalik.com/",
                "name": "Dr Satinder Singh Malik",
                "alternateName": "adventuressmalik.com",
                "description": "Official website of Dr Satinder Singh Malik — Open Digital Library, Science & IME Cosmos Research Knowledge Base, aviation, mountaineering, philosophy, and ventures.",
                "inLanguage": ["en", "hi"],
                "author": {"@id": "https://www.adventuressmalik.com/#person"},
            },
            {
                "@type": "ProfilePage",
                "@id": "https://www.adventuressmalik.com/#profilepage",
                "url": "https://www.adventuressmalik.com/",
                "name": "Dr Satinder Singh Malik — Books, Science & Aviation",
                "mainEntity": {"@id": "https://www.adventuressmalik.com/#person"},
            },
            {
                "@type": "ItemList",
                "name": "Site Navigation",
                "itemListElement": [
                    {"@type": "SiteNavigationElement", "position": 1, "name": "Open Digital Library", "url": "https://www.adventuressmalik.com/library/"},
                    {"@type": "SiteNavigationElement", "position": 2, "name": "Science & IME Cosmos", "url": "https://www.adventuressmalik.com/science/"},
                    {"@type": "SiteNavigationElement", "position": 3, "name": "Philosophy & Yoga", "url": "https://www.adventuressmalik.com/philosophy/"},
                    {"@type": "SiteNavigationElement", "position": 4, "name": "My Journey", "url": "https://www.adventuressmalik.com/journey/"},
                    {"@type": "SiteNavigationElement", "position": 5, "name": "Ventures", "url": "https://www.adventuressmalik.com/ventures/"},
                ],
            },
        ],
    }, ensure_ascii=False, indent=2)

    body = f"""{page_head("Dr Satinder Singh Malik — Books, Science & Aviation", "Official site of Dr Satinder Singh Malik — aviator, mountaineer, author & physicist. Read free English & Hindi books, explore Science & IME Cosmos papers, and ventures.", "/", "", '<link rel="stylesheet" href="assets/css/hanle.css?v=20270101b">', schema)}
{site_header("home", "")}
<main id="main-content">

<section class="hero-editorial" aria-label="Introduction">
  <div class="hero-bg-rotator hero-rotator" data-rotate-ms="4500">
    <picture class="hero-slide is-active"><source type="image/webp" srcset="assets/hero/seq1-1240.webp 1240w, assets/hero/seq1-2400.webp 2400w" sizes="100vw"><img src="assets/hero/seq1-2400.webp" alt="Dr Satinder Singh Malik" width="2400" height="1500" fetchpriority="high"></picture>
    <picture class="hero-slide"><source type="image/webp" srcset="assets/hero/seq2-1240.webp 1240w, assets/hero/seq2-2400.webp 2400w" sizes="100vw"><img src="assets/hero/seq2-2400.webp" alt="" aria-hidden="true" width="2400" height="1500" loading="lazy"></picture>
    <picture class="hero-slide"><source type="image/webp" srcset="assets/hero/seq3-1240.webp 1240w, assets/hero/seq3-2400.webp 2400w" sizes="100vw"><img src="assets/hero/seq3-2400.webp" alt="" aria-hidden="true" width="2400" height="1500" loading="lazy"></picture>
    <picture class="hero-slide"><source type="image/webp" srcset="assets/hero/seq4-1240.webp 1240w, assets/hero/seq4-2400.webp 2400w" sizes="100vw"><img src="assets/hero/seq4-2400.webp" alt="" aria-hidden="true" width="2400" height="1500" loading="lazy"></picture>
    <picture class="hero-slide"><source type="image/webp" srcset="assets/hero/seq5-1240.webp 1240w, assets/hero/seq5-2400.webp 2400w" sizes="100vw"><img src="assets/hero/seq5-2400.webp" alt="" aria-hidden="true" width="2400" height="1500" loading="lazy"></picture>
    <picture class="hero-slide"><source type="image/webp" srcset="assets/hero/seq6-1240.webp 1240w, assets/hero/seq6-2400.webp 2400w" sizes="100vw"><img src="assets/hero/seq6-2400.webp" alt="" aria-hidden="true" width="2400" height="1500" loading="lazy"></picture>
    <picture class="hero-slide"><source type="image/webp" srcset="assets/hero/seq7-1240.webp 1240w, assets/hero/seq7-2400.webp 2400w" sizes="100vw"><img src="assets/hero/seq7-2400.webp" alt="" aria-hidden="true" width="2400" height="1500" loading="lazy"></picture>
    <picture class="hero-slide"><source type="image/webp" srcset="assets/hero/seq8-1240.webp 1240w, assets/hero/seq8-2400.webp 2400w" sizes="100vw"><img src="assets/hero/seq8-2400.webp" alt="" aria-hidden="true" width="2400" height="1500" loading="lazy"></picture>
    <picture class="hero-slide"><source type="image/webp" srcset="assets/hero/seq9-1240.webp 1240w, assets/hero/seq9-2400.webp 2400w" sizes="100vw"><img src="assets/hero/seq9-2400.webp" alt="" aria-hidden="true" width="2400" height="1500" loading="lazy"></picture>
    <picture class="hero-slide"><source type="image/webp" srcset="assets/hero/seq10-1240.webp 1240w, assets/hero/seq10-2400.webp 2400w" sizes="100vw"><img src="assets/hero/seq10-2400.webp" alt="" aria-hidden="true" width="2400" height="1500" loading="lazy"></picture>
  </div>
  <div class="wrap-wide hero-foreground">
    <div class="hero-copy">
      <p class="hero-eyebrow" data-i18n="hero.eyebrow">AVIATION · SCIENCE · PHILOSOPHY · LITERATURE</p>
      <h1 data-i18n="hero.title">A Life of Exploration, Knowledge and Discovery.</h1>
      <p class="hero-author" data-i18n="hero.author">Dr Satinder Singh Malik</p>
      <p class="hero-roles" data-i18n="hero.roles">Aviator · Adventurer · Author · Researcher · Philosopher</p>
      <p class="hero-lede" data-i18n="hero.lede">From the skies to the summits, from scientific enquiry to the exploration of consciousness — a lifelong journey towards knowing.</p>
      <div class="hero-cta">
        <a class="btn btn-primary" href="library/" data-i18n="hero.cta_lib">Explore My Free Library</a>
        <a class="btn btn-secondary" href="journey/" data-i18n="hero.cta_journey">Discover My Journey</a>
      </div>
    </div>
  </div>
  <button type="button" class="hero-pause" id="hero-pause" aria-label="Pause hero gallery">Pause</button>
</section>

<div class="stats-wrap">
  <div class="wrap-wide">
    <div class="stats-strip" aria-label="Registry Highlights">
      <a class="stat-cell" href="library/"><div class="stat-num">{len(books)}</div><div class="stat-lab" data-i18n="stat.books">Books in Catalogue</div></a>
      <a class="stat-cell" href="library/"><div class="stat-num">{len(free_books)}</div><div class="stat-lab" data-i18n="stat.free_books">Free Online Books</div></a>
      <a class="stat-cell" href="science/"><div class="stat-num">{len(current_papers)}</div><div class="stat-lab" data-i18n="stat.papers">Current Science Papers</div></a>
      <a class="stat-cell" href="ventures/"><div class="stat-num">{len(ventures)}</div><div class="stat-lab" data-i18n="stat.ventures">Active Ventures</div></a>
    </div>
  </div>
</div>

<section id="hanle-film" aria-label="Featured documentary">
  <div class="wrap-wide">
<div class="hanle-feature">
  <a class="hanle-feature-media" href="films/a-night-at-hanle-the-dark-sky/" aria-label="Watch A Night at Hanle: The Dark Sky">
    <img src="assets/films/hanle-horizontal.webp" width="1600" height="900" alt="A Night at Hanle: The Dark Sky official poster" loading="lazy" decoding="async">
    <span class="hanle-play-badge" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M8 5v14l11-7z"/></svg></span>
  </a>
  <div class="hanle-copy">
    <p class="eyebrow">New documentary · BlueMax Studios · Episode 1</p>
    <h2>A Night at Hanle: The Dark Sky</h2>
    <p>From a fighter pilot’s question to a campfire beneath the stars of Ladakh. Explore established physics, philosophy and the director’s unconfirmed IME Cosmos proposal — with Hindi edition and Episodes 2 &amp; 3 coming soon.</p>
    <div class="hanle-actions">
      <a class="btn btn-primary" href="films/a-night-at-hanle-the-dark-sky/">Watch free →</a>
      <a class="btn btn-secondary" href="https://www.youtube.com/playlist?list=PLeJ6N_BtsdPo" target="_blank" rel="noopener">YouTube Playlist</a>
      <a class="btn btn-secondary" href="articles/why-i-made-a-night-at-hanle/">Director’s story →</a>
    </div>
  </div>
</div>
  </div>
</section>

<section id="library-preview">
  <div class="wrap-wide">
    <div class="sec-head">
      <div>
        <p class="eyebrow" data-i18n="lib.eyebrow">Open Digital Library</p>
        <h2 class="sec-title" data-i18n="lib.title">Knowledge Belongs to Everyone</h2>
        <p class="sec-lede" data-i18n="lib.lede">Read approved books in English and Hindi online without registration — with chapter navigation, native voice narration, bookmarks, and PDF editions.</p>
      </div>
      <a class="btn btn-secondary" href="library/" data-i18n="lib.browse_all">Browse All {len(books)} Books →</a>
    </div>
    <div class="books-row-5">{''.join(featured_books_html)}</div>
  </div>
</section>

<section class="sec-alt" id="intro">
  <div class="wrap-wide grid-2" style="align-items:center;">
    <div>
      <p class="eyebrow" data-i18n="intro.eyebrow">About the Author</p>
      <h2 class="sec-title" data-i18n="intro.title">Military Precision &amp; Spiritual Depth</h2>
      <p style="color:var(--text-muted);margin:.8rem 0;" data-i18n="intro.bio">Commissioned into the Indian Air Force in 1997, Dr Satinder Singh Malik flew the Su-30 MKI fighter before becoming a commercial airline captain. He has summited Mt Kilimanjaro, Mt Elbrus, and Stok Kangri, served as Director of the Indian Mountaineering Foundation and Air Force Directorate of Adventure, and teaches the Purushartha framework without dogma.</p>
      <div class="cred-badges" aria-label="Highlights">
        <span>IAF 1997</span><span>Su-30 MKI</span><span>Airline Captain</span><span>Kilimanjaro</span><span>Elbrus</span><span>Antarctica</span>
      </div>
      <a class="btn btn-secondary btn-sm" href="journey/" data-i18n="intro.cta">Read Full Biography →</a>
    </div>
    <blockquote class="quote-band" style="margin:0;">
      <p data-i18n="intro.quote">“True fulfilment is found at the intersection of Dharma, Artha, and Kama, which together lead to Moksha — knowing rather than blind belief.”</p>
    </blockquote>
  </div>
</section>

<section id="science-preview">
  <div class="wrap-wide">
    <div class="sec-head">
      <div>
        <p class="eyebrow" data-i18n="sci.eyebrow">Science &amp; IME Cosmos</p>
        <h2 class="sec-title" data-i18n="sci.title">IME Cosmos &amp; Plenum Physics</h2>
        <p class="sec-lede" data-i18n="sci.lede">Read-only access to {len(papers)} scientific papers, the Edition 3.1 illustrated monograph, 26 video lectures, and an integrated Q&amp;A assistant.</p>
      </div>
      <div style="display:flex;gap:.65rem;flex-wrap:wrap;">
        <a class="btn btn-primary" href="science/" data-i18n="sci.cta">Open Science &amp; IME Cosmos →</a>
        <a class="btn btn-secondary" href="ime-cosmos/">26 Lectures &amp; Portal</a>
      </div>
    </div>
    <div class="grid-2">{''.join(featured_papers_html)}</div>
  </div>
</section>

<section class="sec-alt">
  <div class="wrap-wide grid-3">
    <article class="card feature-tile">
      <div class="tile-icon ico-saffron" aria-hidden="true">ॐ</div>
      <span class="badge" data-i18n="card.philo_badge">Philosophy &amp; Yoga</span>
      <h3 data-i18n="card.philo_title">Purushartha Framework</h3>
      <p data-i18n="card.philo_desc">Fulfilment at the intersection of Dharma, Artha, Kama, and Moksha — taught without blind faith.</p>
      <a class="btn btn-secondary btn-sm" href="philosophy/" style="margin-top:auto;width:fit-content;" data-i18n="card.philo_cta">Explore Philosophy</a>
    </article>
    <article class="card feature-tile">
      <div class="tile-icon ico-royal" aria-hidden="true">✈</div>
      <span class="badge" data-i18n="card.av_badge">Aviation &amp; Expeditions</span>
      <h3 data-i18n="card.av_title">Skies &amp; Summits</h3>
      <p data-i18n="card.av_desc">Two decades from Su-30 MKI cockpits to airline command, Kilimanjaro, Elbrus, Stok Kangri, and Antarctica.</p>
      <div style="display:flex;gap:.5rem;margin-top:auto;flex-wrap:wrap;">
        <a class="btn btn-secondary btn-sm" href="aviation/" data-i18n="nav.aviation">Aviation</a>
        <a class="btn btn-secondary btn-sm" href="adventures/" data-i18n="nav.adventures">Adventures</a>
      </div>
    </article>
    <article class="card feature-tile">
      <div class="tile-icon ico-crimson" aria-hidden="true">♫</div>
      <span class="badge" data-i18n="card.lec_badge">Lectures &amp; Music</span>
      <h3 data-i18n="card.lec_title">Audio, Video &amp; Song</h3>
      <p data-i18n="card.lec_desc">Original songs on Spotify and Apple Music, plus spiritual lectures and ElevenReader audiobooks.</p>
      <div style="display:flex;gap:.5rem;margin-top:auto;flex-wrap:wrap;">
        <a class="btn btn-secondary btn-sm" href="lectures/" data-i18n="nav.lectures">Lectures</a>
        <a class="btn btn-secondary btn-sm" href="music/" data-i18n="nav.music">Music</a>
      </div>
    </article>
  </div>
</section>

<section id="ventures">
  <div class="wrap-wide">
    <div class="sec-head">
      <div>
        <p class="eyebrow" data-i18n="ven.eyebrow">Ventures &amp; Initiatives</p>
        <h2 class="sec-title" data-i18n="ven.title">Ventures Founded by Dr Satinder Singh Malik</h2>
      </div>
      <a class="btn btn-secondary btn-sm" href="ventures/" data-i18n="ven.all">All Ventures →</a>
    </div>
    <div class="ventures-grid">{''.join(ventures_html)}</div>
  </div>
</section>

</main>
{site_footer("")}"""
    (APEX_DIR / "index.html").write_text(body, encoding="utf-8")
    print("Rendered index.html")


if __name__ == "__main__":
    catalog = json.loads((APEX_DIR / "content/books/catalog.json").read_text(encoding="utf-8"))
    papers = json.loads((APEX_DIR / "public/science/papers-index.json").read_text(encoding="utf-8"))
    ventures = json.loads((APEX_DIR / "content/ventures/ventures.json").read_text(encoding="utf-8"))
    render_home(catalog, papers, ventures)

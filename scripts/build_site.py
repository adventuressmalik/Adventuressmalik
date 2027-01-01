#!/usr/bin/env python3
"""
Static site builder for adventuressmalik.com (D:\Trading\apex).
- Ingests approved EPUBs, PDFs, Hindi DOCX, and covers into public/books/ and public/chapters/
- Exports E:\Knowledge Base\kb_data\extracted_data.json into public/science/ for read-only viewing + static Q&A
- Builds content/books/catalog.json, content/ventures/ventures.json, public/search-index.json
- Generates sitemap.xml, robots.txt, and static book landing pages
"""
import html
import json
import os
import re
import shutil
import zipfile
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path
from PIL import Image

APEX_DIR = Path(__file__).resolve().parent.parent
BOOK_SRC_DIR = Path(r"H:\Book Improvement")
RESEARCH_SRC_DIR = Path(r"H:\Documents\Research")
KB_JSON_PATH = Path(r"E:\Knowledge Base\kb_data\extracted_data.json")
KB_VERSIONS_PATH = Path(r"E:\Knowledge Base\kb_versions.json")

PUBLIC_BOOKS_DIR = APEX_DIR / "public" / "books"
PUBLIC_CHAPTERS_DIR = APEX_DIR / "public" / "chapters"
PUBLIC_SCIENCE_DIR = APEX_DIR / "public" / "science"
PUBLIC_SCIENCE_PAPERS_DIR = PUBLIC_SCIENCE_DIR / "papers"
ASSETS_BOOKS_DIR = APEX_DIR / "assets" / "books"
CONTENT_BOOKS_DIR = APEX_DIR / "content" / "books"
CONTENT_VENTURES_DIR = APEX_DIR / "content" / "ventures"

for d in [
    PUBLIC_BOOKS_DIR,
    PUBLIC_CHAPTERS_DIR,
    PUBLIC_SCIENCE_DIR,
    PUBLIC_SCIENCE_PAPERS_DIR,
    ASSETS_BOOKS_DIR,
    CONTENT_BOOKS_DIR,
    CONTENT_VENTURES_DIR,
]:
    d.mkdir(parents=True, exist_ok=True)


def slugify(text: str) -> str:
    s = re.sub(r"[^\w\s-]", "", text.lower(), flags=re.UNICODE)
    s = re.sub(r"[-\s]+", "-", s).strip("-")
    return s or "item"


def convert_image_to_webp(src: Path, dst: Path, max_w: int = 720):
    if not src.exists():
        return False
    img = Image.open(src).convert("RGB")
    if img.width > max_w:
        ratio = max_w / img.width
        img = img.resize((max_w, int(img.height * ratio)), Image.Resampling.LANCZOS)
    img.save(dst, "WEBP", quality=85)
    return True


def extract_epub_cover(epub_path: Path, dst_webp: Path, max_w: int = 720) -> bool:
    """Extract cover image from an EPUB archive and save as WebP."""
    try:
        with zipfile.ZipFile(epub_path, "r") as zf:
            names = set(zf.namelist())
            opf_path = None
            if "META-INF/container.xml" in names:
                c_xml = ET.fromstring(zf.read("META-INF/container.xml"))
                rf = c_xml.find(".//{*}rootfile")
                if rf is not None:
                    opf_path = rf.attrib.get("full-path")
            if not opf_path:
                opf_candidates = [n for n in names if n.endswith(".opf")]
                opf_path = opf_candidates[0] if opf_candidates else None
            if not opf_path or opf_path not in names:
                return False

            opf_dir = str(Path(opf_path).parent).replace("\\", "/")
            if opf_dir == ".":
                opf_dir = ""
            opf_xml = ET.fromstring(zf.read(opf_path))

            cover_id = None
            for meta in opf_xml.findall(".//{*}metadata/{*}meta"):
                if meta.attrib.get("name") == "cover":
                    cover_id = meta.attrib.get("content")
                    break

            candidates = []
            for item in opf_xml.findall(".//{*}manifest/{*}item"):
                iid = item.attrib.get("id", "")
                href = item.attrib.get("href", "")
                props = item.attrib.get("properties", "")
                media = item.attrib.get("media-type", "")
                if not media.startswith("image/"):
                    continue
                full = f"{opf_dir}/{href}".lstrip("/") if opf_dir else href
                if "cover-image" in props or (cover_id and iid == cover_id):
                    candidates.insert(0, full)
                elif "cover" in iid.lower() or "cover" in href.lower():
                    candidates.append(full)

            # Fallback: largest image in archive if no explicit cover tag
            if not candidates:
                imgs = [n for n in names if n.lower().endswith((".jpg", ".jpeg", ".png", ".webp"))]
                imgs.sort(key=lambda n: zf.getinfo(n).file_size, reverse=True)
                candidates.extend(imgs[:1])

            for cpath in candidates:
                if cpath in names:
                    import io
                    img = Image.open(io.BytesIO(zf.read(cpath))).convert("RGB")
                    if img.width > max_w:
                        ratio = max_w / img.width
                        img = img.resize((max_w, int(img.height * ratio)), Image.Resampling.LANCZOS)
                    img.save(dst_webp, "WEBP", quality=85)
                    return True
    except Exception as exc:
        print(f"Warning: cover extraction failed for {epub_path.name}: {exc}")
    return False


def extract_epub_chapters(epub_path: Path, out_dir: Path, is_poetry: bool = False):
    """Extract spine XHTML/HTML chapters from an EPUB into clean HTML fragments."""
    out_dir.mkdir(parents=True, exist_ok=True)
    chapters = []
    try:
        with zipfile.ZipFile(epub_path, "r") as zf:
            names = set(zf.namelist())
            # Find OPF path
            opf_path = None
            if "META-INF/container.xml" in names:
                c_xml = ET.fromstring(zf.read("META-INF/container.xml"))
                rf = c_xml.find(".//{*}rootfile")
                if rf is not None:
                    opf_path = rf.attrib.get("full-path")
            if not opf_path:
                opf_candidates = [n for n in names if n.endswith(".opf")]
                opf_path = opf_candidates[0] if opf_candidates else None
            if not opf_path or opf_path not in names:
                return chapters

            opf_dir = str(Path(opf_path).parent).replace("\\", "/")
            if opf_dir == ".":
                opf_dir = ""

            opf_xml = ET.fromstring(zf.read(opf_path))
            manifest = {}
            for item in opf_xml.findall(".//{*}manifest/{*}item"):
                iid = item.attrib.get("id")
                href = item.attrib.get("href", "")
                media = item.attrib.get("media-type", "")
                if iid:
                    full = f"{opf_dir}/{href}".lstrip("/") if opf_dir else href
                    manifest[iid] = (full, media)

            spine_ids = [
                ir.attrib.get("idref")
                for ir in opf_xml.findall(".//{*}spine/{*}itemref")
                if ir.attrib.get("idref")
            ]

            ch_idx = 0
            for sid in spine_ids:
                if sid not in manifest:
                    continue
                fpath, media = manifest[sid]
                if "html" not in media and not fpath.lower().endswith((".html", ".xhtml", ".htm")):
                    continue
                if fpath not in names:
                    continue
                raw = zf.read(fpath).decode("utf-8", errors="replace")
                # Extract body content
                m_body = re.search(r"<body[^>]*>(.*?)</body>", raw, flags=re.IGNORECASE | re.DOTALL)
                body_html = m_body.group(1) if m_body else raw
                # Strip scripts/styles for safety
                body_html = re.sub(r"<script[^>]*>.*?</script>", "", body_html, flags=re.IGNORECASE | re.DOTALL)
                body_html = re.sub(r"<style[^>]*>.*?</style>", "", body_html, flags=re.IGNORECASE | re.DOTALL)
                # Extract heading for chapter title
                m_h = re.search(r"<h[1-3][^>]*>(.*?)</h[1-3]>", body_html, flags=re.IGNORECASE | re.DOTALL)
                title = re.sub(r"<[^>]+>", "", m_h.group(1)).strip() if m_h else ""
                plain = re.sub(r"<[^>]+>", " ", body_html)
                plain = re.sub(r"\s+", " ", plain).strip()
                if len(plain) < 15 and not title:
                    continue
                ch_idx += 1
                if not title:
                    title = f"Section {ch_idx}"
                fname = f"ch-{ch_idx:03d}.html"
                if is_poetry:
                    body_html = f'<div class="verse-book">{body_html}</div>'
                (out_dir / fname).write_text(body_html, encoding="utf-8")
                chapters.append({
                    "index": ch_idx,
                    "title": html.unescape(title)[:140],
                    "file": fname,
                    "word_count": len(plain.split()),
                    "preview": html.unescape(plain[:260]),
                })
    except Exception as exc:
        print(f"Warning: EPUB extraction failed for {epub_path.name}: {exc}")
    (out_dir / "index.json").write_text(json.dumps(chapters, ensure_ascii=False, indent=2), encoding="utf-8")
    return chapters


def extract_hindi_docx_chapters(docx_path: Path, out_dir: Path):
    """Extract paragraphs & verse stanzas from a Hindi DOCX preserving Devanagari & line breaks."""
    out_dir.mkdir(parents=True, exist_ok=True)
    chapters = []
    try:
        with zipfile.ZipFile(docx_path, "r") as zf:
            xml_bytes = zf.read("word/document.xml")
        root = ET.fromstring(xml_bytes)
        ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
        current_title = "प्रारंभ"
        current_blocks = []
        ch_idx = 0

        def flush_chapter():
            nonlocal ch_idx, current_blocks, current_title
            if not current_blocks:
                return
            ch_idx += 1
            fname = f"ch-{ch_idx:03d}.html"
            html_content = f'<div class="verse-book" lang="hi"><h2>{html.escape(current_title)}</h2>' + "\n".join(current_blocks) + "</div>"
            (out_dir / fname).write_text(html_content, encoding="utf-8")
            plain = re.sub(r"<[^>]+>", " ", html_content)
            plain = re.sub(r"\s+", " ", plain).strip()
            chapters.append({
                "index": ch_idx,
                "title": current_title[:140],
                "file": fname,
                "word_count": len(plain.split()),
                "preview": plain[:260],
            })
            current_blocks = []

        for p in root.findall(".//w:body/w:p", ns):
            pstyle = p.find("./w:pPr/w:pStyle", ns)
            style_val = pstyle.attrib.get(f"{{{ns['w']}}}val", "") if pstyle is not None else ""
            # Collect runs including line breaks (<w:br/>)
            parts = []
            for elem in p.iter():
                tag = elem.tag.split("}")[-1]
                if tag == "t" and elem.text:
                    parts.append(elem.text)
                elif tag == "br":
                    parts.append("\n")
            text = "".join(parts).strip()
            if not text:
                continue
            if "Heading1" in style_val or "Title" in style_val or (len(current_blocks) > 45 and len(text) < 60):
                flush_chapter()
                current_title = text
            elif "\n" in text:
                current_blocks.append(f'<p class="verse-stanza">{html.escape(text)}</p>')
            else:
                current_blocks.append(f"<p>{html.escape(text)}</p>")
        flush_chapter()
    except Exception as exc:
        print(f"Warning: DOCX extraction failed for {docx_path.name}: {exc}")
    (out_dir / "index.json").write_text(json.dumps(chapters, ensure_ascii=False, indent=2), encoding="utf-8")
    return chapters


AUDIOBOOK_LINKS = {
    "line-of-sight": ("https://elevenreader.io/audiobooks/line-of-sight-audiobook/r0O7QjCBSgz8YEmXjY9p", "7h 26m"),
    "thank-you-for-existing": ("https://elevenreader.io/audiobooks/thank-you-for-existing-audiobook/OOchY2Mu3lUVMNOWbO9Z", "1h 38m"),
    "a-skyful-of-love": ("https://elevenreader.io/audiobooks/a-skyful-of-love-audiobook/wOJMT0kapCxOk8B9zguY", "1h 45m"),
    "rediscovering-kosmos": ("https://elevenreader.io/audiobooks/rediscovering-kosmos-and-the-laws-of-physics-audiobook/5YZczeRE2Kxo6FJD6dtl", "6h 15m"),
    "science-of-yoga": ("https://elevenreader.io/audiobooks/science-of-yoga-audiobook/DSEDNpOp4xh3NSW65Mwa", "3h 30m"),
    "a-logic-of-every-being": ("https://elevenreader.io/audiobooks/a-logic-of-every-being-audiobook/HekSiI0gpNHCwPl5Bl8e", "6h 7m"),
    "knowing": ("https://elevenreader.io/audiobooks/knowing-through-religion-and-philosophy-audiobook/Pxx3xkkFHB7ffvwxP2ZE", "6h 56m"),
    "ideal-constitution-of-a-just-state": ("https://elevenreader.io/audiobooks/ideal-constitution-of-a-just-state-audiobook/uQmrhnCJnVyN1fByQ5vs", "4h 55m · Free"),
    "the-real-constitution-of-bharat": ("https://elevenreader.io/audiobooks/the-real-constitution-of-bharat-audiobook/Goq8P3Q0i02ByaZSwUrM", "9h 35m"),
    "colours-of-love-in-the-sky": ("https://elevenreader.io/audiobooks/colours-of-love-in-the-sky-audiobook/ej9v0EWioheVeO248JWO", "16h 22m"),
    "preparing-for-the-ssb-interview": ("https://elevenreader.io/audiobooks/preparing-for-the-ssb-interview-audiobook/54iCV1z0tQfLXbMTPO4o", "7h 5m"),
    "a-life-of-fulfilment": ("https://elevenreader.io/audiobooks/a-life-of-fulfilment-audiobook/DAk0ZeSlBh6bR70CDmkm", "6h 58m"),
    "adventure-tourism-in-india": ("https://elevenreader.io/audiobooks/adventure-tourism-in-india-audiobook/dei0ZfMmFRk4GnAaxI3c", "5h 49m"),
    "beyond-common-sense": ("https://elevenreader.io/audiobooks/beyond-common-sense-audiobook/8Zgz05u5cUAUTMx7nLj8", "5h 53m"),
    "the-unbreakable-fitness": ("https://elevenreader.io/audiobooks/the-unbreakable-fitness-audiobook/eE4C8euU0kPilgeEKjba", "4h 13m"),
}


def build_books():
    books_spec = [
        {
            "id": "beyond-common-sense",
            "slug": "beyond-common-sense",
            "title": "Beyond Common Sense",
            "subtitle": "Intuition (Pragyan) and Its Link to Consciousness & Natural Law",
            "language": "en",
            "category": "Philosophy & Consciousness",
            "cover": "assets/books/book-beyond.webp",
            "epub_src": BOOK_SRC_DIR / "Beyond_Common_Sense_Audiobook.epub",
            "rights": "free-read",
            "edition": "Digital Open Edition",
            "year": "2024",
            "purchase_url": "https://garudalife.in/beyond-common-sense",
            "description": "An exploration of intuition (Pragyan), consciousness, and how direct knowing transcends ordinary sensory reasoning.",
        },
        {
            "id": "pragyan-brahma",
            "slug": "pragyan-brahma",
            "title": "Pragyan Brahma · प्रज्ञानं ब्रह्म",
            "subtitle": "Abstract Intelligence, Faith & Dharma through Sanskrit Philosophy",
            "language": "en",
            "category": "Philosophy & Consciousness",
            "cover": "assets/books/book-pragyan.webp",
            "rights": "purchase-only",
            "edition": "Published Edition",
            "year": "2024",
            "purchase_url": "https://garudalife.in/pragyan-brahma",
            "description": "Examines abstract intelligence, faith, and dharma through classical Sanskrit philosophical frameworks.",
        },
        {
            "id": "knowing",
            "slug": "knowing",
            "title": "Knowing",
            "subtitle": "World Religions & Philosophies, and Their Paths to Ultimate Reality",
            "language": "en",
            "category": "Philosophy & Consciousness",
            "cover": "assets/books/book-knowing.webp",
            "epub_src": BOOK_SRC_DIR / "Knowing_through_Religion_and_Philosophy_Audiobook.epub",
            "rights": "free-read",
            "edition": "Digital Open Edition",
            "year": "2024",
            "purchase_url": "https://amzn.in/d/95MHp7t",
            "description": "A comparative inquiry into world religions and philosophies, tracing their shared quest for direct knowing.",
        },
        {
            "id": "a-logic-of-every-being",
            "slug": "a-logic-of-every-being",
            "title": "A Logic of Every Being",
            "subtitle": "A Unifying Logic Across Religion, Philosophy, Science & Spirituality",
            "language": "en",
            "category": "Philosophy & Consciousness",
            "epub_src": BOOK_SRC_DIR / "A_Logic_of_Every_Being_Audiobook.epub",
            "rights": "free-read",
            "edition": "Digital Open Edition",
            "year": "2024",
            "purchase_url": "https://amzn.in/d/j7mLyXr",
            "description": "Develops a unifying logical framework bridging religion, philosophy, empirical science, and spiritual inquiry.",
        },
        {
            "id": "science-of-yoga",
            "slug": "science-of-yoga",
            "title": "Science of Yoga",
            "subtitle": "The Scientific Foundations of Yogic Practice",
            "language": "en",
            "category": "Yoga & Wellness",
            "cover": "assets/books/book-science-of-yoga.webp",
            "epub_src": BOOK_SRC_DIR / "Science_of_Yoga_Audiobook.epub",
            "rights": "free-read",
            "edition": "Digital Open Edition",
            "year": "2024",
            "purchase_url": "https://amzn.in/d/0IXDBkZ",
            "description": "Investigates the physiological, cognitive, and philosophical foundations of yoga as an experiential science.",
        },
        {
            "id": "yog-vigyan",
            "slug": "yog-vigyan",
            "title": "योग विज्ञान (Yog Vigyan)",
            "subtitle": "Science of Yoga — Hindi Edition",
            "language": "hi",
            "category": "Yoga & Wellness",
            "cover": "assets/books/book-yog-vigyan.webp",
            "rights": "purchase-only",
            "edition": "Hindi Published Edition",
            "year": "2024",
            "purchase_url": "https://amzn.in/d/9XuWoz4",
            "description": "योग विज्ञान का हिंदी संस्करण — योग की वैज्ञानिक और दार्शनिक आधारशिला।",
        },
        {
            "id": "a-skyful-of-love",
            "slug": "a-skyful-of-love",
            "title": "A Skyful of Love",
            "subtitle": "A Poet-Pilot's View from the Cockpit — Love, Sky and the Infinite",
            "language": "en",
            "category": "Poetry & Literature",
            "cover": "assets/books/book-skyful.webp",
            "rights": "purchase-only",
            "edition": "Published Edition",
            "year": "2023",
            "isbn": "978-9392014048",
            "purchase_url": "https://www.amazon.in/full-love-Dr-Satinder-Singh-Malik/dp/939201404X",
            "description": "Verse written between flights and mountain trails — reflections on love, the sky, and the infinite.",
        },
        {
            "id": "thank-you-for-existing",
            "slug": "thank-you-for-existing",
            "title": "Thank You for Existing",
            "subtitle": "Poetry on the Beauty of Creation, the Soul, and the Nature of Love",
            "language": "en",
            "category": "Poetry & Literature",
            "cover": "assets/books/book-thankyou.webp",
            "rights": "purchase-only",
            "edition": "Published Edition",
            "year": "2024",
            "purchase_url": "https://amzn.in/d/dnOnUgD",
            "description": "A poetry collection celebrating creation, gratitude, the soul, and the quiet depth of love.",
        },
        {
            "id": "colours-of-love-in-the-sky",
            "slug": "colours-of-love-in-the-sky",
            "title": "Colours of Love in the Sky",
            "subtitle": "Poems of Flight, Longing & Consciousness",
            "language": "en",
            "category": "Poetry & Literature",
            "cover": "assets/books/book-colours-of-love.webp",
            "rights": "purchase-only",
            "edition": "Published Edition",
            "year": "2026",
            "description": "Poetic reflections on aviation, human connection, and inner stillness.",
        },
        {
            "id": "aakash-mein-prem-ke-rang",
            "slug": "aakash-mein-prem-ke-rang",
            "title": "आकाश में प्रेम के रंग",
            "subtitle": "Colours of Love in the Sky — Hindi Edition",
            "language": "hi",
            "category": "Poetry & Literature",
            "cover": "assets/books/book-aakash-hindi.webp",
            "rights": "purchase-only",
            "edition": "Hindi Published Edition",
            "year": "2026",
            "description": "आकाश, प्रेम और चेतना की अनुभूतियों को संजोए हुए हिंदी काव्य संग्रह।",
        },
        {
            "id": "air-regulations-in-india",
            "slug": "air-regulations-in-india",
            "title": "Air Regulations in India",
            "subtitle": "DGCA ATPL Exam Series",
            "language": "en",
            "category": "Aviation & Adventure",
            "cover": "assets/books/book-air-regulations.webp",
            "rights": "purchase-only",
            "edition": "DGCA ATPL Exam Series",
            "year": "2026",
            "description": "Comprehensive preparation guide on Indian Air Regulations for commercial and airline transport pilot examinations.",
        },
        {
            "id": "the-real-constitution-of-bharat",
            "slug": "the-real-constitution-of-bharat",
            "title": "The Real Constitution of Bharat",
            "subtitle": "Indigenous Indian Philosophy Integrated with Modern Governance",
            "language": "en",
            "category": "Governance & Society",
            "cover": "assets/books/book-realconst.webp",
            "epub_src": BOOK_SRC_DIR / "The_Real_Constitution_of_Bharat_Audiobook.epub",
            "rights": "free-read",
            "edition": "Digital Open Edition",
            "year": "2024",
            "description": "Integrates indigenous Indian philosophical principles with modern constitutional governance.",
        },
        {
            "id": "ideal-constitution-of-a-just-state",
            "slug": "ideal-constitution-of-a-just-state",
            "title": "Ideal Constitution of a Just State",
            "subtitle": "Governance Reform Through Reformative Justice & Sovereignty",
            "language": "en",
            "category": "Governance & Society",
            "cover": "assets/books/book-idealconst.webp",
            "epub_src": BOOK_SRC_DIR / "Ideal_Constitution_of_a_Just_State_Audiobook.epub",
            "rights": "free-read",
            "edition": "Digital Open Edition",
            "year": "2024",
            "description": "A blueprint for governance reform grounded in reformative justice, civic accountability, and sovereignty.",
        },
        {
            "id": "line-of-sight",
            "slug": "line-of-sight",
            "title": "Line of Sight",
            "subtitle": "Illustrated Aviation & Expedition Memoir",
            "language": "en",
            "category": "Aviation & Adventure",
            "cover": "assets/books/book-line-of-sight.webp",
            "epub_src": BOOK_SRC_DIR / "Line_of_Sight_Audiobook.epub",
            "pdf_src": BOOK_SRC_DIR / "Line of Sight (Digital Edition).pdf",
            "rights": "free-read",
            "edition": "Digital Illustrated Edition",
            "year": "2026",
            "description": "From Su-30 MKI fighter cockpits to Himalayan ridges — an illustrated chronicle of flight and adventure.",
        },
        {
            "id": "adventure-tourism-in-india",
            "slug": "adventure-tourism-in-india",
            "title": "Adventure Tourism in India",
            "subtitle": "Expeditions, Safety & Horizons Across the Subcontinent",
            "language": "en",
            "category": "Aviation & Adventure",
            "cover": "assets/books/book-adventure-tourism-in-india.webp",
            "epub_src": BOOK_SRC_DIR / "Adventure_Tourism_in_India_Audiobook.epub",
            "pdf_src": BOOK_SRC_DIR / "Adventure Tourism in India (05 Sep) - Copy-Edited.pdf",
            "rights": "free-read",
            "edition": "Copy-Edited Digital Edition",
            "year": "2026",
            "description": "A comprehensive guide to mountaineering, trekking, aero-sports, and adventure tourism across India.",
        },
        {
            "id": "the-unbreakable-fitness",
            "slug": "the-unbreakable-fitness",
            "title": "The Unbreakable Fitness",
            "subtitle": "Strength, Conditioning and Sustainable Longevity",
            "language": "en",
            "category": "Yoga & Wellness",
            "cover_src": BOOK_SRC_DIR / "The Unbreakable Fitness.png",
            "cover": "assets/books/book-unbreakable.webp",
            "epub_src": BOOK_SRC_DIR / "The_Unbreakable_Fitness_Audiobook.epub",
            "pdf_src": BOOK_SRC_DIR / "The Unbreakable Fitness.pdf",
            "rights": "free-read",
            "edition": "Digital Open Edition",
            "year": "2026",
            "description": "Practical strength, endurance, and mental resilience forged through military aviation and mountaineering.",
        },
        {
            "id": "preparing-for-the-ssb-interview",
            "slug": "preparing-for-the-ssb-interview",
            "title": "Preparing for the SSB Interview",
            "subtitle": "Character, Officer-Like Qualities & Clarity of Thought",
            "language": "en",
            "category": "Aviation & Adventure",
            "cover": "assets/books/book-preparing-for-the-ssb-interview.webp",
            "epub_src": BOOK_SRC_DIR / "Preparing_for_the_SSB_Interview_Audiobook.epub",
            "rights": "free-read",
            "edition": "Digital Open Edition",
            "year": "2026",
            "description": "Guidance for defence aspirants on leadership, psychological clarity, and authentic self-presentation.",
        },
        {
            "id": "a-life-of-fulfilment",
            "slug": "a-life-of-fulfilment",
            "title": "A Life of Fulfilment",
            "subtitle": "Living the Purushartha Framework Without Dogma",
            "language": "en",
            "category": "Philosophy & Consciousness",
            "epub_src": BOOK_SRC_DIR / "A_Life_of_Fulfilment_Audiobook.epub",
            "rights": "free-read",
            "edition": "Digital Open Edition",
            "year": "2026",
            "description": "A practical manual on balancing Dharma, Artha, Kama, and Moksha in modern life.",
        },
        {
            "id": "rediscovering-kosmos",
            "slug": "rediscovering-kosmos",
            "title": "Rediscovering Kosmos",
            "subtitle": "The Plenum, Scale & Architecture of the Universe",
            "language": "en",
            "category": "Science & Cosmology",
            "epub_src": BOOK_SRC_DIR / "Rediscovering_Kosmos_Audiobook.epub",
            "pdf_src": Path(r"E:\Knowledge Base\REDISCOVERING KOSMOS A5.pdf"),
            "rights": "free-read",
            "edition": "Digital Open Edition",
            "year": "2026",
            "description": "Bridges ancient cosmological insight with modern plenum physics and observational astronomy.",
        },
        {
            "id": "ime-cosmos-edition-3",
            "slug": "ime-cosmos-edition-3",
            "title": "IME Cosmos: Edition 3.1 (Illustrated)",
            "subtitle": "One Medium, Three Levels, and the Physics of the Plenum",
            "language": "en",
            "category": "Science & Cosmology",
            "cover_src": APEX_DIR / "ime-cosmos/assets/cover.webp",
            "cover": "assets/books/book-ime-cosmos-3.webp",
            "pdf_src": APEX_DIR / "ime-cosmos/files/ime-cosmos-edition3.pdf",
            "rights": "free-read",
            "edition": "Edition 3.1 Illustrated Monograph",
            "year": "2026",
            "description": "Dr Satinder Singh Malik develops his proposed Info-Magneto-Electrostatic framework across 23 chapters and 36 postulates.",
        },
        {
            "id": "drishtikon-hindi",
            "slug": "drishtikon-hindi",
            "title": "दृष्टिकोण (Drishtikon)",
            "subtitle": "Line of Sight — Hindi Illustrated Edition",
            "language": "hi",
            "category": "Aviation & Adventure",
            "epub_src": BOOK_SRC_DIR / "Drishtikon_Hindi_Illustrated_Final.epub",
            "rights": "free-read",
            "edition": "Hindi Illustrated Open Edition",
            "year": "2026",
            "description": "दृष्टिकोण — एक फाइटर पायलट के जीवन, साहस और आकाश के अनुभवों का सचित्र हिंदी संस्करण।",
        },
        {
            "id": "ssb-interview-hindi",
            "slug": "ssb-interview-hindi",
            "title": "एस एस बी (SSB) इंटरव्यू की तैयारी",
            "subtitle": "Preparing for the SSB Interview — Hindi Edition",
            "language": "hi",
            "category": "Aviation & Adventure",
            "epub_src": Path(r"C:\Users\adven\.gemini\antigravity\brain\f29d5831-aa2a-42aa-aebf-cdaf268db8e1\.user_uploaded\media_1796545404178_21010d9b.epub"),
            "rights": "free-read",
            "edition": "Hindi Updated Open Edition",
            "year": "2026",
            "description": "रक्षा सेवाओं के अभ्यर्थियों के लिए एस एस बी (SSB) इंटरव्यू, नेतृत्व और मानसिक स्पष्टता की संपूर्ण हिंदी मार्गदर्शिका।",
        },
        {
            "id": "embraer-175-simulator-check",
            "slug": "embraer-175-simulator-check",
            "title": "Embraer 175 Simulator Check Preparation Book",
            "subtitle": "Type Rating & Simulator Check Guide for Commercial Pilots",
            "language": "en",
            "category": "Aviation & Adventure",
            "epub_src": Path(r"C:\Users\adven\.gemini\antigravity\brain\f29d5831-aa2a-42aa-aebf-cdaf268db8e1\.user_uploaded\media_1796545404339_b651acf2.epub"),
            "rights": "free-read",
            "edition": "Digital Open Edition",
            "year": "2026",
            "description": "Practical, operational preparation manual for Embraer 175 simulator assessments, normal and abnormal procedures, and crew coordination.",
        },
        {
            "id": "sat-rajas-tamas-ka-brahmand",
            "slug": "sat-rajas-tamas-ka-brahmand",
            "title": "सत, रजस और तमस का ब्रह्माण्ड",
            "subtitle": "Cosmology & the Three Gunas — Hindi Edition",
            "language": "hi",
            "category": "Science & Cosmology",
            "epub_src": Path(r"C:\Users\adven\.gemini\antigravity\brain\f29d5831-aa2a-42aa-aebf-cdaf268db8e1\.user_uploaded\media_1796545404534_d7233906.epub"),
            "rights": "free-read",
            "edition": "Hindi Open Edition",
            "year": "2026",
            "description": "सत, रजस और तमस के त्रिगुणात्मक सिद्धांत के माध्यम से ब्रह्माण्ड, प्रकृति और चेतना की व्याख्या।",
        },
        {
            "id": "air-regulations-in-india-hindi",
            "slug": "air-regulations-in-india-hindi",
            "title": "भारत में वायु नियमन",
            "subtitle": "Air Regulations in India — Hindi Illustrated Edition",
            "language": "hi",
            "category": "Aviation & Adventure",
            "epub_src": Path(r"C:\Users\adven\.gemini\antigravity\brain\f29d5831-aa2a-42aa-aebf-cdaf268db8e1\.user_uploaded\media_1796545404509_3679e1b0.epub"),
            "rights": "free-read",
            "edition": "Hindi Illustrated Open Edition",
            "year": "2026",
            "description": "डीजीसीए (DGCA) और भारतीय विमानन परीक्षाओं के लिए भारत में वायु नियमन का सचित्र हिंदी संस्करण।",
        },
        {
            "id": "atut-swasthya-hindi",
            "slug": "atut-swasthya-hindi",
            "title": "अटूट स्वास्थ्य",
            "subtitle": "The Unbreakable Fitness — Hindi Edition",
            "language": "hi",
            "category": "Yoga & Wellness",
            "epub_src": Path(r"C:\Users\adven\.gemini\antigravity\brain\f29d5831-aa2a-42aa-aebf-cdaf268db8e1\.user_uploaded\media_1796545404586_315df170.epub"),
            "rights": "free-read",
            "edition": "Hindi Open Edition",
            "year": "2026",
            "description": "शारीरिक शक्ति, सहनशक्ति और दीर्घायु जीवन के लिए व्यावहारिक हिंदी मार्गदर्शिका।",
        },
    ]

    catalog = []
    for spec in books_spec:
        slug = spec["slug"]
        cover_rel = spec.get("cover", "")
        if spec.get("cover_src") and spec["cover_src"].exists():
            dst_cov = APEX_DIR / cover_rel
            convert_image_to_webp(spec["cover_src"], dst_cov)

        epub_rel = ""
        chapters = []
        if spec.get("epub_src") and spec["epub_src"].exists():
            epub_name = f"{slug}.epub"
            shutil.copy2(spec["epub_src"], PUBLIC_BOOKS_DIR / epub_name)
            epub_rel = f"public/books/{epub_name}"
            chapters = extract_epub_chapters(
                PUBLIC_BOOKS_DIR / epub_name,
                PUBLIC_CHAPTERS_DIR / slug,
                is_poetry=spec.get("is_poetry", False),
            )
            if not cover_rel or not (APEX_DIR / cover_rel).exists():
                extracted_cov = ASSETS_BOOKS_DIR / f"book-{slug}.webp"
                if extract_epub_cover(PUBLIC_BOOKS_DIR / epub_name, extracted_cov):
                    cover_rel = f"assets/books/book-{slug}.webp"
        elif spec.get("docx_src") and spec["docx_src"].exists():
            chapters = extract_hindi_docx_chapters(spec["docx_src"], PUBLIC_CHAPTERS_DIR / slug)

        pdf_rel = ""
        if spec.get("pdf_src") and spec["pdf_src"].exists():
            pdf_name = f"{slug}.pdf"
            shutil.copy2(spec["pdf_src"], PUBLIC_BOOKS_DIR / pdf_name)
            pdf_rel = f"public/books/{pdf_name}"

        rec = {
            "id": spec["id"],
            "slug": slug,
            "title": spec["title"],
            "subtitle": spec.get("subtitle", ""),
            "author": "Dr Satinder Singh Malik",
            "language": spec["language"],
            "category": spec["category"],
            "cover": cover_rel if (cover_rel and (APEX_DIR / cover_rel).exists()) else "",
            "description": spec["description"],
            "edition": spec.get("edition", ""),
            "year": spec.get("year", "2026"),
            "isbn": spec.get("isbn", ""),
            "epub": epub_rel,
            "pdf": pdf_rel,
            "chapters_dir": f"public/chapters/{slug}" if chapters else "",
            "chapter_count": len(chapters),
            "rights": spec["rights"],
            "purchase_url": spec.get("purchase_url", ""),
            "audiobook_url": AUDIOBOOK_LINKS.get(slug, ("", ""))[0],
            "audiobook_length": AUDIOBOOK_LINKS.get(slug, ("", ""))[1],
            "is_poetry": spec.get("is_poetry", False),
            "last_updated": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
        }
        catalog.append(rec)
        print(f"Book: {slug} | epub={bool(epub_rel)} | pdf={bool(pdf_rel)} | chapters={len(chapters)}")

    (CONTENT_BOOKS_DIR / "catalog.json").write_text(
        json.dumps(catalog, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return catalog


def build_ventures():
    ventures = [
        {
            "id": "maximus",
            "name": "Maximus's Arthashastra",
            "category": "FinTech & Quantitative Systems",
            "url": "https://wealth.adventuressmalik.com",
            "image": "assets/site-maximus.webp",
            "description": "Trading software, the API, and the philosophy behind both.",
            "status": "Active",
            "flagship": True,
        },
        {
            "id": "storklife",
            "name": "Stork Life",
            "category": "Philosophy & Counselling",
            "url": "https://storklife.org",
            "image": "assets/site-storklife.webp",
            "description": "Free spiritual counselling & writing on consciousness.",
            "status": "Active",
        },
        {
            "id": "bluemaxstudios",
            "name": "BlueMax Studios",
            "category": "Film, Series & Creative Production",
            "url": "https://bluemaxstudios.com",
            "image": "assets/site-bluemaxstudios.webp",
            "description": "Independent film, series, and creative production studio.",
            "status": "Active",
        },
        {
            "id": "helloflight",
            "name": "Hello Flight",
            "category": "Aviation & Travel",
            "url": "https://helloflight.in",
            "image": "assets/site-helloflight.webp",
            "description": "Charter and travel booking, plus the operations console.",
            "status": "Active",
        },
        {
            "id": "republiccyberintel",
            "name": "Republic CyberIntel",
            "category": "Cybersecurity",
            "url": "https://republiccyberintel.com",
            "image": "assets/site-republiccyberintel.webp",
            "description": "Cyber intelligence and threat research for organisations.",
            "status": "Active",
        },
        {
            "id": "youthtravel",
            "name": "Youth Travel",
            "category": "Adventure & Travel",
            "url": "https://youthtravel.in",
            "image": "assets/site-youthtravel.webp",
            "description": "Journeys for people young enough to sleep badly and not mind.",
            "status": "Active",
        },
        {
            "id": "democracyindia",
            "name": "Democracy India",
            "category": "Civic Technology",
            "url": "https://democracyindia.com",
            "image": "assets/site-democracyindia.webp",
            "description": "Civic technology: making public information legible to the public.",
            "status": "Active",
        },
        {
            "id": "unbreakablefitness",
            "name": "The Unbreakable Fitness",
            "category": "Health & Conditioning",
            "url": "https://theunbreakablefitness.com/",
            "image": "assets/site-unbreakable-fitness.webp",
            "description": "Strength, conditioning and the long unglamorous middle of getting fit.",
            "status": "Active",
        },
    ]
    (CONTENT_VENTURES_DIR / "ventures.json").write_text(
        json.dumps(ventures, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return ventures


def categorize_paper(title: str) -> str:
    t = title.lower()
    if any(k in t for k in ["quantum", "wave particle", "fractal"]):
        return "Quantum & Foundations"
    if any(k in t for k in ["electrodynamic", "venus", "meteorology", "planetary"]):
        return "Celestial Electrodynamics"
    if any(k in t for k in ["equivalence", "plenum", "gravity", "theory of g", "mass of earth"]):
        return "Plenum Gravity & Equivalence"
    if any(k in t for k in ["dimension", "space time", "stretchable", "variable light", "vsl", "toroidal", "cosmos", "ime"]):
        return "IME Cosmos & Spacetime"
    return "Interdisciplinary"


def build_science():
    if not KB_JSON_PATH.exists():
        print("Warning: Knowledge Base extracted_data.json not found.")
        return []
    with open(KB_JSON_PATH, "r", encoding="utf-8") as f:
        raw_papers = json.load(f)

    EXCLUDED_PAPERS = {
        "IME_Cosmos_Complete.docx",
        "REDISCOVERING KOSMOS A5.pdf",
        "Revision Register - IME papers - 2026-10-05 (decisions).docx",
        "Revision Register - IME papers - 2026-10-07 (A10).docx",
        "Axiom or Theorem.docx",
        "Quantum Nature Below the Fractal Floor.pdf",
        "Recalculating the Mass of Earth Malik 2026.docx",
        "The Fundamental Nature of Dimensions.pdf",
        "The Weak Equivalence Principle as a Counting Theorem - Malik 2026.docx",
        "The Weak Principle as Counting Theorm of the Superfluid Plenum.docx",
    }

    # Clear old generated paper JSONs so removed papers don't linger
    for old_f in PUBLIC_SCIENCE_PAPERS_DIR.glob("*.json"):
        old_f.unlink()

    papers_index = []
    qa_passages = []

    for p in raw_papers:
        sf = p.get("source_file", "Untitled")
        if p.get("status") == "superseded" or sf in EXCLUDED_PAPERS:
            continue
        clean_title = re.sub(r"\.(docx|pdf)$", "", sf, flags=re.IGNORECASE).replace("_", " ").strip()
        slug = slugify(clean_title)
        sections = p.get("sections", [])
        # Extract abstract or first meaningful section
        abstract = ""
        cleaned_sections = []
        for idx, sec in enumerate(sections):
            heading = (sec.get("heading") or sec.get("title") or f"Section {idx+1}").strip()
            raw_text = sec.get("content") or sec.get("text") or ""
            if isinstance(raw_text, list):
                raw_text = "\n\n".join(str(x) for x in raw_text if x)
            text = str(raw_text).strip()
            if not text:
                continue
            if not abstract and ("abstract" in heading.lower() or len(text) > 120):
                abstract = text[:420]
            cleaned_sections.append({"heading": heading, "text": text})
            if p.get("status", "current") != "superseded" and len(text) > 60:
                qa_passages.append({
                    "paper_slug": slug,
                    "paper_title": clean_title,
                    "heading": heading,
                    "text": text[:1400],
                })

        eqs = p.get("equations", [])
        refs = p.get("references", [])
        kw = p.get("keywords", [])[:12]
        status = p.get("status", "current")
        superseded_by = p.get("superseded_by", "")

        summary = {
            "slug": slug,
            "title": clean_title,
            "source_file": sf,
            "authors": "Dr Satinder Singh Malik",
            "year": "2026",
            "category": categorize_paper(clean_title),
            "status": status,
            "superseded_by": superseded_by,
            "word_count": p.get("total_words", 0),
            "equation_count": len(eqs),
            "section_count": len(cleaned_sections),
            "keywords": kw,
            "abstract": abstract or "Read-only scientific paper from the IME Cosmos & Plenum Physics Knowledge Base.",
        }
        papers_index.append(summary)

        full_doc = {
            **summary,
            "sections": cleaned_sections,
            "equations": eqs[:120],
            "references": refs[:120],
            "numerical_results": p.get("numerical_results", [])[:40],
        }
        (PUBLIC_SCIENCE_PAPERS_DIR / f"{slug}.json").write_text(
            json.dumps(full_doc, ensure_ascii=False), encoding="utf-8"
        )

    # Sort current first, then by word count descending
    papers_index.sort(key=lambda x: (0 if x["status"] != "superseded" else 1, -x["word_count"]))
    (PUBLIC_SCIENCE_DIR / "papers-index.json").write_text(
        json.dumps(papers_index, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    (PUBLIC_SCIENCE_DIR / "qa-index.json").write_text(
        json.dumps(qa_passages, ensure_ascii=False), encoding="utf-8"
    )
    print(f"Science: exported {len(papers_index)} papers and {len(qa_passages)} Q&A passages.")
    return papers_index


def build_search_index(catalog, papers, ventures):
    items = []
    for b in catalog:
        items.append({
            "type": "Book",
            "title": b["title"],
            "subtitle": b["subtitle"],
            "description": b["description"],
            "language": b["language"],
            "category": b["category"],
            "url": f"/library/read/?slug={b['slug']}" if b["rights"] == "free-read" else b.get("purchase_url", "/library/"),
        })
    for p in papers:
        items.append({
            "type": "Research Paper",
            "title": p["title"],
            "subtitle": f"{p['category']} · {p['status'].title()}",
            "description": p["abstract"],
            "language": "en",
            "category": p["category"],
            "url": f"/science/?paper={p['slug']}",
        })
    for v in ventures:
        items.append({
            "type": "Venture",
            "title": v["name"],
            "subtitle": v["category"],
            "description": v["description"],
            "language": "en",
            "category": "Ventures",
            "url": v["url"],
        })
    pages = [
        ('Page', 'A Night at Hanle: The Dark Sky', '/films/a-night-at-hanle-the-dark-sky/', 'Watch the full free documentary set in Hanle, Ladakh. Explore empty space, cosmology and IME Cosmos.'),
        ('Page', 'Why I Made A Night at Hanle: The Dark Sky', '/articles/why-i-made-a-night-at-hanle/', 'The director’s motivation, nine fictional characters and the AI-assisted production process.'),
        ("Page", "My Journey & Biography", "/journey/", "IAF Su-30 MKI fighter pilot, airline captain, mountaineer, researcher, author, and musician."),
        ("Page", "Aviation Portfolio", "/aviation/", "Indian Air Force Su-30 MKI career and commercial airline captaincy."),
        ("Page", "Mountaineering & Adventures", "/adventures/", "Kilimanjaro, Mt Elbrus, Stok Kangri, Antarctica, Mt Kailash & Mansarovar."),
        ("Page", "Philosophy & Yoga (Purushartha)", "/philosophy/", "Dharma, Artha, Kama, and Moksha taught without dogma."),
        ("Page", "Lectures & Audiobooks", "/lectures/", "Audio companions, video lectures, and talks."),
        ("Page", "Music & Poetry", "/music/", "Original songs on Spotify, Apple Music, and YouTube."),
        ("Page", "Contact Dr Satinder Singh Malik", "/contact/", "Email, phone, and Stork Life spiritual lectures."),
    ]
    for typ, title, url, desc in pages:
        items.append({"type": typ, "title": title, "subtitle": "", "description": desc, "language": "en", "category": "Site", "url": url})

    (APEX_DIR / "public" / "search-index.json").write_text(
        json.dumps(items, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"Search index: {len(items)} entries.")


def build_sitemap_and_robots(catalog):
    base = "https://www.adventuressmalik.com"
    urls = [
        "/", "/library/", "/library/read/", "/science/", "/ime-cosmos/", "/ime-cosmos/guide.html", "/philosophy/",
        "/journey/", "/aviation/", "/adventures/", "/lectures/", "/music/",
        "/ventures/", "/contact/", "/search/",
        "/films/a-night-at-hanle-the-dark-sky/", "/articles/why-i-made-a-night-at-hanle/",
    ]
    for b in catalog:
        if b["rights"] == "free-read":
            urls.append(f"/library/read/?slug={b['slug']}")

    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:video="http://www.google.com/schemas/sitemap-video/1.1">']
    for u in urls:
        if u == "/films/a-night-at-hanle-the-dark-sky/":
            lines.append('  <url>\n    <loc>https://www.adventuressmalik.com/films/a-night-at-hanle-the-dark-sky/</loc>\n    <lastmod>2027-01-01</lastmod>\n    <video:video>\n      <video:thumbnail_loc>https://www.adventuressmalik.com/assets/films/yt-ep1-en.jpg</video:thumbnail_loc>\n      <video:title>A Night at Hanle: The Dark Sky</video:title>\n      <video:description>Watch the free documentary by Dr Satinder Singh Malik: a conversation in Hanle, Ladakh, about empty space and the unconfirmed IME Cosmos proposal.</video:description>\n      <video:player_loc>https://www.youtube.com/embed/oLyamFkfNf0</video:player_loc>\n      <video:duration>2858</video:duration>\n      <video:publication_date>2027-01-01T08:00:29+05:30</video:publication_date>\n      <video:requires_subscription>no</video:requires_subscription>\n    </video:video>\n  </url>')
            continue
        prio = "1.0" if u == "/" else ("0.9" if u in ("/library/", "/science/", "/ventures/", "/journey/") else "0.7")
        lines.append(f"  <url><loc>{base}{html.escape(u)}</loc><lastmod>{today}</lastmod><priority>{prio}</priority></url>")
    lines.append("</urlset>")
    (APEX_DIR / "sitemap.xml").write_text("\n".join(lines), encoding="utf-8")
    (APEX_DIR / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\nSitemap: {base}/sitemap.xml\n", encoding="utf-8"
    )


if __name__ == "__main__":
    catalog = build_books()
    ventures = build_ventures()
    papers = build_science()
    build_search_index(catalog, papers, ventures)
    build_sitemap_and_robots(catalog)
    print("Build complete.")

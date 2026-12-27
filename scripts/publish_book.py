#!/usr/bin/env python3
"""
Local CLI utility to publish a new book into D:\Trading\apex (The Stork Open Library).
Usage:
  python scripts/publish_book.py --title "My Book" --language en --category "Philosophy" --epub "path\to\book.epub" --cover "path\to\cover.png" --rights free-read
"""
import argparse
import json
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

from build_site import (
    APEX_DIR,
    ASSETS_BOOKS_DIR,
    CONTENT_BOOKS_DIR,
    PUBLIC_BOOKS_DIR,
    PUBLIC_CHAPTERS_DIR,
    convert_image_to_webp,
    extract_epub_chapters,
    extract_hindi_docx_chapters,
    slugify,
)


def main():
    ap = argparse.ArgumentParser(description="Publish a book to The Stork Open Library (static)")
    ap.add_argument("--title", required=True)
    ap.add_argument("--subtitle", default="")
    ap.add_argument("--slug", default="")
    ap.add_argument("--language", default="en", choices=["en", "hi"])
    ap.add_argument("--category", default="Philosophy & Consciousness")
    ap.add_argument("--description", default="")
    ap.add_argument("--edition", default="Digital Open Edition")
    ap.add_argument("--year", default=str(datetime.now().year))
    ap.add_argument("--isbn", default="")
    ap.add_argument("--epub", default="")
    ap.add_argument("--pdf", default="")
    ap.add_argument("--docx", default="")
    ap.add_argument("--cover", default="")
    ap.add_argument("--purchase-url", default="")
    ap.add_argument("--poetry", action="store_true")
    ap.add_argument("--rights", default="free-read", choices=["free-read", "free-download", "preview", "purchase-only", "coming-soon"])
    args = ap.parse_args()

    slug = args.slug or slugify(args.title)
    catalog_path = CONTENT_BOOKS_DIR / "catalog.json"
    catalog = json.loads(catalog_path.read_text(encoding="utf-8")) if catalog_path.exists() else []

    cover_rel = ""
    if args.cover and Path(args.cover).exists():
        dst_cov = ASSETS_BOOKS_DIR / f"book-{slug}.webp"
        convert_image_to_webp(Path(args.cover), dst_cov)
        cover_rel = f"assets/books/book-{slug}.webp"

    epub_rel = ""
    chapters = []
    if args.epub and Path(args.epub).exists():
        dst_epub = PUBLIC_BOOKS_DIR / f"{slug}.epub"
        shutil.copy2(args.epub, dst_epub)
        epub_rel = f"public/books/{slug}.epub"
        chapters = extract_epub_chapters(dst_epub, PUBLIC_CHAPTERS_DIR / slug, is_poetry=args.poetry)
    elif args.docx and Path(args.docx).exists():
        chapters = extract_hindi_docx_chapters(Path(args.docx), PUBLIC_CHAPTERS_DIR / slug)

    pdf_rel = ""
    if args.pdf and Path(args.pdf).exists():
        dst_pdf = PUBLIC_BOOKS_DIR / f"{slug}.pdf"
        shutil.copy2(args.pdf, dst_pdf)
        pdf_rel = f"public/books/{slug}.pdf"

    rec = {
        "id": slug,
        "slug": slug,
        "title": args.title,
        "subtitle": args.subtitle,
        "author": "Dr Satinder Singh Malik",
        "language": args.language,
        "category": args.category,
        "cover": cover_rel,
        "description": args.description or args.subtitle or args.title,
        "edition": args.edition,
        "year": args.year,
        "isbn": args.isbn,
        "epub": epub_rel,
        "pdf": pdf_rel,
        "chapters_dir": f"public/chapters/{slug}" if chapters else "",
        "chapter_count": len(chapters),
        "rights": args.rights,
        "purchase_url": args.purchase_url,
        "is_poetry": args.poetry,
        "last_updated": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
    }

    catalog = [b for b in catalog if b["slug"] != slug]
    catalog.append(rec)
    catalog_path.write_text(json.dumps(catalog, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Published '{args.title}' ({slug}) with {len(chapters)} chapters.")

    subprocess.run([sys.executable, str(APEX_DIR / "scripts" / "render_pages.py")], check=False)
    subprocess.run([sys.executable, str(APEX_DIR / "scripts" / "render_subpages.py")], check=False)


if __name__ == "__main__":
    main()

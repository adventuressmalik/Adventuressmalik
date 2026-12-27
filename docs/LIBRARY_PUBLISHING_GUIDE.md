# Library Publishing Guide — The Stork Open Library

## Overview
The Stork Open Library is 100% static. All book metadata lives in `content/books/catalog.json`, book assets in `public/books/`, covers in `assets/books/`, and extracted HTML chapters in `public/chapters/<slug>/`.

## Adding a New Book (CLI)
Run from `D:\Trading\apex`:
```powershell
python scripts\publish_book.py `
  --title "Book Title" `
  --slug "book-slug" `
  --language "en" `
  --category "Philosophy" `
  --epub "H:\Book Improvement\MyBook.epub" `
  --cover "H:\Book Improvement\cover.png" `
  --rights "free-read"
```

## Rights Modes
- `free-read`: Online HTML/EPUB/PDF reading enabled; download optional.
- `free-download`: Online reading + direct file download enabled.
- `preview`: Metadata, description, and sample chapter only.
- `purchase-only`: External publisher/store link only.
- `coming-soon` / `unpublished`: Excluded from public reading.

## Hindi & Poetry Formatting
- All Devanagari text is preserved in UTF-8 without transliteration or spelling changes.
- Verse/poetry blocks use `.verse-stanza` (`white-space: pre-line; text-align: left;`) so line breaks and stanza spacing remain intact.

## Rebuilding Indexes & Sitemap
```powershell
python scripts\build_site.py
```
This regenerates `public/search-index.json`, `sitemap.xml`, `robots.txt`, and static book landing pages.

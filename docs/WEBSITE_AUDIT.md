# Website Audit — adventuressmalik.com

**Date:** 2026-12-02  
**Source Directory:** `D:\Trading\apex`  
**Rollback Backup:** `D:\Trading\archive\apex-backup-2026-12-02`

## 1. Existing Stack & Hosting
- **Frontend:** Pure static HTML/CSS/vanilla JS (`index.html`, 1,450 lines, 84.9 KB). No bundler, framework, or Node build step.
- **Assets:** `assets/` contains WebP responsive images (`1240w`, `2400w`), 10 rotating hero frames (`assets/hero/seq1..10`), 7 book covers (`assets/books/`), 7 venture screenshots (`assets/site-*.webp`), 6 YouTube video thumbnails (`assets/video-*.jpg`), and favicons.
- **Deployment:** Static files served via Caddy (`D:\Trading\deploy\caddy\README.md`).

## 2. Identified Issues & Gaps
1. **Hero Height:** `.hero-frame` uses `aspect-ratio: 16/10; width: 100%`, which exceeds 600–800px on desktop viewports, pushing the stats strip and primary content below the fold.
2. **Navigation:** Only 4 in-page anchor links (`#about`, `#philosophy`, `#ventures`, `#contact`). No dedicated pages for Open Library, Science/Research, Philosophy, Aviation, Adventures, Lectures, Music, or Search.
3. **Broken/Unstyled Font References:** `index.html` inline `@font-face` rules referenced local UUIDs (`ab11ae0d-...`) that do not exist in `D:\Trading\apex`, falling back to system fonts.
4. **Books & Open Library:** Books are only a tab inside `#about` with external Amazon/GarudaLife links; no online reader, no catalog JSON, no Hindi/Devanagari verse reader, and 3 books lack cover art.
5. **Science / Knowledge Base:** `E:\Knowledge Base` contains 41 parsed scientific papers (32 current, 9 superseded) in `kb_data/extracted_data.json` plus `H:\Documents\Research\IME_Cosmos_Edition3_Illustrated_Malik_2026_light.pdf`, none of which are accessible on `adventuressmalik.com`.
6. **Ventures Update:** `Creator Toolkit` (`wealth.adventuressmalik.com/api`) has transitioned to **BlueMax Studios** (`https://bluemaxstudios.com`) and requires an updated card and live screenshot (`assets/site-bluemaxstudios.webp`).
7. **SEO & Discoverability:** Single-page structure lacks `sitemap.xml`, `robots.txt`, canonical URLs per topic, `Book` / `ScholarlyArticle` / `BreadcrumbList` JSON-LD schemas, and static site search.

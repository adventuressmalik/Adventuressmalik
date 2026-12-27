# Deployment & Rollback Guide — adventuressmalik.com

## Local Preview
Serve `D:\Trading\apex` locally with Python's built-in HTTP server:
```powershell
cd D:\Trading\apex
python -m http.server 8080
```
Open `http://localhost:8080` in your browser.

## Production Deployment (Static)
`D:\Trading\apex` is 100% static (HTML, CSS, JS, JSON, WebP, EPUB, PDF). Deploy by syncing `D:\Trading\apex` (excluding `docs/`, `scripts/`, and any private drafts) to the Caddy static root or any static host (Cloudflare Pages, GitHub Pages, Nginx, Vercel).

## Rollback Strategy
A full pre-redesign snapshot is stored at:
`D:\Trading\archive\apex-backup-2026-12-02`
To roll back immediately, copy `D:\Trading\archive\apex-backup-2026-12-02\*` back into `D:\Trading\apex\`.

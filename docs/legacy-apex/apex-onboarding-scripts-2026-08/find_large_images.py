#!/usr/bin/env python3
import json
import re
from pathlib import Path

content = Path('d:/Trading/apex/Index2.html').read_text(encoding='utf-8', errors='ignore')

manifest_match = re.search(r'<script type="__bundler/manifest">\s*(\{.*?\})\s*</script>', content, re.DOTALL)
if not manifest_match:
    print("No manifest found")
    exit(1)

manifest = json.loads(manifest_match.group(1))

# Find large image files that might be the hero
large_images = []
for uuid, data_info in manifest.items():
    mime = data_info.get('mime', '')
    data = data_info.get('data', '')
    if mime.startswith('image/') and data:
        size = len(data)
        if 'jpeg' in mime or 'jpg' in mime or 'webp' in mime:
            large_images.append((uuid, mime, size))

# Sort by size descending and show the top ones
large_images.sort(key=lambda x: x[2], reverse=True)
print("Large image files (potential hero images):")
for uuid, mime, size in large_images[:20]:
    size_kb = size / 1024
    print(f"{uuid}: {mime} - {size_kb:.0f} KB")

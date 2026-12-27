#!/usr/bin/env python3
import json
import re
import base64
from pathlib import Path

# Read Index2.html
content = Path('d:/Trading/apex/Index2.html').read_text(encoding='utf-8', errors='ignore')

# Extract manifest
manifest_match = re.search(r'<script type="__bundler/manifest">\s*(\{.*?\})\s*</script>', content, re.DOTALL)
if not manifest_match:
    print("ERROR: manifest not found")
    exit(1)

manifest_text = manifest_match.group(1)
manifest = json.loads(manifest_text)

# The UUID for the logo/brand image
logo_uuid = '35b03d96-bcce-448e-9b95-22a23354a234'

if logo_uuid not in manifest:
    print(f"ERROR: UUID {logo_uuid} not found in manifest")
    print("Available UUIDs:", list(manifest.keys())[:5])
    exit(1)

data_info = manifest[logo_uuid]
mime_type = data_info.get('mime', '')
data = data_info.get('data', '')

print(f"Logo UUID: {logo_uuid}")
print(f"MIME type: {mime_type}")

if not data:
    print("ERROR: No data for logo")
    exit(1)

# The data in the manifest is already base64 encoded
try:
    image_bytes = base64.b64decode(data)
except Exception as e:
    print(f"ERROR decoding: {e}")
    exit(1)

# Determine filename based on mime type
if 'png' in mime_type:
    filename = 'brand-logo.png'
elif 'jpg' in mime_type or 'jpeg' in mime_type:
    filename = 'brand-logo.jpg'
elif 'webp' in mime_type:
    filename = 'brand-logo.webp'
else:
    filename = 'brand-logo.png'

output_path = Path(f'd:/Trading/apex/assets/{filename}')
output_path.write_bytes(image_bytes)
print(f"✓ Saved {filename} ({len(image_bytes)} bytes)")

# Now update index.html
index_content = Path('d:/Trading/apex/index.html').read_text(encoding='utf-8')
index_content = index_content.replace(
    f'<img src="{logo_uuid}"',
    f'<img src="assets/{filename}"'
)
Path('d:/Trading/apex/index.html').write_text(index_content, encoding='utf-8')
print(f"✓ Updated index.html to use assets/{filename}")

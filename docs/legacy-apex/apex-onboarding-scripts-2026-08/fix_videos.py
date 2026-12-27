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

# Video UUIDs in order (matching the video links in the HTML)
video_uuids = [
    '5b527b38-011d-449b-bc26-fe7fab7cb90b',  # youtu.be/u76tXZ2lGxo
    'd2123d01-bbc5-47b7-87b7-5ada2228c74a',  # youtu.be/xDezcB5c-NM
    '1318acd9-de4b-4f95-9a25-ab7aa0bdaba8',  # youtu.be/LlocNZpyUoI
    '0472bb37-dd4c-4048-bcec-ece6d42e2654',  # youtu.be/QBRGJNAhfxs
    '27ea3345-b4bc-41ee-93b8-4003e0ad39e9',  # youtu.be/uetiixVyhbc
    'f2f083de-4693-472c-a26d-bbea1aa7016d',  # youtu.be/CAJBUY3Y4VQ
]

video_titles = [
    'video-1',
    'video-2',
    'video-3',
    'video-4',
    'video-5',
    'video-6',
]

# Extract videos
uuid_to_file = {}
for uuid, title in zip(video_uuids, video_titles):
    if uuid not in manifest:
        print(f"ERROR: UUID {uuid} not found in manifest")
        continue
    
    data_info = manifest[uuid]
    mime_type = data_info.get('mime', '')
    data = data_info.get('data', '')
    
    if not data:
        print(f"ERROR: No data for {uuid}")
        continue
    
    # Determine filename based on mime type
    if 'png' in mime_type:
        ext = 'png'
    elif 'jpg' in mime_type or 'jpeg' in mime_type:
        ext = 'jpg'
    elif 'webp' in mime_type:
        ext = 'webp'
    else:
        ext = 'png'
    
    filename = f'{title}.{ext}'
    
    # The data in the manifest is already base64 encoded
    try:
        image_bytes = base64.b64decode(data)
    except Exception as e:
        print(f"ERROR decoding {uuid}: {e}")
        continue
    
    output_path = Path(f'd:/Trading/apex/assets/{filename}')
    output_path.write_bytes(image_bytes)
    uuid_to_file[uuid] = filename
    print(f"✓ Saved {filename} ({len(image_bytes)} bytes)")

# Update index.html
index_content = Path('d:/Trading/apex/index.html').read_text(encoding='utf-8')
for uuid, filename in uuid_to_file.items():
    index_content = index_content.replace(
        f'src="{uuid}"',
        f'src="assets/{filename}"'
    )
    print(f"✓ Updated index.html to use assets/{filename}")

Path('d:/Trading/apex/index.html').write_text(index_content, encoding='utf-8')
print("\nDone!")

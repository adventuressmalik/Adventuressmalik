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

# Map UUIDs to venture image filenames based on the order in Index2.html template
uuid_to_name = {}

# Extract the template to find which UUID goes with which venture
template_match = re.search(r'<script type="__bundler/template">\s*"(.*?)"\s*</script>', content, re.DOTALL)
if template_match:
    template_text = template_match.group(1)
    # Unescape the template
    template_html = json.loads('"' + template_text + '"')
    
    # Find venture URLs and their associated UUIDs in order
    venture_pattern = r'<a class="venture[^"]*"[^>]*style="background-image: url\(&quot;([a-f0-9-]+)&quot;\)'
    ventures = re.findall(venture_pattern, template_html)
    
    venture_names = [
        'site-maximus.jpg',        # Maximus's Arthashastra - but this might use logo
        'site-storklife.jpg',
        'site-helloflight.jpg',
        'site-republiccyberintel.jpg',
        'site-youthtravel.jpg',
        'site-democracyindia.jpg',
        'creator.webp',
        'site-unbreakable-fitness.jpg'
    ]
    
    for uuid, name in zip(ventures, venture_names):
        uuid_to_name[uuid] = name
        print(f"UUID {uuid} -> {name}")

# Extract and save images
for uuid, data_info in manifest.items():
    if uuid not in uuid_to_name:
        print(f"Skipping {uuid}: not a venture image")
        continue
    
    filename = uuid_to_name[uuid]
    mime_type = data_info.get('mime', '')
    data = data_info.get('data', '')
    
    if not data:
        print(f"ERROR: No data for {uuid}")
        continue
    
    # The data in the manifest is already base64 encoded
    try:
        image_bytes = base64.b64decode(data)
    except Exception as e:
        print(f"ERROR decoding {uuid}: {e}")
        continue
    
    output_path = Path(f'd:/Trading/apex/assets/{filename}')
    output_path.write_bytes(image_bytes)
    print(f"✓ Saved {filename} ({len(image_bytes)} bytes)")

print("\nDone extracting images from Index2.html manifest")

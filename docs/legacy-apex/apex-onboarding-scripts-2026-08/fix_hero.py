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

# Extract template to find the hero image UUID
template_match = re.search(r'<script type="__bundler/template">\s*"(.*?)"\s*</script>', content, re.DOTALL)
if template_match:
    template_text = template_match.group(1)
    template_html = json.loads('"' + template_text + '"')
    
    # Find the hero image src
    hero_match = re.search(r'alt="Dr Malik at the intersection[^"]*"[^>]*src="([a-f0-9-]+)"', template_html)
    if hero_match:
        hero_uuid = hero_match.group(1)
        print(f"Hero UUID: {hero_uuid}")
        
        if hero_uuid in manifest:
            data_info = manifest[hero_uuid]
            mime_type = data_info.get('mime', '')
            data = data_info.get('data', '')
            
            print(f"MIME type: {mime_type}")
            
            if data:
                try:
                    image_bytes = base64.b64decode(data)
                    output_path = Path(f'd:/Trading/apex/assets/hero.jpg')
                    output_path.write_bytes(image_bytes)
                    print(f"✓ Saved hero.jpg ({len(image_bytes)} bytes)")
                except Exception as e:
                    print(f"ERROR: {e}")
        else:
            print(f"ERROR: UUID {hero_uuid} not found in manifest")
    else:
        print("Hero image not found in template")
else:
    print("Template not found")

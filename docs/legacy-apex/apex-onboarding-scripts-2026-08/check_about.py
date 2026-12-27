#!/usr/bin/env python3
import json
import re
from pathlib import Path

# Read both files
index2_content = Path('d:/Trading/apex/Index2.html').read_text(encoding='utf-8', errors='ignore')
index1_content = Path('d:/Trading/apex/index.html').read_text(encoding='utf-8', errors='ignore')

# Extract template from Index2
template_match = re.search(r'<script type="__bundler/template">\s*"(.*?)"\s*</script>', index2_content, re.DOTALL)
if template_match:
    template_text = template_match.group(1)
    index2_html = json.loads('"' + template_text + '"')
else:
    print("Template not found in Index2.html")
    exit(1)

# Find about section in both
about_pattern = r'<section id="about"[^>]*>.*?</section>'

about2_match = re.search(about_pattern, index2_html, re.DOTALL)
about1_match = re.search(about_pattern, index1_content, re.DOTALL)

if about2_match:
    about2_text = about2_match.group(0)
    print("=== ABOUT SECTION IN INDEX2.HTML ===")
    print(about2_text[:1500])
    print("\n...")
else:
    print("About section not found in Index2.html")

if about1_match:
    about1_text = about1_match.group(0)
    print("\n\n=== ABOUT SECTION IN INDEX.HTML ===")
    print(about1_text[:1500])
    print("\n...")
else:
    print("\n\nAbout section not found in index.html")

# Show if they're different
if about2_match and about1_match:
    if about2_text == about1_text:
        print("\n\n✓ Both sections are identical")
    else:
        print("\n\n✗ Sections are DIFFERENT")
        print("\nLength Index2:", len(about2_text))
        print("Length Index1:", len(about1_text))

#!/usr/bin/env python3
from pathlib import Path

# Read the file
content = Path('d:/Trading/apex/index.html').read_text(encoding='utf-8')

# Replace The Unbreakable Fitness image only (more targeted)
# Find and replace the specific line
lines = content.split('\n')
for i, line in enumerate(lines):
    if 'The Unbreakable Fitness' in line and i > 0:
        # Check the previous line for the venture link
        if '<a class="venture"' in lines[i-1]:
            # Replace the image in the previous line
            lines[i-1] = lines[i-1].replace("url('assets/site-storklife.jpg')", "url('assets/site-unbreakable-fitness.jpg')")
            print(f"Updated line {i-1}: The Unbreakable Fitness image")

# Write back
Path('d:/Trading/apex/index.html').write_text('\n'.join(lines), encoding='utf-8')
print("Done!")

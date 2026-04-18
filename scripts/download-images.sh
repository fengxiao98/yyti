#!/bin/bash
# Download GameKee images with proper headers

CHARACTERS_FILE="src/data/characters.json"
OUTPUT_DIR="dist/images/characters"
THUMB_SIZE="w_176"
FULL_SIZE="w_615"

mkdir -p "$OUTPUT_DIR"

# Function to download image
download_img() {
    local url="$1"
    local filepath="$2"
    local name=$(basename "$filepath" .jpg)
    
    if [ -f "$filepath" ]; then
        echo "  Already exists: $name"
        return
    fi
    
    curl -sL -A "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36" \
      -H "Accept: image/webp,image/apng,image/*,*/*;q=0.8" \
      -H "Accept-Language: en-US,en;q=0.9" \
      -H "Referer: https://www.gamekee.com/" \
      "$url" -o "$filepath"
    
    # Check if downloaded successfully
    if file "$filepath" | grep -q "PNG\|JPEG\|image"; then
        echo "  Downloaded: $name"
    else
        echo "  Failed: $name"
        rm -f "$filepath"
    fi
}

echo "Downloading character images..."
count=0

# Read characters and download first image of each
python3 << 'PYTHON'
import json
import os
import subprocess
import time

with open('src/data/characters.json', 'r') as f:
    characters = json.load(f)

os.makedirs('dist/images/characters', exist_ok=True)

for ch in characters:
    images = ch.get('images', [])
    if not images:
        continue
    
    # Get first image (thumb)
    img_url = images[0]
    if not img_url.startswith('//'):
        continue
    
    url = 'https:' + img_url
    
    # Extract filename from URL
    filename = img_url.split('/')[-1]
    if not filename:
        continue
    
    filepath = f'dist/images/characters/{ch["name"]}.png'
    
    # Skip if exists
    if os.path.exists(filepath):
        print(f'  Skip: {ch["name"]}')
        continue
    
    # Download with curl
    cmd = [
        'curl', '-sL', '-A', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        '-H', 'Accept: image/webp,image/apng,image/*,*/*;q=0.8',
        '-H', 'Accept-Language: en-US,en;q=0.9',
        '-H', 'Referer: https://www.gamekee.com/',
        '-o', filepath,
        url
    ]
    
    result = subprocess.run(cmd)
    if result.returncode == 0:
        # Verify it's an image
        result2 = subprocess.run(['file', '--mime-type', filepath], capture_output=True, text=True)
        if 'image' in result2.stdout:
            print(f'  OK: {ch["name"]}')
        else:
            print(f'  FAIL: {ch["name"]}')
            if os.path.exists(filepath):
                os.remove(filepath)
    else:
        print(f'  ERROR: {ch["name"]}')
    
    time.sleep(0.3)  # Rate limiting

print(f'\nDownloaded images for {len(characters)} characters')
PYTHON

echo "Done!"

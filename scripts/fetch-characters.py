import urllib.request
import ssl
import re
import json
import time

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

def extract_character_info(html, default_name):
    result = {
        name: default_name,
        location: ,
        description: ,
        background: ,
        imageUrl: 
    }
    main_match = re.search(r<main[^>]*>(.*?)</main>, html, re.DOTALL)
    if not main_match:
        return result
    content = main_match.group(1)
    text = re.sub(r<div[^>]*>, 
, content)
    text = re.sub(r</div>, , text)
    text = re.sub(r<[^>]+>, , text)
    text = re.sub(r\s+,  , text)
    lines = [l.strip() for l in text.split(
) if l.strip()]
    name_idx = -1
    for i, line in enumerate(lines):
        if default_name in line and i > 10:
            name_idx = i
            break
    if name_idx >= 0:
        if name_idx + 1 < len(lines):
            loc = lines[name_idx + 1]
            if · in loc or 开封 in loc or 沂京 in loc or 清河 in loc:
                result[location] = loc
                name_idx += 1
        if name_idx + 1 < len(lines):
            desc = lines[name_idx + 1]
            if len(desc) > 20:
                result[description] = desc
    return result

with open(characters_final.json, r, encoding=utf-8) as f:
    characters = json.load(f)
print(str(len(characters)) +  characters)
results = []
for char in characters:
    try:
        url = https://www.pe.gamekee.com + char[url]
        req = urllib.request.Request(url, headers={User-Agent: Mozilla/5.0})
        with urllib.request.urlopen(req, context=ctx, timeout=10) as resp:
            html = resp.read().decode(utf-8)
        info = extract_character_info(html, char[name])
        results.append(info)
        time.sleep(0.1)
    except:
        pass
with open(src/data/characters_raw.json, w, encoding=utf-8) as f:
    json.dump(results, f, ensure_ascii=False, indent=2)
print(Done + str(len(results)))

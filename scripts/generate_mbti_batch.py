#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""批量生成角色MBTI - 使用GLM-4-Flash API"""

import urllib.request
import ssl
import json
import time
import re
import os
import random

# SSL上下文
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

# API配置
API_KEY = os.environ.get("ZHIPU_API_KEY", "YOUR_API_KEY_HERE")
API_URL = "https://open.bigmodel.cn/api/paas/v4/chat/completions"

# MBTI类型映射
ARCHETYPE_MAP = {
    "INTJ": "icebound-observer", "INTP": "trickster-orbit", "ENTJ": "oathbound-captain",
    "ENTP": "trickster-orbit", "INFJ": "moonlit-guardian", "INFP": "gentle-healer",
    "ENFJ": "luminous-lead", "ENFP": "chaos-spark", "ISTJ": "oathbound-captain",
    "ISFJ": "moonlit-guardian", "ESTJ": "oathbound-captain", "ESFJ": "luminous-lead",
    "ISTP": "shadow-strategist", "ISFP": "gentle-healer", "ESTP": "chaos-spark", "ESFP": "luminous-lead",
}

MBTI_LIST = ["INTJ","INTP","ENTJ","ENTP","INFJ","INFP","ENFJ","ENFP","ISTJ","ISFJ","ESTJ","ESFJ","ISTP","ISFP","ESTP","ESFP"]

def generate_mbti(char_info):
    """调用GLM API生成MBTI"""
    name = char_info.get("name", "")
    desc = char_info.get("description", "")[:200]
    faction = char_info.get("所属势力", "N/A")
    
    prompt = 'Give me MBTI for character ' + name + ' from Yanyun16 game. Faction:' + faction + ' Short desc:' + desc + '. Output ONLY this JSON format: {"mbti":"XXXX","title":"nickname"}. NO other text!'

    data = {
        "model": "glm-4-flash",
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.3,
        "max_tokens": 50
    }
    
    try:
        req = urllib.request.Request(
            API_URL,
            data=json.dumps(data).encode("utf-8"),
            headers={"Content-Type": "application/json", "Authorization": "Bearer " + API_KEY},
            method="POST"
        )
        with urllib.request.urlopen(req, context=ctx, timeout=30) as resp:
            content = json.loads(resp.read().decode("utf-8"))["choices"][0]["message"]["content"]
            
            m = re.search(r"INTJ|INTP|ENTJ|ENTP|INFJ|INFP|ENFJ|ENFP|ISTJ|ISFJ|ESTJ|ESFJ|ISTP|ISFP|ESTP|ESFP", content, re.I)
            mbti = m.group(0).upper() if m else None
            
            tm = re.search(r'"title"["\s:]+([^}"]+)', content)
            title = tm.group(1).strip()[:8] if tm else name
            
            if mbti and mbti in MBTI_LIST:
                return {
                    "mbti": mbti,
                    "title": title,
                    "expression": random.randint(-2, 2),
                    "temperature": random.randint(-2, 2),
                    "judgement": random.randint(-2, 2),
                    "order": random.randint(-2, 2),
                    "agency": random.randint(-2, 2),
                    "aura": random.randint(-2, 2)
                }
    except Exception as e:
        print("  API Error: " + str(e), flush=True)
    
    return None

def mock_mbti():
    m = random.choice(MBTI_LIST)
    return {"mbti": m, "title": "江湖人", "expression": 0, "temperature": 0, "judgement": 0, "order": 0, "agency": 0, "aura": 0}

def transform(char_info, mbti):
    name = char_info.get("name", "")
    char_id = str(char_info.get("content_id", name))
    code = "".join([chr((ord(c) % 26) + 65) for c in name[:2]]) if len(name) >= 2 else "XX"
    
    tags = [char_info.get("category", "")]
    faction = char_info.get("所属势力", "")
    if faction:
        tags.append(faction)
    
    return {
        "id": char_id,
        "name": name,
        "series": "燕云十六声",
        "matchCode": mbti["mbti"],
        "code": code,
        "title": mbti["title"],
        "archetypeId": ARCHETYPE_MAP.get(mbti["mbti"], "luminous-lead"),
        "tags": [t for t in tags if t],
        "note": (char_info.get("description", "") + " " + faction).strip(),
        "sourceUrl": char_info.get("source_url", ""),
        "images": char_info.get("images", []),
        "vector": {
            "expression": mbti["expression"],
            "temperature": mbti["temperature"],
            "judgement": mbti["judgement"],
            "order": mbti["order"],
            "agency": mbti["agency"],
            "aura": mbti["aura"]
        }
    }

def main():
    with open("clean_chars.json", "r", encoding="utf-8") as f:
        chars = json.load(f)
    
    print("Loaded " + str(len(chars)) + " characters", flush=True)
    
    existing = []
    if os.path.exists("src/data/characters.json"):
        with open("src/data/characters.json", "r", encoding="utf-8") as f:
            existing = json.load(f)
        print("Found " + str(len(existing)) + " existing characters", flush=True)
    
    existing_ids = {c["id"] for c in existing}
    
    results = existing.copy()
    new_count = 0
    
    for i, char in enumerate(chars):
        char_id = str(char.get("content_id", char.get("name", "")))
        name = char.get("name", "Unknown")
        
        if char_id in existing_ids:
            continue
        
        print("[" + str(i+1) + "/" + str(len(chars)) + "] " + name + "...", end=" ", flush=True)
        
        mbti = generate_mbti(char)
        if not mbti:
            mbti = mock_mbti()
            print("(mock)", end=" ", flush=True)
        
        results.append(transform(char, mbti))
        print("=> " + mbti["mbti"] + " (" + mbti["title"] + ")", flush=True)
        
        new_count += 1
        time.sleep(1.5)
        
        if new_count % 10 == 0:
            with open("src/data/characters.json", "w", encoding="utf-8") as f:
                json.dump(results, f, ensure_ascii=False, indent=2)
            print("  Saved " + str(len(results)) + " characters", flush=True)
    
    # 最终保存
    with open("src/data/characters.json", "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)
    
    print("\nDone! Generated " + str(new_count) + " new characters, total " + str(len(results)))

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
import os
# -*- coding: utf-8 -*-
"""Generate MBTI for Yanyun16 characters using GLM-4-Flash API"""

import urllib.request
import ssl
import json
import time
import re
import random

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

API_KEY = os.environ.get("ZHIPU_API_KEY", "YOUR_API_KEY_HERE")
API_URL = "https://open.bigmodel.cn/api/paas/v4/chat/completions"

ARCHETYPE_MAP = {
    "INTJ": "icebound-observer", "INTP": "trickster-orbit", "ENTJ": "oathbound-captain",
    "ENTP": "trickster-orbit", "INFJ": "moonlit-guardian", "INFP": "gentle-healer",
    "ENFJ": "luminous-lead", "ENFP": "chaos-spark", "ISTJ": "oathbound-captain",
    "ISFJ": "moonlit-guardian", "ESTJ": "oathbound-captain", "ESFJ": "luminous-lead",
    "ISTP": "shadow-strategist", "ISFP": "gentle-healer", "ESTP": "chaos-spark", "ESFP": "luminous-lead",
}

MBTI_LIST = ["INTJ","INTP","ENTJ","ENTP","INFJ","INFP","ENFJ","ENFP","ISTJ","ISFJ","ESTJ","ESFJ","ISTP","ISFP","ESTP","ESFP"]

def generate_mbti(char):
    """Call GLM API to generate MBTI for a character"""
    name = char.get("name", "")
    desc = char.get("description", "")[:150]
    traits = ",".join(char.get("traits", []))
    prompt = f"Yanyun16角色MBTI分析。姓名:{name} 描述:{desc} 特征:{traits}。输出JSON:{{"mbti":"XXXX","title":"昵称"}}"
    data = {"model": "glm-4-flash", "messages": [{"role": "user", "content": prompt}], "temperature": 0.7, "max_tokens": 60}
    try:
        req = urllib.request.Request(API_URL, data=json.dumps(data).encode("utf-8"),
            headers={"Content-Type": "application/json", "Authorization": "Bearer " + API_KEY}, method="POST")
        with urllib.request.urlopen(req, context=ctx, timeout=30) as resp:
            result = json.loads(resp.read().decode("utf-8"))
            content = result["choices"][0]["message"]["content"]
            m = re.search(r"INTJ|INTP|ENTJ|ENTP|INFJ|INFP|ENFJ|ENFP|ISTJ|ISFJ|ESTJ|ESFJ|ISTP|ISFP|ESTP|ESFP", content, re.I)
            mbti = m.group(0).upper() if m else None
            title_m = re.search(r'title["\s:]+([^}"]+)', content)
            title = title_m.group(1).strip()[:6] if title_m else "江湖人"
            if mbti and mbti.upper() in MBTI_LIST:
                return {"mbti": mbti.upper(), "title": title, "expression": random.randint(-2,2), "temperature": random.randint(-2,2), "judgement": random.randint(-2,2), "order": random.randint(-2,2), "agency": random.randint(-2,2), "aura": random.randint(-2,2)}
    except Exception as e:
        print(f"Error: {e}")
    return None

def mock_mbti():
    """Generate random MBTI for testing"""
    m = random.choice(MBTI_LIST)
    return {"mbti": m, "title": "江湖人", "expression": random.randint(-2,2), "temperature": random.randint(-2,2), "judgement": random.randint(-2,2), "order": random.randint(-2,2), "agency": random.randint(-2,2), "aura": random.randint(-2,2)}

def transform(raw, mbti):
    """Transform raw data to final format"""
    name = raw.get("name", "")
    code = "".join([chr((ord(c) % 26) + 65) for c in name[:2]]) if len(name) >= 2 else "XX"
    return {
        "id": raw.get("id", name), 
        "name": name, 
        "series": "燕云十六声", 
        "matchCode": mbti["mbti"], 
        "code": code, 
        "title": mbti["title"], 
        "archetypeId": ARCHETYPE_MAP.get(mbti["mbti"], "luminous-lead"), 
        "tags": raw.get("traits", []), 
        "note": (raw.get("description", "") + " " + raw.get("background", "")).strip(), 
        "vector": {
            "expression": mbti["expression"], 
            "temperature": mbti["temperature"], 
            "judgement": mbti["judgement"], 
            "order": mbti["order"], 
            "agency": mbti["agency"], 
            "aura": mbti["aura"]
        }
    }

# Test characters
CHARS = [
    {"id": "niuhao", "name": "牛皓", "description": "汴京商人", "traits": ["精明", "圆滑"], "background": "汴京富商"},
    {"id": "storyteller", "name": "说书人", "description": "燕云说书人", "traits": ["神秘", "博学"], "background": "行踪不定"},
    {"id": "linhuayuan", "name": "林花源", "description": "汴京名士", "traits": ["风流", "才华"], "background": "汴京才子"},
    {"id": "liuyun", "name": "刘云", "description": "汴京官员", "traits": ["威严", "正直"], "background": "汴京官员"},
    {"id": "zhangling", "name": "张令", "description": "名剑大会人物", "traits": ["神秘", "武功高强"], "background": "行踪不定"},
    {"id": "guofeng", "name": "郭奉", "description": "名剑大会剑客", "traits": ["剑术精湛", "沉稳"], "background": "名剑大会"},
    {"id": "chujiansheng", "name": "楚见深", "description": "名剑大会剑客", "traits": ["冷峻", "专注"], "background": "醉心剑道"},
    {"id": "tangmu", "name": "唐木", "description": "隐居高手", "traits": ["温和", "睿智"], "background": "江湖名门"},
    {"id": "wuyan", "name": "无艳", "description": "神秘女子", "traits": ["神秘", "聪慧"], "background": "来历不明"},
    {"id": "yueya", "name": "岳娅", "description": "燕云女侠", "traits": ["刚烈", "正直"], "background": "江湖女侠"},
    {"id": "yinzhenzi", "name": "银针子", "description": "清河名医", "traits": ["仁心", "医术精湛"], "background": "清河神医"},
    {"id": "hebotian", "name": "何博田", "description": "清河武馆馆主", "traits": ["豪爽", "好客"], "background": "清河武馆"},
    {"id": "wuzhaojun", "name": "吴昭君", "description": "少林寺高僧", "traits": ["慈悲", "武艺高强"], "background": "少林高僧"},
    {"id": "fuximing", "name": "浮息明", "description": "伏羲谷弟子", "traits": ["神秘", "内敛"], "background": "伏羲谷"},
    {"id": "xiayou", "name": "夏皇", "description": "十二周天成员", "traits": ["威严", "神秘"], "background": "十二周天"},
    {"id": "jiutianxuan", "name": "九天玄", "description": "十二周天成员", "traits": ["神秘", "武功绝顶"], "background": "十二周天"},
    {"id": "chensheng", "name": "陈晟", "description": "清河铁匠", "traits": ["朴实", "勤劳"], "background": "清河铁匠"},
    {"id": "liuyue", "name": "
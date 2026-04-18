# -*- coding: utf-8 -*-
import os
"""
燕云十六声角色 MBTI 生成脚本
使用 GLM-4-Flash 免费模型
"""

import urllib.request
import ssl
import json
import time
import re
import random

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

# API 配置
API_KEY = os.environ.get("ZHIPU_API_KEY", "YOUR_API_KEY_HERE")
API_URL = "https://open.bigmodel.cn/api/paas/v4/chat/completions"
MODEL = "glm-4-flash"
QPS_LIMIT = 1  # 每秒1个请求

# MBTI 类型映射
MBTI_TYPES = [
    "INTJ", "INTP", "ENTJ", "ENTP",
    "INFJ", "INFP", "ENFJ", "ENFP",
    "ISTJ", "ISFJ", "ESTJ", "ESFJ",
    "ISTP", "ISFP", "ESTP", "ESFP"
]

# 原型映射 (基于 MBTI 首字母组合)
ARCHETYPE_MAP = {
    "INTJ": "icebound-observer",
    "INTP": "shadow-strategist",
    "ENTJ": "oathbound-captain",
    "ENTP": "trickster-orbit",
    "INFJ": "moonlit-guardian",
    "INFP": "gentle-healer",
    "ENFJ": "luminous-lead",
    "ENFP": "chaos-spark",
    "ISTJ": "oathbound-captain",
    "ISFJ": "moonlit-guardian",
    "ESTJ": "oathbound-captain",
    "ESFJ": "luminous-lead",
    "ISTP": "shadow-strategist",
    "ISFP": "gentle-healer",
    "ESTP": "chaos-spark",
    "ESFP": "luminous-lead"
}

def call_glm(name, location=""):
    """调用 GLM API 获取 MBTI"""
    prompt = f"""你是燕云十六声角色分析师。根据角色名称判断MBTI类型。

角色名称: {name}
所在地区: {location if location else "未知"}

请输出JSON格式(不要有其他内容):
{{"mbti": "四个字母如INTJ", "title": "两个字的角色外号"}}"""

    data = {
        "model": MODEL,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.8,
        "max_tokens": 100
    }

    req = urllib.request.Request(
        API_URL,
        data=json.dumps(data).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": "Bearer " + API_KEY
        },
        method="POST"
    )

    try:
        with urllib.request.urlopen(req, context=ctx, timeout=30) as resp:
            result = json.loads(resp.read().decode("utf-8"))
            content = result["choices"][0]["message"]["content"]
            # 提取 JSON
            match = re.search(r'\{[^}]+\}', content)
            if match:
                data = json.loads(match.group())
                mbti = data.get("mbti", "ISTJ")
                title = data.get("title", name[:2])
                # 验证 MBTI
                if mbti not in MBTI_TYPES:
                    mbti = random.choice(MBTI_TYPES)
                return mbti, title
            return "ISTJ", name[:2]
    except Exception as e:
        print(f"Error for {name}: {e}")
        return "ISTJ", name[:2]

def generate_code(name):
    """生成角色代码"""
    # 取姓名拼音首字母
    chars = []
    for c in name:
        if '\u4e00' <= c <= '\u9fff':
            # 简化的拼音映射
            pinyin_map = {
                '萧': 'X', '远': 'Y', '王': 'W', '修': 'X', '竹': 'Z',
                '祁': 'Q', '天': 'T', '元': 'Y', '冯': 'F', '诚': 'C',
                '何': 'H', '晓': 'X', '星': 'X', '金': 'J', '沙': 'S',
                '川': 'C', '陈': 'C', '七': 'Q', '皮': 'P', '影': 'Y',
                '幕': 'M', '起': 'Q', '蛇': 'S', '郎': 'L', '中': 'Z',
                '落': 'L', '伊': 'Y', '刀': 'D', '张': 'Z', '令': 'L',
                '郭': 'G', '奉': 'F', '楚': 'C', '见': 'J', '深': 'S',
                '唐': 'T', '木': 'M', '无': 'W', '艳': 'Y', '岳': 'Y',
                '娅': 'Y', '银': 'Y', '针': 'Z', '子': 'Z', '博': 'B',
                '田': 'T', '吴': 'W', '昭': 'Z', '君': 'J', '浮': 'F',
                '息': 'X', '明': 'M', '夏': 'X', '皇': 'H', '九': 'J',
                '天': 'T', '玄': 'X', '柳': 'L', '月': 'Y', '武': 'W',
                '疯': 'F', '刘': 'L', '云': 'Y', '晟': 'S'
            }
            chars.append(pinyin_map.get(c, c[0].upper() if c else ''))
    code = ''.join(chars[:4])
    if len(code) < 4:
        code = code + 'X' * (4 - len(code))
    return code[:4].upper()

def calculate_vector(mbti):
    """根据 MBTI 计算 vector"""
    vectors = {
        "E": {"expression": 3, "temperature": 2}, "I": {"expression": -2, "temperature": -1},
        "S": {"order": 2, "aura": -1}, "N": {"order": -2, "aura": 2},
        "T": {"judgement": 3, "temperature": 1}, "F": {"judgement": -3, "temperature": -1},
        "J": {"order": 2, "agency": 2}, "P": {"order": -2, "agency": -2}
    }
    vector = {"expression": 0, "temperature": 0, "judgement": 0, "order": 0, "agency": 0, "aura": 0}
    for char in mbti:
        if char in vectors:
            for k, v in vectors[char].items():
                vector[k] += v
    return vector

def main():
    """主函数"""
    # 读取角色列表
    with open("characters_final.json", "r", encoding="utf-8") as f:
        raw_chars = json.load(f)

    print(f"Total characters: {len(raw_chars)}")

    # 生成结果
    results = []
    start_idx = 0  # 从哪个索引开始（用于断点续传）

    for i, char in enumerate(raw_chars[start_idx:], start=start_idx):
        name = char["name"]
        url = char["url"]

        # 提取地区
        location = ""
        if "yysls/" in url:
            # 尝试从URL推断或留空
            pass

        print(f"[{i+1}/{len(raw_chars)}] Processing: {name}...", end=" ")

        # 调用 GLM
        mbti, title = call_glm(name, location)

        # 计算其他字段
        code = generate_code(name)
        archetype = ARCHETYPE_MAP.get(mbti, "shadow-strategist")
        vector = calculate_vector(mbti)

        result = {
            "id": name.lower().replace(" ", "-").replace("·", "-"),
            "name": name,
            "series": "燕云十六声",
            "matchCode": mbti,
            "code": code,
            "title": title,
            "archetypeId": archetype,
            "tags": [mbti, title, location] if location else [mbti, title],
            "note": f"角色ID: {name}",
            "vector": vector
        }
        results.append(result)

        print(f"-> {mbti} ({title})")

        # QPS 限制
        time.sleep(QPS_LIMIT)

    # 保存结果
    output_file = "src/data/characters.json"
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)

    print(f"\nDone! Generated {len(results)} characters")
    print(f"Saved to: {output_file}")

if __name__ == "__main__":
    main()
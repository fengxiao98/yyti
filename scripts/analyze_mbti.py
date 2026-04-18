# -*- coding: utf-8 -*-
import json
from collections import defaultdict

d = json.load(open("src/data/characters.json"))

print("【三、完整角色列表】")
print("=" * 70)

by_mbti = defaultdict(list)
for c in d:
    by_mbti[c["matchCode"]].append(c)

mbti_desc = {
    "INTJ": "建筑师 - 独立思考的战略家",
    "INTP": "逻辑学家 - 追求知识的分析者",
    "ENTJ": "指挥官 - 天生的领导者",
    "ENTP": "辩论家 - 创意的推动者",
    "INFJ": "提倡者 - 理想主义的引导者",
    "INFP": "调停者 - 浪漫的理想主义者",
    "ENFJ": "主人公 - 魅力非凡的领袖",
    "ENFP": "竞选者 - 热情的自由灵魂",
    "ISTJ": "物流师 - 可靠的责任承担者",
    "ISFJ": "守卫者 - 忠诚的守护者",
    "ESTJ": "总经理 - 组织的管理者",
    "ESFJ": "执政官 - 热心的照顾者",
    "ISTP": "鉴赏家 - 实用的冒险家",
    "ISFP": "探险家 - 灵活的艺术家",
    "ESTP": "企业家 - 活跃的行动派",
    "ESFP": "表演者 - 热情的社交者"
}

for mbti in sorted(by_mbti.keys(), key=lambda x: -len(by_mbti[x])):
    chars = by_mbti[mbti]
    desc = mbti_desc.get(mbti, "")
    print(f"\n{mbti} ({len(chars)}人) - {desc}")
    print("-" * 50)
    
    for c in sorted(chars, key=lambda x: x["name"]):
        name = c["name"]
        title = c.get("title", "")[:8]
        tags = c.get("tags", [])
        faction = "未知"
        for t in tags:
            if t not in ["历史人物", "NPC", "主线人物", "支线人物"]:
                faction = t[:6]
                break
        print(f"  {name:12} | {title:8} | {faction:6}")

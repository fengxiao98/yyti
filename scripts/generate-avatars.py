#!/usr/bin/env python3
"""为每种娱乐化标签生成蔬果卡通头像，使用智谱 CogView-3-Flash 模型"""

import requests
import json
import os
import time

API_KEY = os.environ.get("ZHIPU_API_KEY", "YOUR_API_KEY_HERE")
API_URL = "https://open.bigmodel.cn/api/paas/v4/images/generations"

# 娱乐化标签数据 - 优化 prompt 聚焦蔬果形象
FUNNY_LABELS = {
    'INTJ': {'name': '【冻伤的苦瓜】', 'emoji': '🥒', 'desc': '苦瓜, frozen frostbitten bitter melon, covered with frost crystals, cold expression, anime style, chibi, cute kawaii', 'subject': 'frostbitten bitter melon'},
    'ISTJ': {'name': '【晒干的冬瓜】', 'emoji': '🎃', 'desc': '晒干的冬瓜, dried winter melon, sun-dried wrinkled skin, serious stoic face, anime style, chibi, cute kawaii', 'subject': 'dried winter melon'},
    'INTP': {'name': '【塑料的假瓜】', 'emoji': '🎱', 'desc': '塑料假瓜, plastic fake watermelon, 8-ball pattern, emotionless robot face, anime style, chibi, cute kawaii', 'subject': 'plastic fake 8-ball watermelon'},
    'ISTP': {'name': '【带刺的黄瓜】', 'emoji': '🥒', 'desc': '带刺的黄瓜, prickly cucumber with spines, cool calm expression, anime style, chibi, cute kawaii', 'subject': 'prickly cucumber'},
    'INFP': {'name': '【起沙的西红柿】', 'emoji': '🍅', 'desc': '起沙的熟西红柿, ripe sandy tomatoes, soft gentle expression, dreamy eyes, anime style, chibi, cute kawaii', 'subject': 'sandy ripe tomatoes'},
    'ISFJ': {'name': '【熟透的水蜜桃】', 'emoji': '🍑', 'desc': '熟透的水蜜桃, overripe juicy peach, sweet gentle warm smile, blush cheeks, anime style, chibi, cute kawaii', 'subject': 'overripe juicy peach'},
    'ENFP': {'name': '【蹦迪的圣女果】', 'emoji': '🍅', 'desc': '蹦迪的圣女果, dancing cherry tomatoes, party hat, excited joyful expression, disco ball, anime style, chibi, cute kawaii', 'subject': 'dancing cherry tomatoes with party hat'},
    'ESFJ': {'name': '【切片的木瓜】', 'emoji': '🍈', 'desc': '切片木瓜, sliced papaya, friendly warm smile, welcoming expression, anime style, chibi, cute kawaii', 'subject': 'sliced papaya with friendly face'},
    'INFJ': {'name': '【发霉的老南瓜】', 'emoji': '🎃', 'desc': '发霉的老南瓜, moldy old pumpkin, mysterious wise expression, smoke mist effect, anime style, chibi, cute kawaii', 'subject': 'moldy mysterious old pumpkin'},
    'ISFP': {'name': '【没熟的羊角蜜】', 'emoji': '🍈', 'desc': '没熟的羊角蜜瓜, unripe snake melon, artistic aesthetic, peaceful expression, anime style, chibi, cute kawaii', 'subject': 'unripe snake melon'},
    'ESTJ': {'name': '【开封大西瓜】', 'emoji': '🍉', 'desc': '开封大西瓜, cut open watermelon, big powerful confident expression, king crown, anime style, chibi, cute kawaii', 'subject': 'cut open watermelon with crown'},
    'ENTJ': {'name': '【砸人的哈密瓜】', 'emoji': '🍈', 'desc': '砸人的哈密瓜, cantaloupe with angry fierce expression, throwing punch, battle ready, anime style, chibi, cute kawaii', 'subject': 'angry cantaloupe'},
    'ESTP': {'name': '【发飙的榴莲】', 'emoji': '🥝', 'desc': '发飙的榴莲, angry durian with spiky shell, explosive angry expression, flames, anime style, chibi, cute kawaii', 'subject': 'angry spiky durian'},
    'ENTP': {'name': '【变异的飞碟瓜】', 'emoji': '🛸', 'desc': '变异的飞碟瓜, mutant UFO-shaped squash, alien expression, sci-fi glow, tentacles, anime style, chibi, cute kawaii', 'subject': 'mutant UFO alien squash'},
}

def generate_avatar(mbti: str, label: dict, output_dir: str) -> str:
    """调用智谱 API 生成头像"""
    
    # 构建更聚焦蔬果的 prompt
    prompt = f"""A cute chibi kawaii anthropomorphic {label['subject']}, 
{label['desc']}, 
round cute body, big expressive anime eyes, 
pastel colors, white transparent background, 
clean flat illustration, high quality, centered composition"""
    
    print(f"\n🎨 生成 {mbti}: {label['name']}")
    print(f"   Subject: {label['subject']}")
    
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    
    data = {
        "model": "cogview-3-flash",
        "prompt": prompt,
        "image_size": "1024x1024",
        "response_format": "url"
    }
    
    try:
        response = requests.post(API_URL, headers=headers, json=data, timeout=120)
        response.raise_for_status()
        result = response.json()
        
        print(f"   ✅ API 响应成功")
        
        if 'data' in result and len(result['data']) > 0:
            image_url = result['data'][0].get('url', '')
            return image_url
        else:
            print(f"   ❌ 无图片数据: {result}")
            return None
            
    except requests.exceptions.Timeout:
        print(f"   ❌ 请求超时")
        return None
    except requests.exceptions.RequestException as e:
        print(f"   ❌ 请求失败: {e}")
        return None
    except json.JSONDecodeError as e:
        print(f"   ❌ JSON 解析失败: {e}")
        return None

def download_image(url: str, filepath: str) -> bool:
    """下载图片到本地"""
    try:
        response = requests.get(url, timeout=60)
        response.raise_for_status()
        with open(filepath, 'wb') as f:
            f.write(response.content)
        print(f"   📥 图片已保存: {filepath}")
        return True
    except Exception as e:
        print(f"   ❌ 下载失败: {e}")
        return False

def main():
    output_dir = os.path.join(os.path.dirname(__file__), '..', 'public', 'funny-avatars')
    os.makedirs(output_dir, exist_ok=True)
    
    results = {}
    
    for mbti, label in FUNNY_LABELS.items():
        print(f"\n{'='*60}")
        
        # 1. 调用 API 生成
        image_url = generate_avatar(mbti, label, output_dir)
        
        if image_url:
            # 2. 下载图片
            filepath = os.path.join(output_dir, f'{mbti}.png')
            if download_image(image_url, filepath):
                results[mbti] = {'url': image_url, 'local': filepath, 'success': True}
            else:
                results[mbti] = {'url': image_url, 'local': None, 'success': False}
        else:
            results[mbti] = {'success': False}
        
        # 避免 API 限流
        time.sleep(2)
    
    # 保存结果
    results_file = os.path.join(output_dir, 'results.json')
    with open(results_file, 'w', encoding='utf-8') as f:
        json.dump(results, f, ensure_ascii=False, indent=2)
    
    # 统计
    success_count = sum(1 for r in results.values() if r.get('success'))
    print(f"\n{'='*60}")
    print(f"📊 生成完成: {success_count}/{len(FUNNY_LABELS)} 成功")
    print(f"📁 结果保存至: {results_file}")

if __name__ == '__main__':
    main()

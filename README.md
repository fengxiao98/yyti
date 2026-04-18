# YYTI - 燕云十六声 MBTI 人格测试

<p align="center">
  <img src="public/favicon.svg" width="120" alt="YYTI Logo" />
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Version-0.1.0-blue.svg" />
  <img src="https://img.shields.io/badge/Framework-Vue3-green.svg" />
  <img src="https://img.shields.io/badge/License-MIT-orange.svg" />
</p>

---

## 📖 项目简介

YYTI (燕云十六声 Type Indicator) 是一款基于 SBTI 解构性娱乐玩法的 MBTI 人格测试游戏。项目灵感来源于 ARKTI (明日方舟MBTI)，专门针对游戏《燕云十六声》的人物角色进行人格分析和匹配。

### 🎯 核心功能

- **MBTI 人格测试**: 通过 12 道选择题测定用户的 MBTI 类型
- **角色匹配**: 根据测试结果匹配最符合用户性格的燕云角色
- **结果分享**: 生成精美的分享图片，方便社交传播
- **角色图鉴**: 浏览所有燕云角色及其 MBTI 类型

---

## 🏗️ 技术架构

```
yysls-mbti/
├── src/
│   ├── components/          # Vue 组件
│   │   ├── AppIcon.vue           # 应用图标
│   │   ├── ProgressBar.vue       # 进度条
│   │   ├── QuestionCard.vue      # 题目卡片
│   │   ├── ResultSummary.vue     # 结果摘要
│   │   ├── SharePoster.vue       # 分享海报
│   │   └── AdsenseSlot.vue       # 广告位
│   │
│   ├── composables/        # Vue 组合式函数
│   │   ├── useQuiz.ts            # 测试逻辑
│   │   └── useShare.ts           # 分享功能
│   │
│   ├── constants/           # 常量配置
│   │   ├── appConfig.ts          # 应用配置
│   │   └── quizSession.ts        # 测试会话配置
│   │
│   ├── data/               # 静态数据
│   │   ├── characters.json          # 角色数据
│   │   ├── characterVisuals.json     # 角色视觉配置
│   │   ├── characterProbabilities.json # 角色概率权重
│   │   ├── archetypes.json          # 原型定义
│   │   └── questions.json            # 测试题目
│   │
│   ├── i18n/               # 国际化
│   │   ├── content.ts            # 界面文本
│   │   ├── characters.ts         # 角色翻译
│   │   ├── messages.ts           # 消息文本
│   │   ├── types.ts              # 类型定义
│   │   └── index.ts              # 入口
│   │
│   ├── pages/              # 页面组件
│   │   ├── HomePage.vue          # 首页
│   │   ├── IntroPage.vue         # 测试说明
│   │   ├── QuizPage.vue          # 测试页面
│   │   ├── ResultPage.vue        # 结果页面
│   │   ├── CharactersPage.vue    # 角色图鉴
│   │   └── AboutPage.vue         # 关于页面
│   │
│   ├── router/             # 路由配置
│   ├── types/              # TypeScript 类型
│   ├── utils/              # 工具函数
│   │   ├── quizEngine.ts         # 测试引擎
│   │   ├── characterProbability.ts # 角色概率
│   │   ├── characterVisuals.ts   # 视觉工具
│   │   └── storage.ts            # 本地存储
│   │
│   ├── App.vue             # 根组件
│   ├── main.ts             # 入口文件
│   └── style.css           # 全局样式
│
├── scripts/                # 数据采集脚本
│   ├── scrape-characters.mjs    # 角色数据爬虫
│   ├── llm-generate-mbti.mjs    # LLM生成MBTI
│   └── download-assets.mjs       # 素材下载
│
├── public/                 # 静态资源
│   └── images/
│       ├── characters/          # 角色立绘
│       ├── background/          # 背景图
│       └── small_characters/    # 小人动画
│
├── package.json
├── vite.config.ts
├── tsconfig.json
└── index.html
```

---

## 🚀 快速开始

### 环境要求

- Node.js >= 18.0.0
- npm >= 9.0.0

### 安装依赖

```bash
npm install
```

### 开发模式

```bash
npm run dev
```

### 构建生产版本

```bash
npm run build
```

### 预览生产版本

```bash
npm run preview
```

---

## 📊 数据结构

### 角色数据 (characters.json)

```json
{
  "id": "zhangming",
  "name": "张明",
  "series": "燕云十六声",
  "matchCode": "INTJ",
  "code": "ZYMD",
  "title": "隐世侠客",
  "archetypeId": "shadow-strategist",
  "tags": ["独行侠", "智谋型", "避世"],
  "note": "张明是一个深藏不露的武林高手...",
  "vector": {
    "expression": 2,
    "temperature": -2,
    "judgement": 3,
    "order": 1,
    "agency": -1,
    "aura": 2
  }
}
```

### 六维向量系统

| 维度 | 含义 | 范围 | 说明 |
|------|------|------|------|
| expression | 表达力 | -9 ~ 9 | 内向 ↔ 外向 |
| temperature | 温度 | -9 ~ 9 | 冷峻 ↔ 热情 |
| judgement | 判断力 | -9 ~ 9 | 随性 ↔ 理性 |
| order | 秩序感 | -9 ~ 9 | 无序 ↔ 严谨 |
| agency | 主动性 | -9 ~ 9 | 被动 ↔ 主动 |
| aura | 气场 | -9 ~ 9 | 低调 ↔ 耀眼 |

### 原型系统 (archetypes.json)

| 原型ID | 名称 | 描述 |
|--------|------|------|
| luminous-lead | 引领者 | 高表达、高推进 |
| icebound-observer | 观察者 | 低表达、高判断 |
| oathbound-captain | 秩序引导者 | 高秩序、高推进 |
| trickster-orbit | 机变者 | 不按常规出牌 |
| moonlit-guardian | 月下守护 | 温柔而坚定 |
| shadow-strategist | 暗夜谋士 | 低调的策划者 |
| gentle-healer | 温柔治愈 | 共情能力强 |
| chaos-spark | 混沌火花 | 充满活力 |

---

## 🔧 脚本命令

### 数据采集

```bash
# 爬取角色数据
npm run scrape

# 使用LLM生成MBTI
npm run generate

# 下载角色素材
npm run assets
```

---

## 🎨 主题色彩

| 用途 | 颜色 | 说明 |
|------|------|------|
| 主色 | #8b4513 | 古铜棕色，武侠风格 |
| 辅助色 | #d4a574 | 暖沙色 |
| 强调色 | #c9a959 | 金色 |
| 背景色 | #1a1510 | 深褐色背景 |
| 文字色 | #f5f0e6 | 米白色文字 |

---

## 📝 许可证

MIT License

---

## 🙏 致谢

- 基于 [ACGTI](https://github.com/TianXingLemo/ACGTI) 框架开发
- 项目灵感来源于 SBTI 文化现象
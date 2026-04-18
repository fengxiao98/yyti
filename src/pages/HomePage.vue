<template>
  <div class="home">
    <section class="hero">
      <div class="container hero-inner">
        <h1 class="hero-title">燕云十六声 MBTI</h1>
        <p class="hero-subtitle">探索你在江湖中的性格类型<br>与《燕云十六声》的角色进行匹配</p>
        <div class="hero-actions">
          <RouterLink to="/quiz" class="hero-button">开始测试</RouterLink>
        </div>
      </div>
    </section>

    <section class="stats">
      <div class="container stat-grid">
        <div class="stat-item">
          <p class="stat-value">24</p>
          <p class="stat-label">测试题目</p>
        </div>
        <div class="stat-item">
          <p class="stat-value">132</p>
          <p class="stat-label">角色数据</p>
        </div>
        <div class="stat-item">
          <p class="stat-value">16</p>
          <p class="stat-label">性格类型</p>
        </div>
        <div class="stat-item">
          <p class="stat-value">8</p>
          <p class="stat-label">角色原型</p>
        </div>
      </div>
    </section>

    <section class="types-preview">
      <div class="container">
        <h2 class="section-title">性格类型预览</h2>
        <p class="section-subtitle">在《燕云十六声》的江湖中，你会是哪类人物？</p>
        <div class="types-grid">
          <RouterLink to="/characters" class="type-card">
            <span class="type-letter">INTJ</span>
            <span class="type-name">冰封观察者</span>
            <span class="type-count">72人</span>
          </RouterLink>
          <RouterLink to="/characters" class="type-card">
            <span class="type-letter">ISTJ</span>
            <span class="type-name">誓约统领</span>
            <span class="type-count">32人</span>
          </RouterLink>
          <RouterLink to="/characters" class="type-card">
            <span class="type-letter">INFP</span>
            <span class="type-name">温柔医者</span>
            <span class="type-count">14人</span>
          </RouterLink>
          <RouterLink to="/characters" class="type-card">
            <span class="type-letter">ENTJ</span>
            <span class="type-name">光耀领袖</span>
            <span class="type-count">5人</span>
          </RouterLink>
        </div>
      </div>
    </section>

    <section class="cta">
      <div class="container cta-inner">
        <h2>准备好探索你的江湖身份了吗？</h2>
        <RouterLink to="/quiz" class="hero-button">立即开始</RouterLink>
      </div>
    </section>
  </div>
</template>

<style scoped>
.home { background: url('https://www.yysls.cn/pc/gw/20250826111324/img/37_80dd914a.jpg') center/cover no-repeat fixed; color: var(--text); min-height: 100vh; }
.hero { position: relative; padding: 8rem 0 6rem; text-align: center; background: linear-gradient(180deg, rgba(13,13,13,0.85) 0%, rgba(13,13,13,0.95) 100%); }
.hero-inner { position: relative; z-index: 2; }
.hero-title { font-family: var(--display-font); font-size: clamp(2.5rem, 6vw, 4rem); font-weight: 700; color: var(--primary); margin: 0 0 1.5rem; text-shadow: 0 0 40px rgba(201,162,39,0.3); letter-spacing: 0.1em; }
.hero-subtitle { font-size: clamp(1rem, 2.5vw, 1.3rem); color: var(--text-muted); margin: 0 0 2.5rem; line-height: 1.8; }
.hero-actions { display: flex; gap: 16px; justify-content: center; flex-wrap: wrap; }
.hero-button { display: inline-flex; align-items: center; justify-content: center; min-height: 56px; min-width: 180px; padding: 0 2rem; border-radius: 999px; background: linear-gradient(135deg, var(--primary) 0%, #a88620 100%); color: #0d0d0d; font-family: var(--display-font); font-size: 1.1rem; font-weight: 700; text-decoration: none; box-shadow: 0 4px 20px rgba(201,162,39,0.3); transition: all 0.2s; }
.hero-button:hover { transform: translateY(-2px); box-shadow: 0 6px 25px rgba(201,162,39,0.4); background: linear-gradient(135deg, var(--primary-hover) 0%, var(--primary) 100%); }
.stats { padding: 4rem 0; background: var(--bg-soft); }
.container { max-width: 1080px; margin: 0 auto; padding: 0 20px; }
.stat-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 1rem; text-align: center; }
.stat-item { background: var(--panel); border: 1px solid var(--border); border-radius: var(--radius-xl); padding: 2rem 1rem; }
.stat-value { margin: 0; font-size: 2.5rem; font-weight: 700; color: var(--primary); }
.stat-label { margin: 0.5rem 0 0; font-size: 0.95rem; color: var(--text-muted); }
.types-preview { padding: 5rem 0; background: rgba(13,13,13,0.7); backdrop-filter: blur(4px); }
.section-title { font-family: var(--display-font); font-size: 2rem; color: var(--primary); margin: 0 0 0.75rem; text-align: center; text-shadow: 0 0 30px rgba(201,162,39,0.2); }
.section-subtitle { color: var(--text-muted); text-align: center; margin: 0 0 3rem; }
.types-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 1rem; }
.type-card { display: flex; flex-direction: column; align-items: center; padding: 2rem 1.5rem; background: var(--panel); border: 1px solid var(--border); border-radius: var(--radius-xl); text-decoration: none; transition: all 0.3s; }
.type-card:hover { border-color: var(--primary); box-shadow: 0 0 30px rgba(201,162,39,0.15); transform: translateY(-4px); }
.type-letter { font-family: var(--display-font); font-size: 2rem; font-weight: 700; color: var(--primary); }
.type-name { font-size: 1rem; color: var(--text); margin: 0.5rem 0; }
.type-count { font-size: 0.85rem; color: var(--text-muted); }
.cta { padding: 6rem 0; background: linear-gradient(180deg, var(--bg) 0%%, var(--bg-soft) 100%%); text-align: center; }
.cta-inner h2 { font-family: var(--display-font); font-size: 2rem; color: var(--text); margin: 0 0 2rem; }
@media (max-width: 768px) { .stat-grid { grid-template-columns: repeat(2, 1fr); } }
</style>

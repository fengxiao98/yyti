<script setup lang="ts">
</script>

<template>
  <div class="about-page-container">
    <div class="about-layout">
      <section class="intro-block">
        <h1 class="page-title">关于 YYTI</h1>
        <p class="lead">YYTI（燕云十六声 Type Indicator）是一个基于 MBTI 框架的娱乐测试游戏，针对游戏《燕云十六声》的角色进行人格分析和匹配。</p>
        <p class="lead">本测试纯属娱乐，测试结果仅供参考娱乐，不代表任何官方立场。</p>
      </section>

      <section class="split-grid">
        <article class="info-panel">
          <h2 class="panel-title">MBTI 简介</h2>
          <p class="panel-desc">MBTI（Myers-Briggs Type Indicator）是一种人格类型理论，将人的性格分为16种类型，通过四个维度来区分：</p>
          <ul class="simple-list">
            <li><strong>外向 (E)</strong> / 内向 (I)：精力来源</li>
            <li><strong>感觉 (S)</strong> / 直觉 (N)：信息获取</li>
            <li><strong>思考 (T)</strong> / 情感 (F)：决策方式</li>
            <li><strong>判断 (J)</strong> / 知觉 (P)：生活方式</li>
          </ul>
        </article>

        <article class="info-panel">
          <h2 class="panel-title">关于测试</h2>
          <p class="panel-desc">本测试共 24 道问题，涵盖四个维度。每道题根据您的选择计算性格倾向，最终匹配《燕云十六声》中的角色。</p>
          <p class="panel-desc">测试结果会显示您的 MBTI 类型，并推荐与您性格最契合的游戏角色。</p>
        </article>
      </section>

      <section class="credits-block">
        <p class="credits-text">数据来源：GameKee Wiki</p>
        <p class="credits-text">角色 MBTI 由 AI 生成，仅供娱乐参考</p>
      </section>
    </div>
  </div>
</template>

<style scoped>
.about-page-container { min-height: 100vh; background: url('https://www.yysls.cn/pc/gw/20250826111324/img/37_80dd914a.jpg') center/cover no-repeat fixed; padding: 100px 20px 60px; position: relative; }
.about-page-container::before { content: ''; position: fixed; inset: 0; background: rgba(13,13,13,0.75); z-index: 0; }
.about-layout { position: relative; z-index: 1; max-width: 900px; margin: 0 auto; }
.intro-block { text-align: center; margin-bottom: 60px; }
.page-title { font-family: var(--display-font); font-size: 2.5rem; color: var(--primary); margin: 0 0 20px; text-shadow: 0 0 30px rgba(201,162,39,0.3); }
.lead { font-size: 1.1rem; color: var(--text-muted); margin: 0 0 16px; line-height: 1.8; }
.split-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 24px; margin-bottom: 60px; }
.info-panel { background: var(--panel); border: 1px solid var(--border); border-radius: var(--radius-xl); padding: 28px; }
.panel-title { font-family: var(--display-font); font-size: 1.3rem; color: var(--primary); margin: 0 0 16px; }
.panel-desc { color: var(--text-muted); margin: 0 0 12px; line-height: 1.7; }
.simple-list { color: var(--text-muted); padding-left: 20px; line-height: 2; }
.simple-list strong { color: var(--text); }
.credits-block { text-align: center; padding: 40px 0; border-top: 1px solid var(--border); }
.credits-text { color: var(--text-light); font-size: 0.9rem; margin: 8px 0; }
</style>

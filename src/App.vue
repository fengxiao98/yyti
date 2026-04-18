<script setup lang="ts">
import { computed, ref, onMounted, onUnmounted, watch } from 'vue'
import { useRoute } from 'vue-router'

const route = useRoute()

const isLangOpen = ref(false)
const isNavOpen = ref(false)

const toggleNav = () => {
  isNavOpen.value = !isNavOpen.value
}

const handleResize = () => {
  if (window.innerWidth > 768) {
    isNavOpen.value = false
  }
}

const handleNavClick = (e: MouseEvent) => {
  const target = e.target as HTMLElement | null
  if (target?.closest('a')) {
    isNavOpen.value = false
    isLangOpen.value = false
  }
}

onMounted(() => {
  window.addEventListener('resize', handleResize)
})

onUnmounted(() => {
  window.removeEventListener('resize', handleResize)
})

watch(() => route.path, () => {
  isNavOpen.value = false
  isLangOpen.value = false
})

const showFooter = computed(() => route.path !== '/quiz')
const routeTransitionName = computed(() => (route.path === '/quiz' ? 'page-fade-static' : 'page-fade'))
</script>

<template>
  <div class="site-shell">
    <header class="site-header">
      <RouterLink class="brand-lockup" to="/">
        <div class="brand-logo" aria-hidden="true"></div>
        <span class="brand-name">YYTI</span>
      </RouterLink>

      <button
        class="mobile-nav-toggle"
        type="button"
        @click="toggleNav"
        :aria-expanded="isNavOpen"
        aria-label="导航菜单"
      >
        <svg v-if="!isNavOpen" viewBox="0 0 24 24" width="24" height="24" stroke="currentColor" stroke-width="2" fill="none" aria-hidden="true">
          <path d="M3 6h18M3 12h18M3 18h18" />
        </svg>
        <svg v-else viewBox="0 0 24 24" width="24" height="24" stroke="currentColor" stroke-width="2" fill="none" aria-hidden="true">
          <path d="M18 6L6 18M6 6l12 12" />
        </svg>
      </button>

      <nav class="site-nav" :class="{ 'is-open': isNavOpen }" @click="handleNavClick">
        <RouterLink to="/characters">角色</RouterLink>
        <RouterLink to="/about">关于</RouterLink>
        <RouterLink to="/quiz" class="nav-cta">开始测试</RouterLink>
      </nav>
    </header>

    <main class="site-main">
      <router-view v-slot="{ Component }">
          <transition :name="routeTransitionName" mode="out-in">
            <component :is="Component" />
          </transition>
        </router-view>
    </main>

    <footer v-if="showFooter" class="site-footer">
      <div class="footer-content">
        <div class="footer-section">
          <h3 class="footer-title">测试</h3>
          <RouterLink to="/quiz" class="footer-link">开始测试</RouterLink>
          <RouterLink to="/characters" class="footer-link">角色列表</RouterLink>
        </div>
        <div class="footer-section">
          <h3 class="footer-title">关于</h3>
          <RouterLink to="/about" class="footer-link">项目介绍</RouterLink>
        </div>
      </div>
      <div class="footer-bottom">
        <p class="footer-copyright">© 2026 YYTI - 燕云十六声 MBTI</p>
      </div>
    </footer>
  </div>
</template>

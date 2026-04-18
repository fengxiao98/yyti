<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useQuiz } from '../composables/useQuiz'
import ProgressBar from '../components/ProgressBar.vue'
import { t } from '../i18n/index'

const router = useRouter()
const { questions, state, answeredCount, isComplete, firstUnansweredIndex, selectOptionAt, finalizeQuiz, ensureData } = useQuiz()

onMounted(async () => {
  await ensureData()
})

// Parse A/B options from question text
function parseAB(text: string) {
  // Handle both real newlines and escaped \n
  const normalized = (text || '').replace(/\\n/g, '\n')
  const lines = normalized.split('\n')
  const parts: string[] = []
  for (const line of lines) {
    const trimmed = line.trim()
    if (/^[A-D]\./.test(trimmed)) {
      parts.push(trimmed)
    }
  }
  if (parts.length >= 2) {
    return {
      body: lines.filter(l => !/^[A-D]\./.test(l.trim())).join('\n').trim(),
      optionA: parts[0] ? parts[0].replace(/^[A-D]\.\s*/, '').trim() : '',
      optionB: parts[1] ? parts[1].replace(/^[A-D]\.\s*/, '').trim() : '',
      optionC: parts[2] ? parts[2].replace(/^[A-D]\.\s*/, '').trim() : '',
      optionD: parts[3] ? parts[3].replace(/^[A-D]\.\s*/, '').trim() : '',
    }
  }
  return { body: text, optionA: 'A选项', optionB: 'B选项' }
}

// Pre-compute parsed questions
const parsedQuestions = computed(() => {
  return questions.value.map(q => ({
    ...q,
    parsed: parseAB(q.text || ''),
  }))
})

const questionRefs = ref<(HTMLElement | null)[]>([])
const pendingUnansweredIndex = ref<number | null>(null)

function setQuestionRef(el: any, idx: number) {
  const target = el?.$el ?? el
  if (target) questionRefs.value[idx] = target as HTMLElement
}

function onSelectA(idx: number) {
  selectOptionAt(idx, 3) // A = strongly agree (+3)
}

function onSelectB(idx: number) {
  selectOptionAt(idx, -3) // B = strongly disagree (-3)
}

function onSelectC(idx: number) {
  selectOptionAt(idx, 1) // C = slightly agree (+1)
}

function onSelectD(idx: number) {
  selectOptionAt(idx, -1) // D = slightly disagree (-1)
}

function jumpToUnanswered(idx: number) {
  pendingUnansweredIndex.value = idx
  setTimeout(() => { pendingUnansweredIndex.value = null }, 1800)
  questionRefs.value[idx]?.scrollIntoView({ behavior: 'smooth', block: 'center' })
}

function submitQuiz() {
  if (!isComplete.value && firstUnansweredIndex.value >= 0) {
    jumpToUnanswered(firstUnansweredIndex.value)
    return
  }
  const result = finalizeQuiz()
  if (!result) return
  router.push({ name: 'result' })
}
</script>

<template>
  <div class="quiz-page">
    <ProgressBar :current="answeredCount" :total="questions.length" :answered="answeredCount" />

    <main class="quiz-main">
      <section class="quiz-intro">
        <h1>{{ t('quiz.heroTitle') }}</h1>
        <p>{{ t('quiz.noticeA', { count: questions.length }) }}</p>
      </section>

      <section class="question-list">
        <article
          v-for="(pq, idx) in parsedQuestions"
          :key="pq.id"
          class="question-block"
          :class="{ 'needs-answer': pendingUnansweredIndex === idx }"
          :ref="(el: any) => setQuestionRef(el, idx)"
        >
          <div class="question-meta" style="display: none;">
            <span class="question-dim">{{ (pq.dimension || 'E_I').replace('_', ' / ') }}</span>
            <span class="question-num">{{ idx + 1 }} / {{ questions.length }}</span>
          </div>
          <h2 class="question-text">{{ pq.parsed.body }}</h2>

          <div class="ab-choices">
            <button
              class="choice-btn"
              :class="{ selected: state.answers[idx] === 3 }"
              @click="onSelectA(idx)"
            >
              <span class="choice-letter" style="color: #c9a227 !important;">A</span>
              <span class="choice-text" style="color: #e8e0d5 !important;">{{ pq.parsed.optionA }}</span>
              <span class="choice-check" v-if="state.answers[idx] === 3">&#10003;</span>
            </button>
            <button
              class="choice-btn"
              :class="{ selected: state.answers[idx] === -3 }"
              @click="onSelectB(idx)"
            >
              <span class="choice-letter" style="color: #c9a227 !important;">B</span>
              <span class="choice-text" style="color: #e8e0d5 !important;">{{ pq.parsed.optionB }}</span>
              <span class="choice-check" v-if="state.answers[idx] === -3">&#10003;</span>
            </button>
            <button
              class="choice-btn"
              :class="{ selected: state.answers[idx] === 1 }"
              @click="onSelectC(idx)"
            >
              <span class="choice-letter" style="color: #c9a227 !important;">C</span>
              <span class="choice-text" style="color: #e8e0d5 !important;">{{ pq.parsed.optionC }}</span>
              <span class="choice-check" v-if="state.answers[idx] === 1">&#10003;</span>
            </button>
            <button
              class="choice-btn"
              :class="{ selected: state.answers[idx] === -1 }"
              @click="onSelectD(idx)"
            >
              <span class="choice-letter" style="color: #c9a227 !important;">D</span>
              <span class="choice-text" style="color: #e8e0d5 !important;">{{ pq.parsed.optionD }}</span>
              <span class="choice-check" v-if="state.answers[idx] === -1">&#10003;</span>
            </button>
          </div>
        </article>
      </section>

      <div class="submit-bar">
        <p class="submit-hint">{{ answeredCount }} / {{ questions.length }} 题已答</p>
        <button class="submit-btn" @click="submitQuiz">{{ t('quiz.submit') }}</button>
      </div>
    </main>
  </div>
</template>

<style scoped>
.quiz-page { min-height: 100vh; background: url('https://www.yysls.cn/pc/gw/20250826111324/img/37_80dd914a.jpg') center/cover no-repeat fixed; color: var(--text); position: relative; }
.quiz-page::before { content: ''; position: fixed; inset: 0; background: rgba(13,13,13,0.75); z-index: 0; }
.quiz-main { max-width: 760px; margin: 0 auto; padding: 34px 16px 80px; position: relative; z-index: 1; }
.quiz-intro { text-align: center; margin-bottom: 36px; }
.quiz-intro h1 { font-size: clamp(26px, 5vw, 40px); color: #c9a227; margin: 0 0 10px; font-family: var(--display-font); text-shadow: 0 0 20px rgba(201,162,39,0.3); }
.quiz-intro p { font-size: 15px; color: #a89f94; margin: 0; }
.question-list { display: flex; flex-direction: column; gap: 16px; }
.question-block { background: var(--panel); border: 1px solid var(--border); border-radius: 16px; padding: 24px 20px; scroll-margin-top: 80px; }
.question-block.needs-answer { animation: pulse-glow 1.8s ease; }
@keyframes pulse-glow { 0%,100%{box-shadow:none} 50%{box-shadow:0 0 0 2px var(--primary)} }
.question-meta { display: flex; justify-content: space-between; margin-bottom: 12px; }
.question-dim { font-size: 11px; color: var(--primary); font-weight: 600; letter-spacing: 0.05em; text-transform: uppercase; }
.question-num { font-size: 11px; color: var(--text-light); }
.question-text { font-size: 15px; color: var(--text); line-height: 1.8; margin: 0 0 20px; white-space: pre-line; }
.ab-choices { display: grid; grid-template-columns: repeat(2, 1fr); gap: 10px; }
.choice-btn { display: flex; align-items: center; gap: 8px; padding: 12px 14px; background: #333; border: 2px solid #555; border-radius: 10px; cursor: pointer; transition: all 0.2s; text-align: left; position: relative; color: #e8e0d5 !important; font-size: 13px; line-height: 1.5; }
.choice-btn:hover { border-color: #c9a227; background: #3a3a3a; box-shadow: 0 0 12px rgba(201,162,39,0.2); }
.choice-btn.selected { border-color: #c9a227; background: rgba(201,162,39,0.25); }
.choice-letter { font-size: 18px; font-weight: 700; color: #c9a227 !important; min-width: 24px; }
.choice-text { flex: 1; color: #e8e0d5 !important; display: block; }
.choice-check { font-size: 20px; color: var(--primary); position: absolute; right: 12px; top: 50%; transform: translateY(-50%); }
.submit-bar { display: flex; align-items: center; justify-content: space-between; margin-top: 28px; padding: 18px 20px; background: #1e1e1e; border: 1px solid #555; border-radius: 12px; }
.submit-hint { font-size: 14px; color: #a89f94; margin: 0; }
.submit-btn { background: linear-gradient(135deg, #c9a227 0%, #a88620 100%); color: #0d0d0d; border: none; border-radius: 8px; padding: 12px 28px; font-size: 15px; font-weight: 700; cursor: pointer; transition: all 0.2s; box-shadow: 0 4px 12px rgba(201,162,39,0.3); }
.submit-btn:hover { background: linear-gradient(135deg, #dbb42f 0%, #c9a227 100%); transform: translateY(-2px); box-shadow: 0 6px 16px rgba(201,162,39,0.4); }

@media (max-width: 520px) {
  .ab-choices { grid-template-columns: 1fr; }
}
</style>

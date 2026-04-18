<template>
  <section class="question-card">
    <div class="question-content">
      <h1 class="question-title">{{ question.text ?? question.prompt ?? '（题干缺失）' }}</h1>
    </div>

    <div class="options-grid">
      <button
        v-for="(option, index) in question.options"
        :key="option.id"
        type="button"
        class="option-button"
        :class="[
          'option-' + index,
          { 'selected': selectedIndex === index }
        ]"
        @click="$emit('select', index)"
      >
        <span class="option-circle"></span>
        <span class="option-label">{{ option.label }}</span>
      </button>
    </div>
  </section>
</template>

<script setup lang="ts">
import type { Question } from '../types/quiz'

defineProps<{
  question: Question
  selectedIndex: number
}>()

defineEmits<{
  select: [index: number]
}>()
</script>

<style scoped>
.question-card {
  background: var(--panel);
  border: 1px solid var(--border);
  border-radius: var(--radius-xl);
  box-shadow: var(--shadow-md);
  padding: 48px 40px;
  margin-bottom: 32px;
}

.question-content {
  text-align: center;
  margin-bottom: 48px;
}

.question-title {
  font-size: 28px;
  font-weight: 600;
  color: var(--text);
  line-height: 1.5;
  margin: 0;
  font-family: var(--body-font);
  white-space: pre-line;
}

.options-grid {
  display: grid;
  gap: 20px;
}

.option-button {
  display: flex;
  align-items: center;
  gap: 24px;
  padding: 20px 28px;
  border: 2px solid var(--border);
  border-radius: var(--radius-lg);
  background: var(--bg-soft);
  cursor: pointer;
  transition: all 0.2s ease;
  text-align: left;
  width: 100%;
  user-select: none;
  -webkit-user-select: none;
  -webkit-user-drag: none;
  -webkit-touch-callout: none;
  touch-action: pan-y;
}

.option-button.selected {
  border-color: var(--primary);
  background: var(--panel-strong);
  box-shadow: 0 0 20px rgba(201, 162, 39, 0.2);
  transform: scale(1.02);
}

.option-button:active {
  transform: scale(0.98);
}

.option-circle {
  flex-shrink: 0;
  border-radius: 50%;
  border: 3px solid currentColor;
  transition: all 0.2s ease;
}

/* Option A: 金色边框 */
.option-0 {
  color: var(--primary);
}
.option-0 .option-circle {
  width: 52px;
  height: 52px;
}
.option-0:hover,
.option-0.selected {
  border-color: var(--primary);
}
.option-0:hover .option-circle,
.option-0.selected .option-circle {
  background: var(--primary);
}

/* Option B: 橙色边框 */
.option-1 {
  color: #c9a227;
}
.option-1 .option-circle {
  width: 40px;
  height: 40px;
  margin: 0 6px;
}
.option-1:hover,
.option-1.selected {
  border-color: #c9a227;
}
.option-1:hover .option-circle,
.option-1.selected .option-circle {
  background: #c9a227;
}

.option-label {
  font-size: 18px;
  font-weight: 500;
  color: var(--text);
  flex: 1;
}

@media (hover: hover) {
  .option-button:hover {
    background: var(--panel);
    border-color: var(--primary);
    transform: translateY(-2px);
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.3);
  }
}

@media (max-width: 768px) {
  .question-card {
    padding: 32px 24px;
  }

  .question-title {
    font-size: 22px;
  }

  .option-button {
    padding: 16px 20px;
    gap: 16px;
  }

  .option-0 .option-circle,
  .option-1 .option-circle {
    width: 44px;
    height: 44px;
  }

  .option-label {
    font-size: 16px;
  }
}
</style>

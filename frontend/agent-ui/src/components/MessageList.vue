<script setup>
import { ref } from 'vue'
import MessageItem from './MessageItem.vue'
import ThinkingIndicator from './ThinkingIndicator.vue'

defineProps({
  messages: { type: Array, default: () => [] },
  loading: { type: Boolean, default: false },
})

const scrollEl = ref(null)
function scrollToBottom() {
  if (scrollEl.value) scrollEl.value.scrollTop = scrollEl.value.scrollHeight
}
defineExpose({ scrollToBottom })
</script>

<template>
  <div class="list" ref="scrollEl">
    <div class="inner">
      <MessageItem v-for="(m, i) in messages" :key="i" :message="m" />
      <ThinkingIndicator v-if="loading" />
    </div>
  </div>
</template>

<style scoped>
.list {
  flex: 1; overflow-y: auto;
  scrollbar-width: thin; scrollbar-color: var(--border) transparent;
}
.list::-webkit-scrollbar { width: 7px; }
.list::-webkit-scrollbar-thumb { background: var(--border); border-radius: 10px; }
.inner {
  display: flex; flex-direction: column; gap: 20px;
  padding: 24px 20px;
}
</style>
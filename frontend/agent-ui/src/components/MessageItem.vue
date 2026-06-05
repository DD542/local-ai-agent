<script setup>
defineProps({
  message: { type: Object, required: true },
})
</script>

<template>
  <div class="msg" :class="message.role">
    <div v-if="message.role === 'agent'" class="agent-mark">
      <svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor">
        <path d="M12 2l1.9 6.5L20 10l-6.1 1.5L12 18l-1.9-6.5L4 10l6.1-1.5z" />
      </svg>
    </div>

    <div class="content">
      <div class="bubble">{{ message.content }}</div>

      <div v-if="message.tools && message.tools.length" class="tools">
        <span
          v-for="(t, ti) in message.tools"
          :key="ti"
          class="tool"
          :style="{ animationDelay: ti * 0.07 + 's' }"
        >
          <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor"
               stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
            <polyline points="4 17 10 11 4 5" />
            <line x1="12" y1="19" x2="20" y2="19" />
          </svg>
          {{ t }}
        </span>
      </div>
    </div>
  </div>
</template>

<style scoped>
.msg {
  display: flex; gap: 11px;
  animation: slide 0.4s cubic-bezier(0.22, 1, 0.36, 1);
}
.msg.user { flex-direction: row-reverse; }
.agent-mark {
  width: 28px; height: 28px; border-radius: 8px; flex-shrink: 0;
  background: var(--accent-soft); color: var(--accent);
  display: flex; align-items: center; justify-content: center;
  margin-top: 2px;
}
.content {
  display: flex; flex-direction: column; gap: 9px;
  max-width: 78%;
}
.msg.user .content { align-items: flex-end; }
.bubble {
  padding: 12px 15px; border-radius: var(--radius);
  font-size: 14.5px; line-height: 1.6;
  white-space: pre-wrap; word-wrap: break-word;
}
.msg.agent .bubble {
  background: var(--bg); border: 1px solid var(--border);
  border-top-left-radius: 4px; box-shadow: var(--shadow-sm);
}
.msg.user .bubble {
  background: var(--accent); color: #fff;
  border-top-right-radius: 4px;
}
.tools { display: flex; flex-wrap: wrap; gap: 6px; }
.tool {
  display: inline-flex; align-items: center; gap: 5px;
  font-family: var(--mono); font-size: 11.5px;
  padding: 4px 9px; border-radius: 7px;
  background: var(--bg-subtle); border: 1px solid var(--border);
  color: var(--text-secondary);
  animation: pop 0.3s ease backwards;
}
@keyframes slide {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}
@keyframes pop {
  from { opacity: 0; transform: scale(0.92); }
  to { opacity: 1; transform: scale(1); }
}
</style>
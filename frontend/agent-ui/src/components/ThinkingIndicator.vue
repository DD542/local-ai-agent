<template>
  <div class="thinking">
    <div class="agent-mark">
      <svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor">
        <path d="M12 2l1.9 6.5L20 10l-6.1 1.5L12 18l-1.9-6.5L4 10l6.1-1.5z" />
      </svg>
    </div>
    <div class="bubble">
      <span class="label">Réflexion</span>
      <span class="dots"><i></i><i></i><i></i></span>
    </div>
  </div>
</template>

<style scoped>
.thinking { display: flex; gap: 11px; animation: slide 0.35s ease; }
.agent-mark {
  width: 28px; height: 28px; border-radius: 8px; flex-shrink: 0;
  background: var(--accent-soft); color: var(--accent);
  display: flex; align-items: center; justify-content: center; margin-top: 2px;
}
.bubble {
  display: flex; align-items: center; gap: 9px;
  padding: 12px 15px; border-radius: var(--radius);
  border-top-left-radius: 4px;
  background: var(--bg); border: 1px solid var(--border);
  box-shadow: var(--shadow-sm);
}
.label { font-size: 13.5px; color: var(--text-secondary); }
.dots { display: flex; gap: 4px; }
.dots i {
  width: 6px; height: 6px; border-radius: 50%; display: block;
  background: var(--accent); opacity: 0.4;
  animation: blink 1.3s ease-in-out infinite;
}
.dots i:nth-child(2) { animation-delay: 0.18s; }
.dots i:nth-child(3) { animation-delay: 0.36s; }
@keyframes blink {
  0%, 60%, 100% { opacity: 0.3; transform: translateY(0); }
  30% { opacity: 1; transform: translateY(-3px); }
}
@keyframes slide {
  from { opacity: 0; transform: translateY(8px); }
  to { opacity: 1; transform: translateY(0); }
}
</style>
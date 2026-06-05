<script setup>
defineEmits(['reset'])
</script>

<template>
  <header class="header">
    <div class="brand">
      <div class="mark">
        <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor">
          <path d="M12 2l1.9 6.5L20 10l-6.1 1.5L12 18l-1.9-6.5L4 10l6.1-1.5z" />
        </svg>
      </div>
      <div class="brand-text">
        <h1>Agent Local</h1>
        <p>Assistant IA autonome</p>
      </div>
    </div>

    <div class="actions">
      <div class="status">
        <span class="status-dot"></span>
        <span class="status-label">Local · hors-ligne</span>
      </div>
      <button class="icon-btn" @click="$emit('reset')" aria-label="Nouvelle conversation" title="Nouvelle conversation">
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor"
             stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
          <path d="M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8" />
          <path d="M3 3v5h5" />
        </svg>
      </button>
    </div>
  </header>
</template>

<style scoped>
.header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 16px 20px;
  border-bottom: 1px solid var(--border);
  flex-shrink: 0;
}
.brand { display: flex; align-items: center; gap: 11px; }
.mark {
  width: 34px; height: 34px; border-radius: 9px;
  background: var(--accent); color: #fff;
  display: flex; align-items: center; justify-content: center;
  box-shadow: var(--shadow-sm);
}
.brand-text h1 { font-size: 15px; font-weight: 600; letter-spacing: -0.2px; }
.brand-text p { font-size: 12px; color: var(--text-secondary); margin-top: -1px; }
.actions { display: flex; align-items: center; gap: 10px; }
.status {
  display: flex; align-items: center; gap: 7px;
  padding: 6px 11px; border: 1px solid var(--border);
  border-radius: 100px; background: var(--bg-subtle);
}
.status-dot {
  width: 7px; height: 7px; border-radius: 50%;
  background: var(--green); position: relative;
}
.status-dot::after {
  content: ''; position: absolute; inset: -3px; border-radius: 50%;
  border: 1px solid var(--green); opacity: 0.4;
  animation: ring 2.4s ease-out infinite;
}
@keyframes ring {
  0% { transform: scale(0.6); opacity: 0.5; }
  100% { transform: scale(1.8); opacity: 0; }
}
.status-label {
  font-family: var(--mono); font-size: 11px;
  color: var(--text-secondary); letter-spacing: -0.2px;
}
.icon-btn {
  width: 34px; height: 34px; border-radius: 9px;
  border: 1px solid var(--border); background: var(--bg);
  color: var(--text-secondary); cursor: pointer;
  display: flex; align-items: center; justify-content: center;
  transition: all 0.18s ease;
}
.icon-btn:hover { background: var(--bg-subtle); color: var(--text); border-color: var(--border-strong); }
.icon-btn:active { transform: scale(0.94); }
@media (max-width: 520px) { .status-label { display: none; } }
</style>
<script setup>
defineEmits(['suggest'])

const suggestions = [
  'Quelle heure est-il ?',
  'Combien font 2547 × 89 ?',
  'Note : appeler le recruteur jeudi',
  'Quelles sont mes notes ?',
]
</script>

<template>
  <div class="welcome">
    <div class="hero-mark">
      <svg width="26" height="26" viewBox="0 0 24 24" fill="currentColor">
        <path d="M12 2l1.9 6.5L20 10l-6.1 1.5L12 18l-1.9-6.5L4 10l6.1-1.5z" />
      </svg>
    </div>
    <h2>Comment puis-je t'aider ?</h2>
    <p>Je raisonne, j'utilise des outils et je retiens tes notes — sans jamais envoyer la moindre donnée sur internet.</p>
    <div class="suggestions">
      <button v-for="s in suggestions" :key="s" class="chip" @click="$emit('suggest', s)">
        {{ s }}
      </button>
    </div>
  </div>
</template>

<style scoped>
.welcome {
  flex: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  text-align: center;
  padding: 24px;
  gap: 18px;
  animation: fade 0.5s ease;
}
.hero-mark {
  width: 56px; height: 56px; border-radius: 15px;
  background: var(--accent-soft); color: var(--accent);
  display: flex; align-items: center; justify-content: center;
  margin-bottom: 4px;
}
.welcome h2 { font-size: 24px; font-weight: 600; letter-spacing: -0.4px; }
.welcome p {
  color: var(--text-secondary); font-size: 14.5px;
  max-width: 420px; line-height: 1.6;
}
.suggestions {
  display: flex; flex-wrap: wrap; gap: 9px;
  justify-content: center; max-width: 540px; margin-top: 8px;
}
.chip {
  font-family: var(--font); font-size: 13.5px;
  padding: 9px 15px; border-radius: 100px;
  border: 1px solid var(--border); background: var(--bg);
  color: var(--text); cursor: pointer; transition: all 0.18s ease;
}
.chip:hover {
  border-color: var(--accent); color: var(--accent);
  background: var(--accent-soft); transform: translateY(-1px);
}
@keyframes fade { from { opacity: 0; } to { opacity: 1; } }
</style>
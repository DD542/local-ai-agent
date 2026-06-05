<script setup>
import { ref, nextTick } from 'vue'
import AppHeader from './components/AppHeader.vue'
import WelcomeScreen from './components/WelcomeScreen.vue'
import MessageList from './components/MessageList.vue'
import ChatComposer from './components/ChatComposer.vue'
import { envoyerMessage, obtenirAudio, reinitialiser } from './api.js'

const messages = ref([])
const loading = ref(false)
const error = ref('')
const listRef = ref(null)
const composerRef = ref(null)

let chatController = null
let speakController = null
let currentAudio = null

async function scrollDown() {
  await nextTick()
  listRef.value?.scrollToBottom()
}

function stopAudio() {
  if (currentAudio) {
    currentAudio.pause()
    currentAudio.src = ''
    currentAudio = null
  }
}

async function jouerVoix(texte) {
  try {
    speakController = new AbortController()
    const blob = await obtenirAudio(texte, speakController.signal)
    stopAudio()
    currentAudio = new Audio(URL.createObjectURL(blob))
    currentAudio.play().catch(() => {})
  } catch (e) {
    // synthèse interrompue ou échouée : on ignore, le texte reste affiché
  }
}

async function handleSend(texte, voice = false) {
  const question = (texte || '').trim()
  if (!question || loading.value) return

  error.value = ''
  messages.value.push({ role: 'user', content: question })
  loading.value = true
  scrollDown()

  try {
    chatController = new AbortController()
    const data = await envoyerMessage(question, chatController.signal)
    messages.value.push({
      role: 'agent',
      content: data.reponse,
      tools: data.outils || [],
    })
    scrollDown()
    // Si l'entrée venait de la voix, on répond aussi à voix haute
    if (voice && data.reponse) {
      jouerVoix(data.reponse)
    }
  } catch (e) {
    if (e.name !== 'AbortError') {
      error.value = "Impossible de joindre l'agent. Vérifie que l'API tourne (python api.py)."
    }
  } finally {
    loading.value = false
    scrollDown()
  }
}

function handleVoiceError() {
  error.value = "La transcription a échoué. Réessaie en parlant clairement."
}

async function handleReset() {
  // Arrêt total : requêtes, audio, enregistrement
  if (chatController) chatController.abort()
  if (speakController) speakController.abort()
  stopAudio()
  composerRef.value?.cancel()

  try { await reinitialiser() } catch (e) {}
  messages.value = []
  error.value = ''
  loading.value = false
}
</script>

<template>
  <div class="app">
    <AppHeader @reset="handleReset" />
    <main class="main">
      <WelcomeScreen v-if="messages.length === 0" @suggest="handleSend" />
      <MessageList v-else ref="listRef" :messages="messages" :loading="loading" />
    </main>
    <ChatComposer
      ref="composerRef"
      :loading="loading"
      :error="error"
      @send="handleSend"
      @voiceerror="handleVoiceError"
    />
  </div>
</template>

<style scoped>
.app {
  height: 100%;
  display: flex;
  flex-direction: column;
  max-width: 860px;
  margin: 0 auto;
  background: var(--bg);
  border-left: 1px solid var(--border);
  border-right: 1px solid var(--border);
}
.main {
  flex: 1;
  overflow: hidden;
  display: flex;
  flex-direction: column;
}
@media (max-width: 860px) {
  .app { border: none; }
}
</style>
<script setup>
import { ref } from 'vue'
import { transcrireAudio } from '../api.js'

defineProps({
  loading: { type: Boolean, default: false },
  error: { type: String, default: '' },
})
const emit = defineEmits(['send', 'voiceerror'])

const draft = ref('')
const recording = ref(false)
const transcribing = ref(false)

let mediaRecorder = null
let chunks = []
let stream = null
let transcribeController = null

function submit() {
  const t = draft.value.trim()
  if (!t) return
  emit('send', t, false)
  draft.value = ''
}

// --- Conversion audio dans le navigateur (webm -> WAV 16 kHz mono) ---
function resample(input, fromRate, toRate) {
  if (fromRate === toRate) return input
  const ratio = fromRate / toRate
  const newLen = Math.round(input.length / ratio)
  const out = new Float32Array(newLen)
  for (let i = 0; i < newLen; i++) {
    const idx = i * ratio
    const i0 = Math.floor(idx)
    const i1 = Math.min(i0 + 1, input.length - 1)
    const frac = idx - i0
    out[i] = input[i0] * (1 - frac) + input[i1] * frac
  }
  return out
}

function encoderWav(samples, sampleRate) {
  const buffer = new ArrayBuffer(44 + samples.length * 2)
  const view = new DataView(buffer)
  const w = (off, str) => { for (let i = 0; i < str.length; i++) view.setUint8(off + i, str.charCodeAt(i)) }
  w(0, 'RIFF')
  view.setUint32(4, 36 + samples.length * 2, true)
  w(8, 'WAVE'); w(12, 'fmt ')
  view.setUint32(16, 16, true)
  view.setUint16(20, 1, true)
  view.setUint16(22, 1, true)
  view.setUint32(24, sampleRate, true)
  view.setUint32(28, sampleRate * 2, true)
  view.setUint16(32, 2, true)
  view.setUint16(34, 16, true)
  w(36, 'data')
  view.setUint32(40, samples.length * 2, true)
  let off = 44
  for (let i = 0; i < samples.length; i++) {
    const s = Math.max(-1, Math.min(1, samples[i]))
    view.setInt16(off, s < 0 ? s * 0x8000 : s * 0x7fff, true)
    off += 2
  }
  return new Blob([view], { type: 'audio/wav' })
}

async function blobVersWav(blob) {
  const arrayBuf = await blob.arrayBuffer()
  const ctx = new AudioContext()
  const audioBuffer = await ctx.decodeAudioData(arrayBuf)
  const mono = audioBuffer.getChannelData(0)
  const reduit = resample(mono, audioBuffer.sampleRate, 16000)
  ctx.close()
  return encoderWav(reduit, 16000)
}

async function toggleMic() {
  if (recording.value) {
    mediaRecorder.stop()
    recording.value = false
    return
  }
  try {
    stream = await navigator.mediaDevices.getUserMedia({ audio: true })
    mediaRecorder = new MediaRecorder(stream)
    chunks = []

    mediaRecorder.ondataavailable = (e) => chunks.push(e.data)
    mediaRecorder.onstop = async () => {
      if (stream) { stream.getTracks().forEach((t) => t.stop()); stream = null }
      if (chunks.length === 0) return
      transcribing.value = true
      try {
        const wav = await blobVersWav(new Blob(chunks, { type: 'audio/webm' }))
        transcribeController = new AbortController()
        const data = await transcrireAudio(wav, transcribeController.signal)
        const texte = (data.texte || '').trim()
        if (texte) {
          emit('send', texte, true)   // true = entrée vocale -> réponse parlée
        } else {
          emit('voiceerror')
        }
      } catch (e) {
        if (e.name !== 'AbortError') emit('voiceerror')
      } finally {
        transcribing.value = false
      }
    }

    mediaRecorder.start()
    recording.value = true
  } catch (e) {
    alert("Micro inaccessible. Autorise l'accès au microphone dans le navigateur.")
  }
}

// Annulation totale, appelée par le bouton actualiser
function cancel() {
  try { if (mediaRecorder && recording.value) mediaRecorder.stop() } catch (e) {}
  if (stream) { stream.getTracks().forEach((t) => t.stop()); stream = null }
  if (transcribeController) transcribeController.abort()
  recording.value = false
  transcribing.value = false
  draft.value = ''
}
defineExpose({ cancel })
</script>

<template>
  <div class="composer">
    <div v-if="error" class="error">
      <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor"
           stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
        <circle cx="12" cy="12" r="10" /><line x1="12" y1="8" x2="12" y2="12" /><line x1="12" y1="16" x2="12.01" y2="16" />
      </svg>
      {{ error }}
    </div>

    <div class="bar" :class="{ recording: recording }">
      <input
        v-model="draft"
        @keyup.enter="submit"
        :disabled="loading || transcribing"
        type="text"
        :placeholder="transcribing ? 'Transcription en cours...' : (recording ? 'Enregistrement... reclique pour arrêter' : 'Écris ou parle...')"
      />
      <button
        class="mic"
        :class="{ active: recording }"
        @click="toggleMic"
        :disabled="loading || transcribing"
        :title="recording ? 'Arrêter' : 'Parler'"
        aria-label="Saisie vocale"
      >
        <svg v-if="!recording" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor"
             stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
          <rect x="9" y="2" width="6" height="12" rx="3" />
          <path d="M5 10a7 7 0 0 0 14 0" /><line x1="12" y1="19" x2="12" y2="22" />
        </svg>
        <span v-else class="rec-dot"></span>
      </button>
      <button class="send" @click="submit" :disabled="loading || transcribing || !draft.trim()" aria-label="Envoyer">
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor"
             stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
          <path d="M12 19V5" /><path d="m5 12 7-7 7 7" />
        </svg>
      </button>
    </div>
    <p class="hint">Propulsé par Ollama · tout s'exécute sur ta machine</p>
  </div>
</template>

<style scoped>
.composer { flex-shrink: 0; padding: 14px 20px 18px; border-top: 1px solid var(--border); }
.error {
  display: flex; align-items: center; gap: 8px;
  background: var(--danger-soft); border: 1px solid #fecaca;
  color: var(--danger); padding: 10px 13px; border-radius: var(--radius-sm);
  font-size: 13px; margin-bottom: 11px;
}
.bar {
  display: flex; align-items: center; gap: 8px;
  border: 1px solid var(--border); border-radius: 14px;
  padding: 7px 7px 7px 15px; background: var(--bg);
  transition: border-color 0.18s, box-shadow 0.18s;
}
.bar:focus-within { border-color: var(--accent); box-shadow: 0 0 0 3px var(--accent-soft); }
.bar.recording { border-color: var(--danger); box-shadow: 0 0 0 3px var(--danger-soft); }
.bar input {
  flex: 1; border: none; outline: none; background: none;
  font-family: var(--font); font-size: 15px; color: var(--text);
}
.bar input::placeholder { color: var(--text-tertiary); }
.mic, .send {
  width: 38px; height: 38px; border-radius: 10px; flex-shrink: 0;
  display: flex; align-items: center; justify-content: center;
  cursor: pointer; border: none; transition: all 0.18s ease;
}
.mic { background: var(--bg-subtle); color: var(--text-secondary); }
.mic:hover:not(:disabled) { background: var(--accent-soft); color: var(--accent); }
.mic:disabled { opacity: 0.4; cursor: not-allowed; }
.mic.active { background: var(--danger); color: #fff; }
.rec-dot {
  width: 11px; height: 11px; border-radius: 50%; background: #fff;
  animation: pulse 1.1s ease-in-out infinite;
}
@keyframes pulse {
  0%, 100% { opacity: 1; transform: scale(1); }
  50% { opacity: 0.5; transform: scale(0.8); }
}
.send { background: var(--accent); color: #fff; }
.send:hover:not(:disabled) { background: var(--accent-hover); }
.send:active:not(:disabled) { transform: scale(0.94); }
.send:disabled { opacity: 0.4; cursor: not-allowed; }
.hint { text-align: center; font-size: 11.5px; color: var(--text-tertiary); margin-top: 10px; }
</style>
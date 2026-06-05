const BASE = 'http://localhost:5000'

export async function envoyerMessage(message, signal) {
  const res = await fetch(`${BASE}/chat`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ message }),
    signal,
  })
  if (!res.ok) throw new Error('Réponse invalide du serveur')
  return res.json()
}

export async function transcrireAudio(blob, signal) {
  const form = new FormData()
  form.append('audio', blob, 'audio.wav')
  const res = await fetch(`${BASE}/transcribe`, {
    method: 'POST',
    body: form,
    signal,
  })
  if (!res.ok) throw new Error('Transcription échouée')
  return res.json()
}

export async function obtenirAudio(texte, signal) {
  const res = await fetch(`${BASE}/speak`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ texte }),
    signal,
  })
  if (!res.ok) throw new Error('Synthèse échouée')
  return res.blob()
}

export async function reinitialiser() {
  await fetch(`${BASE}/reset`, { method: 'POST' })
}
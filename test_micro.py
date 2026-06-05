import sounddevice as sd
import numpy as np
import wave
import time
from faster_whisper import WhisperModel

DUREE = 6
FREQUENCE = 16000

print("Chargement du modele Whisper medium... (telechargement la 1ere fois)")
modele = WhisperModel("medium", device="cpu", compute_type="int8")

# Petit decompte avant d'enregistrer
print("\nPrepare-toi a parler...")
for i in (3, 2, 1):
    print(f"  {i}...")
    time.sleep(1)

print(f">>> PARLE MAINTENANT pendant {DUREE} secondes ! <<<")
audio = sd.rec(int(DUREE * FREQUENCE), samplerate=FREQUENCE, channels=1, dtype="int16")
sd.wait()
print("Enregistrement termine.")

with wave.open("micro.wav", "wb") as f:
    f.setnchannels(1)
    f.setsampwidth(2)
    f.setframerate(FREQUENCE)
    f.writeframes(audio.tobytes())

print("Transcription en cours...")
segments, info = modele.transcribe("micro.wav", language="fr")

texte = " ".join(segment.text for segment in segments).strip()
print(f"\nTu as dit : {texte}")
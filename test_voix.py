import wave
from piper import PiperVoice

# Chemin absolu vers la voix, robuste peu importe l'emplacement du script
CHEMIN_VOIX = "C:/Users/menga/Desktop/agent-local/voix/fr_siwis.onnx"

voix = PiperVoice.load(CHEMIN_VOIX)

texte = "Bonjour Dylan. Je suis ton assistant, et je fonctionne entierement en local."

with wave.open("sortie.wav", "wb") as f:
    voix.synthesize_wav(texte, f)

print("Audio genere : sortie.wav")
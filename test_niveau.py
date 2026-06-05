import sounddevice as sd
import numpy as np

DUREE = 5
FREQUENCE = 16000

print(f"Parle FORT pendant {DUREE} secondes...")
audio = sd.rec(int(DUREE * FREQUENCE), samplerate=FREQUENCE, channels=1, dtype="int16")
sd.wait()

niveau = np.abs(audio).mean()
maximum = np.abs(audio).max()
print(f"\nNiveau sonore moyen : {niveau:.1f}")
print(f"Pic maximum : {maximum}")

if maximum < 500:
    print(">>> SILENCE detecte : le micro ne capte rien.")
elif maximum < 3000:
    print(">>> Son TRES faible : monte le volume du micro.")
else:
    print(">>> Son OK : le micro capte bien ta voix !")
import os
import wave
import subprocess
import time
import ollama
import sounddevice as sd
from datetime import datetime
from piper import PiperVoice
from faster_whisper import WhisperModel
from cerveau import OUTILS, LISTE_OUTILS, SYSTEM_PROMPT, MODELE

# Chemin portable vers la voix (marche sur n importe quelle machine)
CHEMIN_VOIX = os.path.join(os.path.dirname(__file__), "voix", "fr_siwis.onnx")
DUREE_ECOUTE = 6
FREQUENCE = 16000

print("Chargement de la voix (Piper)...")
VOIX = PiperVoice.load(CHEMIN_VOIX)
print("Chargement de l'oreille (Whisper)...")
WHISPER = WhisperModel("medium", device="cpu", compute_type="int8")


def parler(texte: str):
    """Genere l audio du texte avec Piper et le joue."""
    try:
        with wave.open("reponse.wav", "wb") as f:
            VOIX.synthesize_wav(texte, f)
        subprocess.run(
            ["powershell", "-c",
             "(New-Object Media.SoundPlayer 'reponse.wav').PlaySync()"],
            check=False,
        )
    except Exception as e:
        print(f"[erreur voix : {e}]")


def ecouter() -> str:
    """Enregistre le micro et renvoie la transcription."""
    print("\nPrepare-toi a parler...")
    for i in (3, 2, 1):
        print(f"  {i}...")
        time.sleep(1)
    print(f">>> PARLE MAINTENANT ({DUREE_ECOUTE}s) ! <<<")

    audio = sd.rec(int(DUREE_ECOUTE * FREQUENCE), samplerate=FREQUENCE,
                   channels=1, dtype="int16")
    sd.wait()
    print("(traitement...)")

    with wave.open("micro.wav", "wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(FREQUENCE)
        f.writeframes(audio.tobytes())

    segments, _ = WHISPER.transcribe("micro.wav", language="fr")
    return " ".join(segment.text for segment in segments).strip()


def executer_agent(messages: list) -> str:
    reponse = ollama.chat(model=MODELE, messages=messages, tools=LISTE_OUTILS)
    message = reponse.message

    while message.tool_calls:
        messages.append(message)
        for appel in message.tool_calls:
            nom = appel.function.name
            arguments = appel.function.arguments
            print(f"   [outil appele : {nom} | arguments : {dict(arguments)}]")
            fonction = OUTILS.get(nom)
            resultat = fonction(**arguments) if fonction else f"Erreur : outil inconnu '{nom}'."
            print(f"   [resultat : {resultat}]")
            messages.append({"role": "tool", "content": str(resultat), "name": nom})
        reponse = ollama.chat(model=MODELE, messages=messages, tools=LISTE_OUTILS)
        message = reponse.message

    messages.append(message)
    return message.content


def main():
    print("=" * 55)
    print("  Agent IA local VOCAL")
    print("  Appuie sur Entree pour parler, ou tape 'quit'")
    print("=" * 55)

    messages = [{"role": "system", "content": SYSTEM_PROMPT}]

    while True:
        commande = input("\n[Entree = parler | 'quit' = quitter] > ").strip().lower()
        if commande in ("quit", "exit", "q"):
            print("Au revoir.")
            parler("Au revoir Dylan.")
            break

        question = ecouter()
        print(f"\nToi (transcrit) > {question}")
        if not question:
            print("(rien entendu, reessaie)")
            continue

        messages.append({"role": "user", "content": question})
        reponse = executer_agent(messages)
        print(f"\nAgent > {reponse}")
        parler(reponse)


if __name__ == "__main__":
    main()

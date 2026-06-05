import io
import wave
import os
import numpy as np
import soundfile as sf
from flask import Flask, request, jsonify, Response
from flask_cors import CORS
from faster_whisper import WhisperModel
from piper import PiperVoice
from cerveau import executer_agent, SYSTEM_PROMPT

app = Flask(__name__)
CORS(app)

CHEMIN_VOIX = os.path.join(os.path.dirname(__file__), "voix", "fr_siwis.onnx")

print("Chargement de Whisper (oreille)...")
WHISPER = WhisperModel("medium", device="cpu", compute_type="int8")
print("Chargement de Piper (voix)...")
VOIX = PiperVoice.load(CHEMIN_VOIX)
print("Modeles prets.")

conversation = [{"role": "system", "content": SYSTEM_PROMPT}]

# Phrases parasites typiques que Whisper hallucine sur du silence/bruit
HALLUCINATIONS = [
    "amara.org", "sous-titres", "merci d'avoir regard", "abonnez-vous",
    "merci de votre attention", "à la prochaine", "n'hésitez pas",
    "merci beaucoup", "sous-titrage",
]


def est_parasite(texte: str) -> bool:
    t = texte.lower().strip()
    if len(t) < 2:
        return True
    return any(h in t for h in HALLUCINATIONS)


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    question = data.get("message", "").strip()
    if not question:
        return jsonify({"erreur": "Message vide"}), 400

    conversation.append({"role": "user", "content": question})
    resultat = executer_agent(conversation)
    return jsonify({
        "reponse": resultat["reponse"],
        "outils": resultat["outils"],
    })


@app.route("/transcribe", methods=["POST"])
def transcribe():
    """Recoit un WAV du navigateur et le transcrit (avec traces de debug)."""
    if "audio" not in request.files:
        print(">>> ERREUR : aucun fichier audio recu")
        return jsonify({"erreur": "Aucun audio recu"}), 400
    try:
        brut = request.files["audio"].read()
        print(f">>> Audio recu : {len(brut)} octets")

        donnees, sr = sf.read(io.BytesIO(brut), dtype="float32")
        print(f">>> Decode : {len(donnees)} echantillons, {sr} Hz")

        if donnees.ndim > 1:
            donnees = donnees.mean(axis=1)

        niveau = float(np.abs(donnees).max())
        print(f">>> Niveau sonore max : {niveau:.4f}")
        if niveau < 0.01:
            print(">>> Audio trop faible, ignore")
            return jsonify({"texte": ""})

        segments, _ = WHISPER.transcribe(
            donnees,
            language="fr",
            vad_filter=True,
            vad_parameters={"min_silence_duration_ms": 500},
            condition_on_previous_text=False,
            no_speech_threshold=0.6,
            temperature=0.0,
        )
        texte = " ".join(s.text for s in segments).strip()
        print(f">>> Transcription brute : '{texte}'")

        if est_parasite(texte):
            print(">>> Rejete comme parasite")
            return jsonify({"texte": ""})

        return jsonify({"texte": texte})
    except Exception as e:
        print(f">>> EXCEPTION : {e}")
        return jsonify({"erreur": str(e)}), 500


@app.route("/speak", methods=["POST"])
def speak():
    """Transforme du texte en audio avec Piper et le renvoie."""
    texte = (request.get_json() or {}).get("texte", "").strip()
    if not texte:
        return jsonify({"erreur": "Texte vide"}), 400
    try:
        buf = io.BytesIO()
        with wave.open(buf, "wb") as wf:
            VOIX.synthesize_wav(texte, wf)
        buf.seek(0)
        return Response(buf.read(), mimetype="audio/wav")
    except Exception as e:
        print(f">>> EXCEPTION speak : {e}")
        return jsonify({"erreur": str(e)}), 500


@app.route("/reset", methods=["POST"])
def reset():
    global conversation
    conversation = [{"role": "system", "content": SYSTEM_PROMPT}]
    return jsonify({"message": "Conversation reinitialisee"})


if __name__ == "__main__":
    print("API de l'agent local demarree sur http://localhost:5000")
    app.run(port=5000, debug=True)
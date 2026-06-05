# Agent Local — Un assistant IA autonome 100% local

Un agent IA capable de parler qui **s'exécute entièrement sur votre machine**. Aucun cloud, aucune clé API, aucune donnée qui quitte votre ordinateur. Vous lui parlez, il raisonne, il utilise des outils, et il vous répond à voix haute — totalement hors-ligne.

> Construit pour explorer une idée simple : l'assistant IA le plus puissant n'est pas celui qui a le plus gros modèle dans le cloud, mais celui en qui vous pouvez avoir entièrement confiance parce qu'il n'envoie jamais vos données nulle part.

---

## Pourquoi ce projet

La plupart des assistants IA d'aujourd'hui ne sont qu'une fine surcouche autour d'une API cloud. Ils coûtent de l'argent à chaque requête, cessent de fonctionner sans internet, et envoient tout ce que vous dites sur un serveur tiers.

Ce projet prend le parti inverse. Chaque composant — raisonnement, reconnaissance vocale, synthèse vocale — tourne en local :

- **Confidentialité par conception** — vos notes, vos questions et votre voix ne quittent jamais la machine.
- **Coût d'utilisation nul** — pas de facturation au token.
- **Fonctionne hors-ligne** — coupez internet, il répond quand même.

---

## Fonctionnalités

- **Boucle de raisonnement agentique** — le modèle décide de manière autonome quel outil appeler (ou aucun) selon la demande.
- **5 outils intégrés** — heure actuelle, calculatrice, lecture de fichier, et une mémoire de notes/tâches persistante.
- **Mémoire persistante** — les notes sont stockées sur disque et survivent aux redémarrages.
- **Pipeline vocal complet** — parlez à l'agent (Whisper) et écoutez sa réponse (Piper TTS).
- **Interface web soignée** — un frontend Vue 3 qui montre de façon transparente quels outils l'agent a utilisés.

---

## Architecture

\`\`\`
┌───────────────────────────────────────────────────────────┐
│                Tout s'exécute en local                     │
│                                                            │
│   UI Vue 3  ──HTTP──►  API Flask  ──►  Cœur agentique      │
│  (frontend)            (le pont)       ├─ Ollama  (cerveau)│
│                                        ├─ Whisper (oreille)│
│                                        └─ Piper   (voix)   │
└───────────────────────────────────────────────────────────┘
\`\`\`

La **boucle agentique** est le cœur du projet : le LLM reçoit une demande, décide si un outil est nécessaire, l'outil s'exécute, son résultat est renvoyé au modèle, et la boucle se répète jusqu'à produire une réponse finale.

---

## Stack technique

| Couche             | Technologie                         |
|--------------------|-------------------------------------|
| Raisonnement (LLM) | Ollama (\`qwen2.5\`)                  |
| Reconnaissance voc.| faster-whisper                      |
| Synthèse vocale    | Piper                               |
| API / pont         | Flask + Flask-CORS                  |
| Frontend           | Vue 3 + Vite                        |
| Langages           | Python · JavaScript                 |

---

## Démarrage

### Prérequis

- [Ollama](https://ollama.com) installé et lancé
- Python 3.11+
- Node.js 18+

### 1. Télécharger un modèle

\`\`\`bash
ollama pull qwen2.5:3b
\`\`\`

### 2. Installation du backend

\`\`\`bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate

pip install -r requirements.txt
\`\`\`

### 3. Télécharger la voix française (Piper)

\`\`\`bash
mkdir voix
# depuis le dossier voix/, télécharger les deux fichiers :
# fr_FR-siwis-medium.onnx  et  fr_FR-siwis-medium.onnx.json
# (voir les voix Piper : https://huggingface.co/rhasspy/piper-voices)
\`\`\`

### 4. Lancer

**Terminal 1 — l'API :**
\`\`\`bash
python api.py
\`\`\`

**Terminal 2 — le frontend :**
\`\`\`bash
cd frontend
npm install
npm run dev
\`\`\`

Ouvrez l'URL affichée par Vite (généralement \`http://localhost:5173\`).

**Mode vocal (en terminal) :**
\`\`\`bash
python agent.py
\`\`\`

---

## Comment fonctionne la boucle agentique

\`\`\`python
reponse = ollama.chat(model=MODELE, messages=messages, tools=OUTILS)

while reponse.message.tool_calls:
    for appel in reponse.message.tool_calls:
        resultat = OUTILS[appel.function.name](**appel.function.arguments)
        messages.append({"role": "tool", "content": resultat})
    reponse = ollama.chat(model=MODELE, messages=messages, tools=OUTILS)

# plus aucun appel d'outil → réponse finale
reponse_finale = reponse.message.content
\`\`\`

Ajouter une nouvelle capacité revient simplement à écrire une fonction Python et à l'enregistrer — le modèle comprend tout seul quand l'utiliser.

---

## Feuille de route

- [ ] Entrée vocale dans le navigateur routée via Whisper local (en gardant la garantie 100% local)
- [ ] Réponses en streaming
- [ ] Plus d'outils (recherche web optionnelle, calendrier, actions système)

---

## Auteur

**Dylan Menga Wanda** — Étudiant en Data & IA, orienté vers des systèmes d'IA concrets et respectueux de la vie privée.

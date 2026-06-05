import ollama
from datetime import datetime

MODELE = "qwen2.5:3b"
FICHIER_NOTES = "notes.txt"


# ============================================================
#  LES OUTILS
# ============================================================

def get_current_time() -> str:
    """Donne la date et l heure actuelles. A utiliser quand l utilisateur demande l heure ou la date."""
    return datetime.now().strftime("%A %d %B %Y, %H:%M:%S")


def calculer(expression: str) -> str:
    """Calcule une expression mathematique. A utiliser pour toute operation chiffree.
    Exemple d argument : '2547 * 89' ou '(120 + 30) / 4'."""
    try:
        autorise = set("0123456789+-*/(). ")
        if not set(expression).issubset(autorise):
            return "Erreur : expression non autorisee."
        return str(eval(expression))
    except Exception as e:
        return f"Erreur de calcul : {e}"


def lire_fichier(chemin: str) -> str:
    """Lit le contenu d un fichier texte sur la machine. A utiliser quand l utilisateur veut connaitre le contenu d un fichier.
    L argument est le chemin du fichier, par exemple 'rapport.txt'."""
    try:
        with open(chemin, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return f"Erreur : le fichier '{chemin}' est introuvable."
    except Exception as e:
        return f"Erreur de lecture : {e}"


def ajouter_note(texte: str) -> str:
    """Enregistre une note ou une tache dans la memoire de l agent.
    A utiliser quand l utilisateur veut noter, retenir ou ajouter quelque chose a faire.
    L argument est le texte de la note."""
    try:
        horodatage = datetime.now().strftime("%d/%m/%Y %H:%M")
        with open(FICHIER_NOTES, "a", encoding="utf-8") as f:
            f.write(f"[{horodatage}] {texte}\n")
        return f"Note enregistree : {texte}"
    except Exception as e:
        return f"Erreur lors de l enregistrement : {e}"


def lire_notes() -> str:
    """Donne la liste de toutes les notes enregistrees.
    A utiliser quand l utilisateur veut consulter ses notes, ses taches ou ce qu il a retenu."""
    try:
        with open(FICHIER_NOTES, "r", encoding="utf-8") as f:
            contenu = f.read().strip()
        return contenu if contenu else "Aucune note enregistree pour le moment."
    except FileNotFoundError:
        return "Aucune note enregistree pour le moment."
    except Exception as e:
        return f"Erreur de lecture des notes : {e}"


OUTILS = {
    "get_current_time": get_current_time,
    "calculer": calculer,
    "lire_fichier": lire_fichier,
    "ajouter_note": ajouter_note,
    "lire_notes": lire_notes,
}

LISTE_OUTILS = [get_current_time, calculer, lire_fichier, ajouter_note, lire_notes]

SYSTEM_PROMPT = """Tu es un assistant IA autonome qui fonctionne 100% en local sur la machine de l utilisateur.
Tu disposes d outils. Quand une question necessite une information reelle (heure, calcul, contenu d un fichier, notes), tu DOIS utiliser l outil adapte.
Fais entierement confiance aux resultats renvoyes par tes outils : ce sont des faits exacts, meme si une date te semble etrange.
Ne mentionne jamais a l utilisateur le nom de tes outils ni de tes fonctions internes : agis simplement.
Reponds toujours en francais, de maniere claire et concise."""


# ============================================================
#  LA BOUCLE AGENTIQUE
# ============================================================

def executer_agent(messages: list) -> dict:
    """Execute l agent. Renvoie {'reponse': texte, 'outils': [noms utilises]}."""
    outils_utilises = []

    reponse = ollama.chat(model=MODELE, messages=messages, tools=LISTE_OUTILS)
    message = reponse.message

    while message.tool_calls:
        messages.append(message)
        for appel in message.tool_calls:
            nom = appel.function.name
            arguments = appel.function.arguments
            outils_utilises.append(nom)
            fonction = OUTILS.get(nom)
            resultat = fonction(**arguments) if fonction else f"Erreur : outil inconnu '{nom}'."
            messages.append({"role": "tool", "content": str(resultat), "name": nom})
        reponse = ollama.chat(model=MODELE, messages=messages, tools=LISTE_OUTILS)
        message = reponse.message

    messages.append(message)
    return {"reponse": message.content, "outils": outils_utilises}
#!/usr/bin/env python3
"""
Generate French agent portfolio from Firebase session -OsFh0r34tuSuzBm9yh8 (10 mai 2026).
IA Agentic workshop — broader scope (finance, process, code, industrial).

Usage (from AI-workshop monorepo root):
  cd apps/learning-platform && firebase database:get /sessions/-OsFh0r34tuSuzBm9yh8 --project aiworkshopch > /tmp/session-may10.json
  python3 "Workshops/ia-agentic-2026-05-10/scripts/generate_portfolio.py"

Or from this workshop repo (after cloning):
  python3 scripts/generate_portfolio.py
"""

from __future__ import annotations
import json, re
from collections import defaultdict
from pathlib import Path

SESSION_PATH = Path("/tmp/session-may10.json")
PROFILES_PATH = Path("/tmp/userProfiles.json")
WORKSHOP_ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = WORKSHOP_ROOT / "agent-portfolio"
AGENTS_DIR = OUT_DIR / "agents"

FALLBACK_Q1 = "L'utilisateur conserve toute décision finale, validation et responsabilité d'agir."
FALLBACK_Q7 = "Sources publiques fiables uniquement ; fichiers fournis explicitement par l'utilisateur."

# uid suffix -> agent config
# infer_q5 / infer_q6 = None → use raw data ; string → replace missing raw
AGENTS: list[dict] = [
    {
        "uid_suffix": "plvmCIQW2",   # anonymous "?" — 12/12 complete
        "slug": "agent-briefing-sectoriel-luxe",
        "title": "Agent de briefing sectoriel — Secteur luxe européen",
        "infer_q5": None,
        "infer_q6": None,
    },
    {
        "uid_suffix": "1eWCjkIwAbUPG33P5ATBJ7I8XLT2",   # Free Heron — 11/12
        "slug": "agent-veille-marche-pdf-quotidien",
        "title": "Agent de veille marché et génération de rapport PDF quotidien",
        "infer_q5": (
            "Collecter et agréger chaque jour les données de marché (actualités, cours boursiers, "
            "signaux clés) afin de générer automatiquement un rapport PDF de synthèse prêt à consulter."
        ),
        "infer_q6": (
            "Rôle : agent passif de collecte et mise en forme, activé sur demande.\n"
            "Il fait : 1) Récupérer les sources autorisées. 2) Analyser et structurer. 3) Produire le PDF.\n"
            "Il refuse : prendre des décisions financières, inventer des données, "
            "accéder à des sources sans autorisation."
        ),
    },
    {
        "uid_suffix": "Y291V2Mp0LexeN2",   # Warm Wren — 7/12
        "slug": "agent-documentation-processus-financier",
        "title": "Agent de documentation et synthèse de processus financier",
        "infer_q5": (
            "Lire des documents financiers internes (barème des prestations, guide des pratiques comptables, "
            "notes d'atelier) et produire une vue d'ensemble visuelle et structurée du processus financier, "
            "en identifiant les inputs et outputs de chaque étape."
        ),
        "infer_q6": (
            "Rôle : scribe et analyste de processus.\n"
            "Il fait : 1) Lire et extraire les informations clés. "
            "2) Rédiger des procès-verbaux depuis des notes manuscrites. "
            "3) Représenter visuellement le flux financier.\n"
            "Il refuse : interpréter de façon autonome des décisions de gestion, "
            "produire des données sans source explicite."
        ),
    },
    {
        "uid_suffix": "QRaVLE8zo1",   # Deep Puma — 6/12
        "slug": "agent-consolidation-kpi-multi-sources",
        "title": "Agent de consolidation et visualisation de KPI multi-sources",
        "infer_q5": (
            "Extraire chaque mois les données depuis plusieurs sources (Excel, Business Central), "
            "les mettre en forme, les consolider en une base unifiée, "
            "puis créer et mettre à jour automatiquement les graphiques de suivi."
        ),
        "infer_q6": (
            "Rôle : pipeline multi-agent de données.\n"
            "Agent 1 : extraction brute. Agent 2 : mise en forme et normalisation. "
            "Agent 3 : assemblage et génération des graphiques.\n"
            "Refus : modifier des données sans instruction explicite ; "
            "créer des KPI non définis par l'utilisateur."
        ),
    },
    {
        "uid_suffix": "0wK8IPaXo1",   # Bold Stag — 6/12
        "slug": "agent-veille-hebdo-assurances-banques",
        "title": "Agent de veille hebdomadaire — Assurances et banques suisses",
        "infer_q5": (
            "Rechercher chaque semaine sur le web les principales actualités du secteur assurances "
            "et banques suisses, les synthétiser et envoyer un mail récapitulatif hebdomadaire."
        ),
        "infer_q6": (
            "Rôle : veilleur automatique de presse financière suisse.\n"
            "Il fait : 1) Chercher des sources fiables. 2) Extraire les faits pertinents. "
            "3) Rédiger un mail structuré.\n"
            "Il refuse : inventer des informations, utiliser des sources non vérifiées, "
            "envoyer sans validation si demandé."
        ),
    },
    {
        "uid_suffix": "zGQWEeNXj2",   # Brave Owl — 6/12
        "slug": "agent-developpement-debogage-code",
        "title": "Agent de développement et débogage de code",
        "infer_q5": (
            "Aider à développer et déboguer du code à partir de spécifications et de dossiers "
            "de recherche fournis, en proposant des solutions précises sans faire d'hypothèses "
            "fonctionnelles non validées."
        ),
        "infer_q6": (
            "Rôle : développeur assistant, orienté précision.\n"
            "Il fait : 1) Analyser le code et les spécifications. "
            "2) Proposer des corrections. 3) Vérifier les fonctions et données d'entrée.\n"
            "Il refuse : faire des suppositions fonctionnelles sans confirmation, "
            "introduire des dépendances non autorisées, générer du code sans vérification."
        ),
    },
]

NOTE_INFERRED = (
    "\n\n*(Section reconstruite à partir des réponses disponibles — "
    "la saisie directe n'était pas présente dans l'export de cette session.)*"
)
NOTE_Q9_INFERRED = "\n\n*(Format complété selon le modèle Verify du workshop.)*"

INFERRED_Q9 = """\
**Format attendu :** briefing structuré, synthèse ou rapport selon le cas d'usage.

**Sections obligatoires :**
- **Faits vérifiés** (avec source et date)
- **Hypothèses** (étiquetées explicitement)
- **Sources** (références précises ou fichiers fournis)
- **Incertitudes** et limites
- **Décision humaine à prendre** (l'agent ne décide pas à la place de l'utilisateur)

**Vérifications avant livraison :**
- Ne jamais inventer un chiffre, une source ou une citation
- Indiquer un niveau de confiance pour les conclusions importantes
- Rappeler que seul l'humain valide et agit"""


def load_json(p: Path) -> dict:
    with p.open(encoding="utf-8") as f:
        return json.load(f)


def collect_by_uid(session: dict) -> dict[str, dict[int, dict]]:
    by_uid: dict[str, dict[int, dict]] = defaultdict(dict)
    answers = session.get("answers") or []
    for qi in range(1, len(answers)):
        bucket = answers[qi]
        if not isinstance(bucket, dict):
            continue
        for _aid, doc in bucket.items():
            if not isinstance(doc, dict):
                continue
            uid = doc.get("userId") or _aid
            by_uid[uid][qi] = doc
    return by_uid


def resolve_uid(suffix: str, all_uids: list[str]) -> str | None:
    for u in all_uids:
        if u.endswith(suffix) or u == suffix:
            return u
    return None


def txt(doc: dict | None) -> str:
    if not doc:
        return ""
    return (doc.get("text") or "").strip()


def clip(s: str, n: int) -> str:
    s = (s or "").strip()
    return s if len(s) <= n else s[: n - 1] + "…"


def clean_row(s: str, n: int) -> str:
    s = re.sub(r"\s+", " ", (s or "").strip()).replace("|", "·")
    return clip(s, n)


def render_agent(cfg: dict, qs: dict[int, dict]) -> str:
    title = cfg["title"]

    q1 = txt(qs.get(1))
    q4 = txt(qs.get(4))
    q5_raw = txt(qs.get(5))
    q6_raw = txt(qs.get(6))
    q7 = txt(qs.get(7))
    q8 = txt(qs.get(8))
    q9 = txt(qs.get(9))
    q10 = txt(qs.get(10))   # participant-written system prompt (unique to this version)
    q11 = txt(qs.get(11))   # checklist / test plan

    infer_q5 = cfg.get("infer_q5")
    infer_q6 = cfg.get("infer_q6")

    q5_block = q5_raw if q5_raw else (infer_q5 or "_(Non renseigné.)_")
    q5_note = "" if q5_raw else NOTE_INFERRED
    q6_block = q6_raw if q6_raw else (infer_q6 or "_(Non renseigné.)_")
    q6_note = "" if q6_raw else NOTE_INFERRED
    q9_block = q9 if q9 else INFERRED_Q9
    q9_note = "" if q9 else NOTE_Q9_INFERRED
    q8_block = q8 if q8 else "*(Surface non précisée — à définir selon vos accès.)*"
    q1_block = q1 if q1 else "*(À compléter avant déploiement.)*"
    q7_block = q7 if q7 else "*(À compléter — sources publiques fiables recommandées.)*"

    human_q1 = q1 if q1 else FALLBACK_Q1
    sources = q7 if q7 else FALLBACK_Q7

    sys_prompt = "\n\n".join([
        f"Tu incarnes l'agent « {title} » dans un cadre professionnel rigoureux.",
        f"**Décision humaine à respecter :** {clip(human_q1, 300)}",
        f"**Cas et périmètre :** {clip(q4, 400)}",
        f"**Mission unique :** {clip(q5_block, 400)}",
        f"**Comportement et refus :** {clip(q6_block, 450)}",
        f"**Sources autorisées :** {clip(sources, 350)}",
        f"**Surface de déploiement :** {clip(q8_block, 280)}",
        f"**Format attendu :** {clip(q9_block.split(chr(10))[0], 300)}",
        (
            "Règles transverses : langue française ; ton professionnel ; "
            "cite les sources avec dates ; si une information manque, dis-le ; "
            "ne prends jamais de décision à la place de l'utilisateur ; "
            "l'utilisateur valide toujours la décision finale."
        ),
    ])

    def section(heading: str, body: str, note: str = "") -> list[str]:
        return [f"## {heading}", "", body + note, ""]

    lines: list[str] = [f"# {title}", ""]
    lines += [
        "> Conçu lors de l'atelier **IA Agentic** (AI Workshop Switzerland) — **10 mai 2026**.  ",
        "> Spécification issue du canvas numérique du workshop ; **aucun nom de participant** n'est associé à ce fichier.",
        "",
    ]
    lines += section("Décision humaine à préserver", q1_block)
    lines += section("Cas d'usage (périmètre)", q4 or "_(Non renseigné.)_")
    lines += section("Mission", q5_block, q5_note)
    lines += section("Rôle et refus", q6_block, q6_note)
    lines += section("Sources autorisées", q7_block)
    lines += section("Surface de déploiement", q8_block)
    lines += section("Format de sortie et vérification", q9_block, q9_note)

    if q10:
        lines += ["## Prompt système rédigé par le participant", "", q10, ""]
    if q11:
        lines += ["## Checklist / plan de test (7 jours)", "", q11, ""]

    lines += ["## Instructions système (point de départ)", "", sys_prompt, ""]
    return "\n".join(lines)


def write_readme(rows: list[str], n: int) -> None:
    body = f"""\
# Portfolio d'agents — IA Agentic × AI Workshop Switzerland

Ce dépôt présente **{n} fiches d'agent** produites lors de l'atelier **IA Agentic** du **10 mai 2026**.

## Contexte

- **Atelier :** IA Agentic — AI Workshop Switzerland
- **Date :** 10 mai 2026
- **Périmètre :** plus large que finance — cas d'usage en analyse de marché, documentation de processus, consolidation de KPI, veille sectorielle, développement de code.
- **Anonymisation :** les participants ont utilisé des pseudonymes générés lors de l'atelier. Chaque fiche est nommée d'après son **concept d'agent**, pas d'après une personne.
- **Note sur les données :** la session s'est arrêtée à la question 7 sur 12 pour la majorité. Les sections Mission et Rôle/Refus ont été reconstruites pour les fiches partielles — elles sont signalées par une note.

## Méthode (canvas en 5 phases)

1. **Feel** — quelle décision reste humaine ?
2. **Sense** — cartographie d'énergie des micro-tâches ; choix du cas d'usage.
3. **Frame** — mission unique.
4. **Imagine** — rôle, refus, sources.
5. **Design + Verify** — surface, format de sortie, checklist, prompt système.

## Les {n} agents

| Agent | Cas d'usage | Surface | Sources |
|-------|------------|---------|---------|
{chr(10).join(rows)}

## Comment utiliser ces fichiers

1. Ouvrir le `.md` correspondant à votre besoin.
2. Si présente, la section **« Prompt système rédigé par le participant »** est le point de départ le plus fidèle à l'intention originale.
3. Sinon, utiliser la section **« Instructions système (point de départ) »**.
4. Ajouter les fichiers ou connecteurs correspondant aux sources listées.
5. Relire les **refus** — ils définissent le périmètre de confiance.

## Limites

- Les sections reconstruites (Mission / Rôle) sont des approximations à valider avant usage.
- Ces spécifications sont **pédagogiques**, pas des avis professionnels.
- Les modèles peuvent halluciner ; les garde-fous réduisent le risque, ils ne l'éliminent pas.

## Licence

Contenu généré dans le cadre d'un atelier **AI Workshop Switzerland** — réutilisation possible avec attribution (IA Agentic, mai 2026).
"""
    (OUT_DIR / "README.md").write_text(body, encoding="utf-8")
    print(f"Wrote README")


def main() -> None:
    session = load_json(SESSION_PATH)
    by_uid = collect_by_uid(session)
    all_uids = list(by_uid.keys())
    AGENTS_DIR.mkdir(parents=True, exist_ok=True)

    rows: list[str] = []
    for cfg in AGENTS:
        uid = resolve_uid(cfg["uid_suffix"], all_uids)
        if not uid:
            print(f"WARNING: uid suffix {cfg['uid_suffix']!r} not found in session")
            continue
        qs = by_uid.get(uid, {})
        md = render_agent(cfg, qs)
        path = AGENTS_DIR / f"{cfg['slug']}.md"
        path.write_text(md, encoding="utf-8")
        print(f"  Wrote {path.name}")

        q4_s = clean_row(txt(qs.get(4)), 70) or "—"
        q8_s = clean_row(txt(qs.get(8)), 60) or "—"
        q7_s = clean_row(txt(qs.get(7)), 60) or "—"
        rows.append(f"| [{cfg['title']}](agents/{cfg['slug']}.md) | {q4_s} | {q8_s} | {q7_s} |")

    rows.sort(key=str.lower)
    write_readme(rows, len(rows))
    print(f"\nDone — {len(rows)} agents under {OUT_DIR}")


if __name__ == "__main__":
    main()

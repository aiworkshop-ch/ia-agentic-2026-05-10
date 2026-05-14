# IA Agentic — 10 mai 2026

Atelier **IA Agentic** (AI Workshop Switzerland), Lausanne.

## Contenu

- **[agent-portfolio/](agent-portfolio/)** — portfolio des fiches d’agents (README, `agents/*.md`, régénération via `scripts/generate_portfolio.py`).

Les spécifications détaillées et le tableau des agents sont dans [`agent-portfolio/README.md`](agent-portfolio/README.md).

## Régénérer le portfolio

Depuis la racine du monorepo **AI-workshop** (avec Firebase CLI authentifié) :

```bash
cd apps/learning-platform
firebase database:get /sessions/-OsFh0r34tuSuzBm9yh8 --project aiworkshopch > /tmp/session-may10.json
cd -
python3 "Workshops/ia-agentic-2026-05-10/scripts/generate_portfolio.py"
```

Depuis **ce dépôt** seul (après clonage) :

```bash
python3 scripts/generate_portfolio.py
```

(prérequis : `/tmp/session-may10.json` déjà exporté, ou adapter les chemins dans le script.)

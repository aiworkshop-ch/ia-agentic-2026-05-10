# Portfolio d'agents — IA Agentic × AI Workshop Switzerland

Ce dépôt présente **6 fiches d'agent** produites lors de l'atelier **IA Agentic** du **10 mai 2026**.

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

## Les 6 agents

| Agent | Cas d'usage | Surface | Sources |
|-------|------------|---------|---------|
| [Agent de briefing sectoriel — Secteur luxe européen](agents/agent-briefing-sectoriel-luxe.md) | Cas choisi: briefing luxe européen. Friction: collecte de sources dis… | Surface: ChatGPT Project ou Claude Project. Contraintes: so… | Sources autorisées: rapports annuels, earnings calls, commu… |
| [Agent de consolidation et visualisation de KPI multi-sources](agents/agent-consolidation-kpi-multi-sources.md) | 1) extraire un fichier excel 2) mettre en forme les données 3) concat… | Excel et idéalement directement depuis BC | le premier agent aura pour role d'extraire les données tous… |
| [Agent de documentation et synthèse de processus financier](agents/agent-documentation-processus-financier.md) | 1. Lire document "barême des prestations" 2. Lire document "guide des… | Sap Sharepoint Suite office | Scribe: faire les proces verbaux d ateliers finances a part… |
| [Agent de développement et débogage de code](agents/agent-developpement-debogage-code.md) | workflow = develop (& debug) code | Excel, folder with research articles | role: code developer. do not make functional assumptions |
| [Agent de veille hebdomadaire — Assurances et banques suisses](agents/agent-veille-hebdo-assurances-banques.md) | Faire une recherche sur le web des différents nouvelles des assurance… | Recherche web, Mail | Il doit faire des recherches Pas inventé |
| [Agent de veille marché et génération de rapport PDF quotidien](agents/agent-veille-marche-pdf-quotidien.md) | I want my claude to get the data from the news website, analyse the s… | Les sources MCP Binance, MCP GulfNews | il doit fiare et analyser les sources de PDF et Excel |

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

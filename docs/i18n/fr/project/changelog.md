# Journal des modifications
Tous les changements notables du projet sont consignés ici. Format : [Keep a Changelog](https://keepachangelog.com/), versions selon [SemVer](https://semver.org/).

## Non publié
- Compétence : nouveaux `references/craft.md` (comprendre le client, finir le son) et `references/sources.md` ; le guide théorique arabe passe dans `docs/guides/`.
- Documentation regroupée par type (`start/`, `guides/`, `project/`), un dossier par langue sous `docs/i18n/` ; démarrage traduit dans toutes les langues.
- Site reconstruit en pages statiques pré-rendues : affichage plus rapide, fond qui s’adapte au défilement sans filtres de flou, lecteur avant/après fluide, barre latérale groupée, code coloré.

## [1.0.0] — 2026-12-21
### Ajouté
- Marque **Resolui** : logo (clair/sombre, SVG + PNG, texte vectorisé), signe, icône, aperçu social, planche.
- Dépôt restructuré autour d’un dossier de compétence installable `resolui/` (`SKILL.md`, `references/`, `palettes/`, `scripts/`).
- README multilingue (13 langues) généré d’un seul modèle (`tools/build_readmes.py`).
- Exemple : vidéo source muette + résultat sonorisé + carte sonore + feuille d’événements + scripts d’origine.
- Récit « Comment l’exemple a été fait » (anglais, arabe), démarrage, architecture, charte.
- Tests et CI GitHub Actions ; modèles de tickets et de PR ; documents de contribution, sécurité et conduite.

### Moteur (issu du prototype)
- Rendu de feuilles d’événements avec 5 palettes, couche de profondeur, nappe, générateurs (`typed`, `text_burst`, `ratchet_decel`, `progress`, `pulses`).
- Outils : `analyze_video`, `draft_events`, `render`, `master_mux` (LUFS + limiteur + multiplexage), `verify` (spectre, écarts, alertes).

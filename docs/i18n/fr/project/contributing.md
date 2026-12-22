# Contribuer à Resolui

Merci d’aider les vidéos à sonner aussi bien qu’elles paraissent. Bonnes premières contributions :

| Contribution | Où |
|---|---|
| Nouvelle **palette d’identité** (p. ex. `wellness_calm`, `game_hud`) | `resolui/palettes/*.json` + une ligne dans `resolui/references/identity-recipes.md` |
| Nouvelle **voix** (source sonore) | `resolui/scripts/soundkit/voices.py` + aiguillage dans `render.py` + entrée dans `event-catalog.md` |
| Un **exemple complet** (vidéo muette → événements → résultat) | `examples/<name>/` ; uniquement des médias qui vous appartiennent ou partageables |
| **Traduction** | ajouter un bloc dans `tools/readme_strings.py`, lancer `python tools/build_readmes.py` |
| Questions d’entretien / métaphores | `resolui/references/interview-question-bank.md` |
| Bogues, problèmes de minutage ou de volume | ouvrir un ticket avec le modèle |

## Installation
```bash
pip install -r resolui/requirements.txt pytest
sudo apt-get install ffmpeg   # or brew install ffmpeg
pytest -q
```

## Règles de base
1. **Tout reste procédural** : ni échantillons ni audio tiers. Le dépôt doit rester net côté licences.
2. **Doux par défaut.** Les nouvelles voix ont une attaque ≥ 1 ms, un passe-bas (< ~9 kHz) et restent discrètes entre 4 et 12 kHz.
3. **Mesurez.** Lancez `verify.py` sur tout exemple modifié ; collez volume et alertes dans la PR.
4. **La doc suit le code.** Mettez à jour `SKILL.md` / `event-catalog.md` quand vous ajoutez des événements ou des champs.
5. **Ne commitez jamais de secrets** (jetons, clés) ni de médias privés.
6. Des PR ciblées ; pour une nouvelle recette, décrivez *ce que fait la vidéo* et *ce que fait le son*.

En contribuant, vous acceptez la diffusion de votre travail sous licence MIT.

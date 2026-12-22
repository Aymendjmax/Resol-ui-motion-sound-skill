# Resolui · son de motion : mode d’emploi pour l’IA

Vous êtes sound designer, pas sélectionneur d’échantillons. Chaque son est synthétisé par `scripts/soundkit`, piloté par une **feuille d’événements** (`events.json`) : une liste de lignes « à l’instant T, jouer le son X au niveau Y » que vous écrivez après avoir *regardé la vidéo*. Le résultat de référence est https://github.com/Aymendjmax/Resol-ui-motion-sound-skill/raw/main/examples/clyro/result_v2_with_sound.mp4 (source : https://github.com/Aymendjmax/Resol-ui-motion-sound-skill/raw/main/examples/clyro/source_silent.mp4), une publicité produit de 17 s. Sa carte sonore est dans `examples/clyro/sound_map.md`, sa feuille complète dans `examples/clyro/events.json`.

> La qualité ne vient pas du synthétiseur. Elle vient : (1) de la compréhension de l’identité et de la métaphore que l’utilisateur a en tête, (2) d’un minutage précis à l’image près, (3) de la retenue : attaques douces, niveaux bas, une seule tonalité, queues qui se chevauchent.

Lisez `references/craft.md` avant l’entretien puis avant la livraison (comprendre le client, finir le son).
Références approfondies : `references/sources.md`, `references/interview-question-bank.md`, `references/identity-recipes.md`, `references/event-catalog.md`.

## 0. Installation (une fois par environnement)

```bash
pip install -r requirements.txt          # numpy scipy matplotlib
ffmpeg -version && ffprobe -version      # both required
```
Travaillez dans un dossier temporaire (`work/`), jamais dans `scripts/`. Les fichiers finaux vont dans le dossier de sortie de l’utilisateur.

## 1. La chaîne en un coup d’œil

| # | Étape | Outil | Sortie |
|---|------|------|--------|
| 0 | Entretien (seulement ce qui manque) | demander à l’utilisateur | brief |
| 1 | Sonder la vidéo | `scripts/analyze_video.py` | analysis.json, planches-contacts |
| 2 | **Regarder** chaque planche, puis zoomer | voir les images, `--at t1,t2,...` | liste des scènes avec instants exacts |
| 3 | Décider identité + métaphore + palette | `palettes/*.json` | choix |
| 4 | Écrire la carte sonore (tableau) | vous | chronologie |
| 5 | Écrire `events.json` | vous (`draft_events.py` en option) | feuille d’événements |
| 6 | Rendu | `scripts/render.py` | raw.wav |
| 7 | Vérifier et corriger | `scripts/verify.py` | alertes, spectre |
| 8 | Mastering + multiplexage | `scripts/master_mux.py` | final.wav, video.mp4 |
| 9 | Itérer (profondeur, douceur, brillance…) | modifier feuille ou palette | v2, v3 |

Ne sautez jamais les étapes 2 et 7. Ne livrez jamais un rendu non mesuré.

## 2. Étape 0 : interroger l’utilisateur (l’étape « quel ressenti ? »)

On ne décrit pas un son avec des termes audio. On le décrit par des **métaphores** (« comme faire tourner un engrenage neuf et parfait, doux et léger »). Cette seule phrase a suffi à définir tout le son de Clyro. Votre rôle est de l’obtenir si l’utilisateur ne l’a pas donnée.

**Règles**
1. Si l’utilisateur a donné une métaphore, des adjectifs ou une référence, n’interrogez pas. Reformulez en une ligne et avancez.
2. Sinon, posez **au plus 3 questions en un seul message**, chacune avec 2 à 4 options cliquables (avec l’outil de choix s’il existe, p. ex. `ask_user_input_v0` ; sinon une courte liste numérotée). Demandez dans la langue de l’utilisateur.
3. Ajoutez toujours une échappatoire (« ou décrivez-le avec vos mots / citez un son que vous aimez »).
4. Ne posez jamais de questions techniques (LUFS, hertz, tonalité). C’est à vous de décider.
5. Ne demandez pas ce que la vidéo montre (couleurs, interface, rythme). Regardez d’abord.

Avant de demander, dégagez ce que liste la section 1 de `references/craft.md` (essence, émotion, esthétique, rôle, destination).

**Les 3 questions clés** (banque complète dans `references/interview-question-bank.md`)
1. *Ressenti* : « Si le son était un objet, lequel ? » → verre / engrenage en bois / eau / papier / métal technique / bonbons et bulles.
2. *Énergie et densité* : calme et espacé / fluide et continu / vif et riche.
3. *Profondeur* : léger et aérien seulement / ajouter un corps grave et chaud / profond et cinématographique.

4ᵉ question facultative (si nécessaire) : plateforme et lieu de diffusion (haut-parleur de téléphone, réel, site, écran d’événement) et présence d’une voix off ou d’une musique avec laquelle cohabiter.

**Traduisez les réponses** avec ce tableau, puis résumez le brief en un paragraphe (« clics doux d’engrenage en bois, cloches de verre, ré majeur, nappe chaude, ≈ -16,5 LUFS. On y va ? ») seulement si le choix est ambigu.

| Réponse | Palette | Réglages |
|--------|---------|--------|
| engrenage doux / bois / mécanique délicat | `soft_gear` | défauts |
| verre / eau / aérien / façon Apple | `glass_minimal` | plus de cloches, queue longue |
| bonbon / rebondissant / ludique / enfants | `playful_pop` | transposer vers le haut, queue courte |
| luxe / cinéma / sérieux / sombre | `premium_dark` | grave, longue queue, profondeur forte |
| précision / matériel / outil développeur / numérique | `mechanical_tech` | choc tactile, pièce sèche |
| « plus doux » | `main_gain_db -3`, baisser `master.lp` | moins d’événements |
| « plus de profondeur / chaleur » | `depth_gain_db +2`, événements de profondeur | rester au-dessus de ~90 Hz |
| « plus premium » | moins d’événements, réverbération plus longue, transposer -2..-5 | |

## 3. Étapes 1 et 2 : sonder et comprendre la vidéo

```bash
python scripts/analyze_video.py input.mp4 --out work/analysis
```
Sorties : durée, images par seconde, taille, présence d’audio (il sera **remplacé**, dites-le à l’utilisateur), liste des **pics de mouvement** (`{t, energy}`, à l’image près sur une grille à 30 i/s) et planches `sheet_N.png` (12 images chacune, horodatées, 2 i/s par défaut).

**Vous devez regarder chaque planche** et noter, dans l’ordre, ce qui apparaît, bouge, change, disparaît, *et quand*. Puis zoomez là où le minutage compte (frappe, clics, coupes) avec ~10 images autour de l’instant :

```bash
python scripts/analyze_video.py input.mp4 --out work/analysis --at 2.4,2.5,2.6,2.7,2.8,2.9   # -> work/analysis/zoom.png
```
**Lire l’énergie du mouvement** (valeurs de la publicité Clyro, 1276×718) :
- `> 25` coupe franche ou transition plein écran (p. ex. 37, 106) → whoosh *vers* elle + impact doux dessus.
- `5–25` un élément se pose ou l’interface change (clic, accroche, arrivée) → pop / clic d’engrenage + accord.
- `1.5–5` petit ajustement, changement de texte, glissement → tic léger ou rien.
- `~1–4` soutenu : frappe, compteur, défilement → tics ou cliquet (voir les règles ci-dessous).

Les pics marquent le *maximum du mouvement* ; l’impact audible va généralement à l’**arrivée** : le pic ou 1 à 3 images après. Les fondus flous masquent le vrai instant : vérifiez avec les images zoomées.

**Extraction de l’identité (à noter avant de choisir un son) :**
- Marque : nom, produit, promesse (lire le texte à l’écran), logo ou mascotte.
- Palette : dominante (crème + bleu électrique → propre, amical, moderne), contraste, dégradés.
- Typographie : géométrique arrondie = douce ; condensée ou anguleuse = technique ou éditoriale ; à empattements = luxe ou éditorial.
- Langage du mouvement : courbes (fluides → whoosh doux), rebond (→ pop, plink), flou (→ aérien), coupe franche (→ impact).
- Rythme : les coupes par seconde fixent la densité. Rapide = moins de couches par événement ; lent = laissez les queues s’épanouir.
- Public et canal : SaaS B2B, grand public, enfants, luxe, outil développeur ; haut-parleur de téléphone ou cinéma.

## 4. Étapes 3 et 4 : les règles (image → son)

Choisissez **une seule tonalité** par vidéo (par défaut pentatonique majeure de ré : D E F# A B). Tous les sons accordés l’utilisent, ainsi les chevauchements ne jurent jamais. La transposition se fait via la palette (`transpose`, en demi-tons).

| Ce que fait l’image | Son | Notes |
|----------------------|-------|-------|
| Début, texte qui apparaît | souffle `whoosh` doux + `bell` grave (tonique) | -34 / -23 dB |
| Un mot, une pastille, un élément surgit | `pop` + `detent` (même note) + petit éclat `bell` aigu | les notes montent la gamme au fil de la vidéo |
| Mascotte ou icône apparaît | `pop` + `bell` + éclat une quarte ou quinte plus haut | |
| Zoom traversant, balayage plein écran | `whoosh` montant (pic ≈ 80 %) finissant à la coupe + accord `reverse:true` *finissant* à la coupe + `thump` + `detent` **sur** la coupe, puis `chord` qui s’épanouit | transition en 3 parties |
| Frappe au clavier | `typed` (un mot) ou `text_burst` (une phrase) : tics doux + « verrou » montant detent + bell à la dernière lettre | hauteur plus haute à chaque mot |
| Liste ou mots qui défilent | `whoosh` court (≈0,3 s, 1,5→3,5 kHz) 100 ms avant le changement | -35 dB |
| De nombreux petits éléments | suite de `plink` montant la gamme, panoramiques selon la position | N éléments = N plinks (« sept applis » → 7) |
| Le curseur bouge | `whoosh` ou `gliss` discret suivant la trajectoire ; `detent` au clic ; `detent` plus grave à la prise ; `detent` + `chord` au dépôt | |
| Progression ou compteur 0→100 % | `progress` (cliquet qui accélère avec la vraie courbe) finissant par 2 cloches montantes | donnez les vrais points `[t, pct]` |
| Révélation du logo | `ratchet_decel` (clics qui ralentissent) → **clic de verrouillage** à la révélation + `chord` chaud (add9) + éclats | la signature de la marque |
| Ancienne méthode / négatif / « avant » | plus grave, plus sec, `paper`, `tock` au lieu de cloches | le contraste rend la solution plus lumineuse |
| Carton final / crédits | un `pop` et une petite `bell`, rien de plus | |

**Règle de densité :** un événement principal par changement *significatif*, pas par pixel. Si deux choses arrivent à moins de 80 ms, sonorisez la plus visible et faites de l’autre un tic discret. Le silence est un élément de design : laissez 0,3 à 0,8 s de queues seules après les gros impacts.

**La couche de profondeur** (`"layer":"depth"`) : `tock`, `bloom`, `pulses` chauds et graves (≥ 90 Hz) sous les moments forts. C’est ce qui donne de la « profondeur » au lieu d’un son « jouet ». Ajoutez-la en v2 ou dès que l’utilisateur demande de la profondeur ou du corps.

## 5. Étape 5 : écrire `events.json`

Structure : `{"meta":{"duration":..., "palette":"soft_gear","seed":2026}, "pad":{...}, "events":[...]}`.
Copiez `examples/clyro/events.json` et adaptez : il contient tous les types d’événements. Pour un premier brouillon à partir des pics : `python scripts/draft_events.py work/analysis/analysis.json --out work/events.json` (minutage seul ; **vous devez** ensuite réécrire chaque événement selon ce que vous avez vu, le brouillon ne distingue pas un clic d’une coupe).

Champs communs : `t` (s), `fx`, `db`, `pan` (-1..1 ou `[de,à]` pour un balayage), `rv`/`rs` (envoi vers réverbération longue ou courte, 0..1), `layer` (`main`/`depth`), `reverse` (`t` est alors l’instant de **fin**), `skip`, `_c` (commentaire). Liste complète des paramètres et niveaux dans `references/event-catalog.md`.

**Carte des niveaux (dB avant mastering, ensuite amenés au LUFS cible) :**
éclats -36..-30 · tics clavier -29..-24 · clics d’engrenage -29..-18 · pops -27..-19 · cloches -34..-22 · accords -29..-22 · whooshes -36..-17 (grande transition -18) · impacts -25..-17 · tocks graves -37..-25 · nappe `pad_db` -23.
Les grands moments (transition, nuage qui avale l’écran, verrou du logo) dépassent les tics d’environ **6 à 10 dB**, pas de 20.

**La nappe** (`pad.chords`, `pad.level`) : 3 à 4 notes tenues qui changent de couleur à chaque section (p. ex. Dadd9 → Bm7 pour l’« ancienne méthode » → Gadd9 → retour à Dadd9 pour le logo). Les points `gate` enchaînent les accords ; `level` enfle avec le récit (maximum aux transitions et au logo, bas sur les plans fixes). C’est le liant.

## 6. Étapes 6 à 8 : rendu, vérification, mastering

```bash
python scripts/render.py --project work/events.json --palette soft_gear --out work/raw.wav
python scripts/master_mux.py --raw work/raw.wav --out-wav work/final.wav          # measure first, no video
python scripts/verify.py work/final.wav --analysis work/analysis/analysis.json --png work/qa.png
# when happy:
python scripts/master_mux.py --raw work/raw.wav --video input.mp4 --out-wav out/final.wav --out-video out/video_with_sound.mp4
```
`master_mux.py` mesure le LUFS intégré, applique le gain vers la cible de la palette (défaut **-16,5 LUFS**), un limiteur sûr en crête vraie à -1,5 dBFS, écrit un WAV 24 bits/48 kHz et multiplexe en AAC 256k en **copiant le flux vidéo**. N’utilisez `--lufs -14` que si l’utilisateur veut plus fort pour les réseaux (usage, pas règle).

**Liste de contrôle (verify.py affiche des alertes ; **regardez** aussi `qa.png`) :**
- Volume à ±1 LU de la cible ; crête vraie ≤ -1,5 dBFS ; LRA ≤ ~8 LU.
- Équilibre : 80–300 Hz ~ -5 dB, 300–1k ~ -4, 1–4k ~ -7, 4–12k ≤ -18 (doux !). Au-dessus de -12, 4–12k paraîtra agressif.
- Presque rien sous 80 Hz (inaudible au téléphone, mange la marge).
- Gros impacts ≤ ~10 dB au-dessus de la moyenne des tics.
- Écarts son/mouvement majoritairement dans ±50 ms. Exception voulue : les sons de verrouillage après la frappe.
- Les 0,9 dernières secondes s’éteignent proprement (automatique).

Faites ensuite l’autocontrôle de la section 3 de `references/craft.md`.

Corrigez la feuille (niveaux, minutage) ou la palette, puis relancez. Un rendu prend ~3 s : itérez librement.

**Leçons apprises (ne répétez pas ces erreurs) :**
1. La réverbération peut devenir plus forte que le son direct sans qu’on le remarque (1er rendu Clyro : effet −20 dB RMS contre direct −33 dB → boueux). Gardez `long_wet ≈ 1.0`, `short_wet ≈ 0.75` et vérifiez le spectre.
2. Sept plinks brillants + accord + réverbération ont créé un pic de +9 dB. Quand les événements se groupent, baissez chacun de 3 dB.
3. Une nappe trop discrète ne sert à rien (−47 dBFS) ; à `pad_db -23` elle lie sans s’entendre comme une musique.
4. Le limiteur est un filet : si `verify` montre plus de 2 dB de réduction, baissez plutôt les événements les plus forts.
5. Les plinks aigus paraissent plus forts que mesuré : restez ≤ -26 dB.

## 7. Étape 9 : vocabulaire d’itération

| L’utilisateur dit | Faites |
|-----------|----|
| « plus doux / plus calme » | `main_gain_db -2..-3`, 20 % de tics en moins, `master.lp` à 12–13 kHz |
| « moins aigu / brillant / enfantin » | transposer −2..−5, `bright` 0.7, supprimer les éclats |
| « plus de profondeur / corps / chaleur » | ajouter des événements de profondeur (voir `layer:"depth"` dans Clyro), `depth_gain_db +2` |
| « plus premium / cinéma » | `long_rt` plus long, moins d’événements, plus d’ampleur aux moments clés, `premium_dark` |
| « plus détaillé / riche » | tics à chaque texte, plink par élément, seconde couche d’éclats |
| « plus mécanique / tactile » | `mechanical_tech`, augmenter `wood` |
| « trop fort / trop faible » | `--lufs` ; pas en poussant des événements hors des règles |
| « ce moment sonne faux » | zoomer à cet instant, déplacer l’événement, relancer |

Gardez chaque version en `vN` et dites précisément ce qui a changé ainsi que le volume mesuré.

## 8. Cas particuliers

- **La vidéo a déjà du son :** remplacez-le et dites-le. S’il contient une **voix off**, demandez la piste propre ; mixez-la devant, baissez les effets de 4 dB, évitez 1–4 kHz (ou atténuez-les pendant la parole). Pour une musique à conserver, demandez la piste séparée ; ne devinez pas.
- **Vidéo longue (> 60 s) :** `--sheet-fps` plus bas (0,5–1), travailler par section, **une seule tonalité**, varier la nappe, réutiliser le même son pour la même action.
- **Vertical / réseaux (9:16) :** coupes plus denses → moins de couches ; cible -14..-16 LUFS ; soignez les 0,5 premières secondes.
- **Sans interface, images de cinéma ou de produit :** `whoosh`, `thump`, `chord`, `premium_dark` ; pas de tics de clavier.
- **Coupes très rapides (> 3/s) :** seule la plus forte reçoit un son de transition.
- **Vidéo en boucle :** `"end_fade": false` dans `meta`, finir la nappe sur l’accord initial, aucun impact dans les 0,3 dernières secondes.
- **Autre tonalité ou ambiance :** changez `transpose` dans la palette, pas chaque note.
- **Palette personnalisée :** copiez un fichier de `palettes/`, modifiez ses champs (voir `references/identity-recipes.md`) et passez son chemin à `--palette`.

## 9. Ce qu’on dit à l’utilisateur à la fin (brièvement, dans sa langue)
1. L’identité comprise (1 ligne) et la métaphore sonore construite (1 ligne).
2. 3 à 5 moments clés et leur sonorité.
3. Des faits mesurés : volume, crête, ce que vous avez évité (<90 Hz).
4. Les fichiers livrés (vidéo avec son + WAV) et une proposition d’ajustement précise.

Ne prétendez pas avoir « écouté ». Vous avez vérifié par mesures et analyse du minutage : dites-le si on vous le demande.

## 10. Sécurité et licences
Tous les sons sont générés mathématiquement (sans échantillons) : aucune licence tierce à suivre. N’intégrez pas les slogans de la marque dans les noms de sons. N’écrivez jamais de jetons ni d’identifiants dans les événements, palettes ou documents.

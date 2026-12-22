# Comment l’exemple a été fait

**D’un guide théorique de 63 Ko et d’une publicité muette de 17 secondes à une compétence IA réutilisable : résumé de la vraie séance de travail.**

## Le résultat en chiffres

| | |
|---|---|
| Source | publicité produit de 17,48 s · 1276×718 · 30 i/s, sans audio utile ([`source_silent.mp4`](../../../../examples/clyro/source_silent.mp4)) |
| Résultat | [`result_v2_with_sound.mp4`](../../../../examples/clyro/result_v2_with_sound.mp4) : flux vidéo copié intact, nouvel audio |
| Événements | 110 événements sonores (≈ 75 principaux + 35 de profondeur), une tonalité, une nappe |
| Volume | −16,5 LUFS intégré · LRA ≈ 6 LU · crête vraie −1,7 dBFS |
| Synchro | les attaques tombent à ±50 ms des pics de mouvement (les verrous après frappe sont volontairement plus tardifs) |
| Temps de rendu | ≈ 3 secondes sur un processeur de portable |

## Le parcours en sept étapes

### 1 · Partir de la théorie, pas de préréglages
La séance a commencé avec un long guide de sound design ([`sound-design-guide-ar.md`](../../../guides/sound-design-guide-ar.md)) et une consigne : *comprendre l’idée, puis chercher davantage autour de ce qu’enseigne ce guide.* La recherche a ajouté trois choses décisives : les principes **« concevoir le son à partir du mouvement »** de la conférence *Designing Sound* d’Apple, le **minutage audio à l’image près** tel qu’il se fait dans Remotion, et les **usages de volume** pour les vidéos courtes (−14…−16 LUFS, crête ≤ −1 dBFS ; une convention, pas une règle).

### 2 · Obtenir la métaphore, pas les spécifications
L’utilisateur n’a pas parlé de fréquences. Il a dit en substance : *comprends d’abord la marque, puis fais des sons très doux, confortables, style 2026, fluides, qui se chevauchent, « comme si tu tournais un engrenage neuf, mécaniquement parfait ».* Cette phrase est devenue le brief et l’origine de l’**étape d’entretien** : on décrit un son par des *objets et des ressentis*, l’IA doit donc demander l’objet.

### 3 · Lire la vidéo comme une partition
Sans rien entendre, l’IA a construit une « partition » de l’image :
1. planches toutes les 0,5 s pour comprendre l’histoire ;
2. **énergie de mouvement image par image** pour trouver les instants exacts (une coupe franche ≈ 100, un élément qui se pose ≈ 10, un changement de texte ≈ 3) ;
3. montages zoomés (10 images autour d’une seconde) pour trancher les cas ambigus, comme une pastille bleue qui *grandit* jusqu’à l’écran, sans coupe.

Identité lue : crème et bleu électrique, police arrondie, mascotte nuage, cartes vitreuses → *amical, moderne, calme*.

### 4 · Concevoir un petit langage sonore
Une tonalité (pentatonique de ré majeur) pour que tout chevauchement soit consonant, et une grammaire :

| Image | Son |
|---|---|
| un élément apparaît | pop doux + detent de bois + petit éclat de verre |
| mot tapé | tics discrets → clic de « verrou » montant (un degré de plus par mot) |
| transition plein écran | whoosh montant → accord inversé qui *finit* sur la coupe → impact d’oreiller |
| chargement 0→100 % | cliquet qui accélère comme le compteur |
| logo | cliquet décéléré → **verrou** sur l’image de révélation → accord Dadd9 chaud |
| l’ancienne méthode (facture) | plus grave, plus sec, papier : le contraste éclaire la solution |
| liant | une nappe qui change d’accord par section et enfle aux transitions |

### 5 · Rendre → mesurer → corriger
Tout est synthétisé avec NumPy/SciPy. Le premier rendu semblait bon sur le papier et a échoué aux mesures, d’où la vérification intégrée à la compétence :

| Constat | Correction |
|---|---|
| réverbération *plus forte que le son direct* (−20 contre −33 dB RMS) | effet ramené à ≈ −8 dB |
| le moment « seven apps » bondissait de +9 dB | chaque plink −3 dB, accord −2 dB |
| nappe inaudible à −47 dBFS | remontée à −23 dB sous les événements |
| limiteur à plus de 2 dB | baisser les événements les plus forts |

Master final : gain vers −16,5 LUFS, limiteur à −1,5 dBFS, WAV 24 bits/48 kHz, AAC 256k avec le flux vidéo intact.

### 6 · Une phrase de retour a donné la v2
La réaction à la v1 : *« excellent »*, plus une demande précise : *ajouter de petits sons doux, différents du ton un peu haut, qui changent la profondeur.* → une **couche de profondeur** (`tock`, `bloom` et pulsations ≥ 90 Hz) sous les moments clés. La bande 80–300 Hz est passée de −6,3 à −4,4 dB avec des aigus un peu plus bas : plus chaud, pas plus fort.

### 7 · En faire un produit
Le script ponctuel est devenu un **moteur à feuilles d’événements** : `events.json` (quoi et quand) + une **palette** (la voix de la marque) → rendu. Puis le guide, les questions, les recettes et le mode d’emploi ont été écrits pour qu’une autre IA répète le processus sur *n’importe quelle* vidéo muette. Enfin le projet a reçu son identité : **Resolui**.

## Ce qu’il faut retenir

1. **Demander une métaphore**, pas des paramètres.
2. **Regarder d’abord** : pics et images avant tout son.
3. **Une tonalité, une grammaire**, peu de voix, attaques douces.
4. **Tout mesurer** : ne jamais livrer sans mesure.
5. **Itérer avec une phrase concrète** et garder les versions.

### Modèle de prompt qui reproduit cette méthode
> *Voici une vidéo muette et notre guide de sound design. Comprends d’abord l’identité à partir des images. Puis conçois un son doux, confortable, actuel, fluide, comme **[votre métaphore]**. Synchronise-le au mouvement, masterise à −16,5 LUFS et donne-moi la vidéo sonorisée plus le WAV.*

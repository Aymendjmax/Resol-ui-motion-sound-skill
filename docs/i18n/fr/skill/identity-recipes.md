# Recettes d’identité : de la marque au son

À utiliser après avoir *regardé* la vidéo. Prenez la ligne la plus proche, partez de sa palette, puis adaptez aux détails donnés par l’utilisateur. Chaque ligne est un point de départ, pas une règle.

## 1. Matrice rapide
| Identité | Palette | Tonalité (depuis ré) | Densité | Accords de nappe | Moment signature |
|---|---|---|---|---|---|
| IA / SaaS amical, crème et bleu (référence Clyro) | `soft_gear` | D (0) | fluide | Dadd9 → Bm7 → Gadd9 → Dadd9 | les mots montent ; logo = verrou à cliquet |
| Fintech / banque / confiance | `glass_minimal` | F (+3) | calme | Fadd9 → Dm7 | transaction réussie = deux cloches montantes |
| Productivité / notes / agenda | `glass_minimal` | E (+2) | calme à fluide | Eadd9 → C#m7 | case cochée = un detent doux et un éclat |
| Santé / bien-être / méditation | `glass_minimal` + `master.lp 11000` | C (−2) | calme | Cadd9 → Am7 | longues nappes, presque aucun tic |
| Appli grand public / sociale / enfants | `playful_pop` | G (+5) | riche | Gadd9 → Em7 | pops à glissé montant, suites de plinks |
| Jeux / outils créatifs / musique | `playful_pop` + `wood 1.0` | A (+7) | riche | Aadd9 → F#m7 | épanouissement à la révélation |
| E-commerce / place de marché | `soft_gear` (+2 plinks) | D / E | fluide | Dadd9 | « ajouter au panier » = detent + chord ; articles = plinks |
| Outils développeur / CLI / API / infra | `mechanical_tech` | D (0) | fluide, précis | Dsus2 | frappe = text_burst, déploiement = cliquet de progression |
| Agent IA / automatisation / futuriste | `mechanical_tech` + montées gliss | D (0) | fluide | Dadd9 | montée `gliss` avant chaque révélation |
| Luxe / automobile / SaaS cinéma | `premium_dark` | A (−5) | calme | Am(add9) → Fmaj7 | un grand bloom lent par scène |
| Immobilier / voyage / art de vivre | `glass_minimal` | F (+3) | calme | Fmaj7 | whoosh + accord doux à chaque scène |
| Écran d’événement / conférence | au choix, `lufs −18` | selon la marque | calme | selon la marque | éviter le grondement <90 Hz |
| Actualité / éditorial / données | `mechanical_tech` (sec) | D | calme | aucune ou très basse | compteurs = `progress`, graphiques = un plink par barre |

## 2. Lire l’identité et la traduire en paramètres
| Indice visuel | Sens | Paramètre |
|---|---|---|
| Police arrondie, fonds pastel ou crème | amical, doux | `bright 0.9–1.0`, `wood 0.5–0.7`, queue assez longue |
| Bleu électrique ou violet saturé | moderne, énergique | pentatonique majeure, éclats permis |
| Noir et or, empattements, fondus lents | luxe | transposer −3…−6, `bright 0.5–0.7`, `long_rt 3`, moins d’événements |
| Chasse fixe, terminal | développeur | `mechanical_tech`, `text_burst` pour la frappe |
| Rebonds, autocollants, émojis | ludique | `playful_pop`, plinks, queue courte |
| Fort flou / profondeur de champ | aérien | plus de `whoosh` doux, plus de réverbération |
| Coupes franches / glitch | percutant | thump + detent, `long_wet` ↓, peu d’inversé |
| Mascotte / personnage | personnalité | donnez-lui une *voix* : un motif de 2 notes (pop + bell à la quinte) à chaque apparition |
| Longs compteurs / tableaux de bord | données | `progress` ; un son par indicateur qui se pose |

## 3. Construire une palette
Copiez `palettes/soft_gear.json` et modifiez :
| Champ | Effet | Plage / conseil |
|---|---|---|
| `transpose` | demi-tons, déplace tout l’univers tonal | −7…+7 (ré = référence) |
| `main_gain_db` / `depth_gain_db` | équilibre aigu / grave | −6…+3 |
| `depth_enabled` | retire la couche grave | false = aérien seul |
| `reverb.long_rt` / `long_wet` | longueur et quantité | rt 0,6–3,2 s, wet 0,5–1,2 (≥1,3 devient boueux) |
| `reverb.short_rt` / `short_wet` | pièce autour des tics | 0,15–0,35 / 0,5–0,9 |
| `pad_db`, `pad_lowpass` | niveau et noirceur de la nappe | −30…−20, 900–2200 Hz |
| `voice.wood` | choc des detents | 0,2 (verre) … 1,0 (tactile) |
| `voice.bright` | aigus des cloches et tics | 0,6 (sombre) … 1,4 (brillant) |
| `voice.bell_detune` | largeur stéréo des cloches | 0,0015…0,004 |
| `master.hp / lp` | filtrage | hp 50–60, lp 9,5–16 kHz |
| `master.lufs` | volume cible | −18 (cinéma) … −14 (réseaux) |

Passez-la avec `--palette path/to/my.json`. Les champs omis reprennent `soft_gear`.

## 4. Gammes (modifiez les notes dans la feuille, ou utilisez `transpose`)
| Ambiance | Gamme (depuis la tonique) | Accords de nappe |
|---|---|---|
| chaude, amicale, optimiste (défaut) | D E F# A B (pentatonique majeure) | Dadd9, Gadd9, Bm7 |
| aérienne, rêveuse | D E F# G# A B C# (lydien) | Dmaj9, Emaj7 |
| calme, un peu mélancolique | D E F A → pentatonique de si mineur B D E F# A | Bm7, Gmaj7 |
| tendue, élégante (cinéma) | A C D E G (pentatonique mineure) | Am(add9), Fmaj7 |

Ne mélangez jamais deux tonalités dans une vidéo. Les sections contrastées changent *l’accord de nappe et le registre*, pas la tonalité.

## 5. Exemples résolus
**A. « Démo fintech, fiable, calme, façon Apple. »** Palette `glass_minimal` (F). Accord doux à l’affichage du solde, un detent et un éclat par confirmation, 2 cloches montantes à « paiement réussi », aucun tic, `depth_gain_db −4`. ~-16,5 LUFS.

**B. « Réel pour un lanceur de jeux, fun, pour Instagram. »** `playful_pop` (+5), `master.lufs −14`, plinks à chaque carte retournée, ratchet_decel jusqu’au verrou du titre, `main_gain_db +1`, 9:16 → impact d’accroche à 0,3 s.

**C. « Configurateur d’électrique de luxe, profond et cinématographique. »** `premium_dark`, 6 à 8 événements, blooms de 3 s à chaque changement de couleur, `depth_gain_db +2`, `long_rt 3.0`, aucun éclat au-dessus de A5.

**D. « Lancement d’un outil CLI, précis, beaucoup de frappe. »** `mechanical_tech`, `text_burst` par commande, `progress` pour les installations, un verrou et un accord au logo, presque pas de réverbération.

## 6. À éviter
Des « dings » de notification à chaque mouvement · 3 tonalités ou plus · réverbération plus forte que le son direct · aigus au-dessus de 4 kHz dépassant une part de −18 dB · quoi que ce soit sous 80 Hz · le même timbre pour des actions différentes · un impact à chaque image d’un flou · suivre le *sens du texte* au lieu du *mouvement* · livrer sans mesurer.

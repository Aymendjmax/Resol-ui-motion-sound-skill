Le guide complet de conception et de création d’effets sonores pour les publicités UI et le motion design

Conception sonore de produits modernes · Motion design UI · Production audio

Version : 1.0
Langue : arabe
Objectif : apprendre à concevoir et créer des effets sonores à partir de zéro, et non se contenter de télécharger des effets prêts à l’emploi.

---

Sommaire

1. Quel domaine allons-nous apprendre ?
2. Comprendre la relation entre l’image et le son
3. Les bases du son à connaître
4. Les familles d’effets sonores
5. Les méthodes de création sonore
6. Créer du son par synthèse électronique Synthesis
7. Créer du son par enregistrement Foley & Field Recording
8. Construire le son en couches Sound Layering
9. Le traitement audio Audio Processing
10. Concevoir les mouvements sonores Whoosh & Sweep
11. Concevoir les sons des interfaces utilisateur UI Sound Design
12. Concevoir l’identité sonore d’un produit
13. Synchroniser le son et le mouvement Animation Sync
14. Outils et logiciels
15. Sources de sons gratuits
16. Licences et droits d’utilisation
17. Organiser une bibliothèque d’effets
18. Flux de travail complet pour produire une publicité
19. Exercices pratiques pas à pas
20. Mixage et exportation
21. Erreurs courantes
22. Plan d’entraînement à partir de zéro
23. Exercices pratiques
24. Critères d’évaluation du résultat
25. Glossaire
26. Liste de vérification finale
27. Références

---

1. Quel domaine allons-nous apprendre ?

Le domaine visé par ce guide associe plusieurs disciplines :

- Sound Design : conception des sons et création de leur identité.
- UI Sound Design : conception des sons d’interaction avec les interfaces.
- Product Sound Design : conception du son qui exprime la personnalité d’un produit numérique.
- Motion Graphics Sound Design : conception des sons qui accompagnent les mouvements, les transitions et les éléments animés.
- Foley : enregistrement de sons réalistes et utilisation de ceux-ci pour créer de nouveaux effets.
- Sound Synthesis : génération de sons électroniques à partir de zéro.
- Audio Post-production : traitement et mixage du son, puis préparation de celui-ci pour la vidéo finale.

Ces disciplines ne sont pas identiques, mais elles se recoupent dans la production d’une publicité numérique professionnelle.

1.1 Quel résultat voulons-nous obtenir ?

Imaginez une publicité pour une application :

- Le logo de l’application apparaît.
- Une carte se déplace depuis le côté de l’écran.
- L’utilisateur appuie sur un bouton.
- Une nouvelle fenêtre apparaît.
- Les chiffres des statistiques défilent rapidement.
- L’état d’un bouton passe de OFF à ON.
- Un message de réussite apparaît.
- La publicité se termine par l’apparition du logo.

Le but n’est pas d’ajouter un seul son à chacun de ces événements.

Il s’agit de concevoir un ensemble de sons cohérents, chacun ayant une fonction, une personnalité et un timing adaptés.

Par exemple :

Événement visuel| Idée sonore
Apparition du logo| Son court et distinctif de la marque
Apparition d’une carte| Pop doux évoquant le mouvement
Pression sur un bouton| Click ou Tap précis
Activation d’un Toggle| Tick ou Switch
Apparition d’une fenêtre| Léger Whoosh avec Pop
Compteur animé| Digital Ticks ou Data Blips
Opération réussie| Confirmation Tone
Transition entre les scènes| Sweep ou Transition
Disparition d’un élément| Reverse ou Soft Tail

Ce ne sont que des exemples ; aucune règle n’impose à chaque bouton d’émettre un son.

1.2 Qu’est-ce qui fait la qualité d’un son ?

Dans ce domaine, un bon son doit être :

1. Clair : il est identifiable sans avoir à monter beaucoup le volume.
2. Adapté : il reflète la nature du mouvement que nous voyons.
3. Cohérent : il appartient à la même identité sonore.
4. Court lorsque nécessaire : il ne domine pas la scène.
5. Bien synchronisé : il se produit au bon moment.
6. Non irritant : il ne devient pas fatigant à force d’être répété.
7. Propre : il ne contient ni parasites ni écrêtage involontaire.

Les recommandations d’Apple en matière de conception sonore soulignent l’importance d’un son adapté à l’esthétique du produit, clair et non irritant, et de l’utiliser avec parcimonie. Elles indiquent également que le silence est un élément important de la conception, et pas seulement une absence de son.

---

2. Comprendre la relation entre l’image et le son

Avant de créer un son, vous devez comprendre ce qui se passe visuellement.

2.1 Le son n’est pas une décoration

Le son remplit différentes fonctions :

Première fonction : Feedback

Informer le spectateur qu’un événement a eu lieu.

Exemple : un Click suit la pression sur un bouton.

Deuxième fonction : Emphasis

Souligner un événement visuel important.

Exemple : l’apparition d’une carte principale est suivie d’un léger Pop.

Troisième fonction : Movement

Donner au mouvement une impression de vitesse ou de direction.

Exemple : une courte Sweep suit le déplacement d’une fenêtre de gauche à droite.

Quatrième fonction : Personality

Donner une personnalité sonore au produit.

Exemple : une application financière peut utiliser des sons nets et précis, tandis qu’une application créative peut utiliser des sons plus ludiques.

Cinquième fonction : Hierarchy

Déterminer l’importance des éléments.

Il n’est pas logique que le son d’apparition d’un petit bouton soit équivalent à celui de l’apparition du logo de l’entreprise.

2.2 Commencez par analyser le mouvement

Lorsque vous regardez la publicité, demandez-vous :

- Quel élément s’est déplacé ?
- Est-il apparu soudainement ou progressivement ?
- S’est-il déplacé rapidement ou lentement ?
- S’est-il arrêté brusquement ou progressivement ?
- Y a-t-il eu une collision ou un contact ?
- L’élément est-il lourd ou léger ?
- Le mouvement est-il principal ou secondaire ?
- Avons-nous réellement besoin d’un son ?

Exemple :

Une carte apparaît par le bas et s’arrête au milieu de l’écran.

Analyse :

1. Début du mouvement : il faut une sensation de départ.
2. Pendant le mouvement : un Whoosh doux peut être nécessaire.
3. Au moment de l’arrêt : un léger Pop ou Tap peut être nécessaire.
4. Après l’arrêt : un Tail très bref peut être ajouté.

Il n’est pas toujours nécessaire d’utiliser les quatre couches.

2.3 Sound Map

Une carte sonore est un tableau qui relie les événements visuels aux sons.

Exemple :

Timing| Événement| Son| Priorité
00:00| Apparition du logo| Logo Sound| Élevée
00:01| Apparition du titre| Soft Pop| Moyenne
00:02| Transition de l’écran| Whoosh| Moyenne
00:03| Pression sur un bouton| Click| Élevée
00:04| Apparition de la carte| Pop + Tick| Moyenne
00:06| Animation des chiffres| Data Blips| Faible
00:08| Message de réussite| Confirmation| Élevée
00:10| Fin de la publicité| Logo Sound| Élevée

Cette carte évite l’arbitraire et aide à répartir les sons.

---

3. Les bases du son à connaître

Il n’est pas nécessaire d’étudier l’ingénierie du son à l’université avant de commencer, mais certains concepts fondamentaux auront une incidence directe sur la qualité de votre travail.

3.1 Frequency — fréquence

La fréquence est le nombre d’oscillations de l’onde sonore par seconde ; elle se mesure en Hertz ou Hz.

En simplifiant :

- Basses fréquences : son grave.
- Fréquences moyennes : son plus clair et plus présent.
- Hautes fréquences : son aigu ou brillant.

Exemples approximatifs :

Plage| Impression courante
20–100 Hz| Très grave
100–300 Hz| Corps et ampleur
300–2000 Hz| Part importante de la clarté de nombreux sons
2000–6000 Hz| Détails et présence
6000–12000 Hz| Brillance et détails aigus
12000 Hz et plus| Air et détails dans les hautes fréquences

Ces plages sont approximatives et ne constituent pas des limites fixes pour chaque son.

Dans les effets UI, les fréquences moyennes et hautes peuvent être importantes pour faire ressortir les détails, tandis que les basses fréquences ne sont pas toujours utiles, en particulier sur les petits haut-parleurs de téléphone.

3.2 Amplitude — amplitude

L’amplitude est liée à l’intensité du signal sonore.

Plus l’amplitude augmente, plus le niveau du signal s’élève, mais cela ne signifie pas nécessairement que le son est meilleur.

Un son trop fort peut être irritant ou entraîner du Clipping.

3.3 Decibel — décibel

L’unité dB sert à exprimer les niveaux sonores ou leurs variations.

Dans les logiciels numériques, vous verrez souvent le dBFS, une mesure du niveau du signal par rapport au niveau numérique maximal.

- 0 dBFS est la limite supérieure.
- Les valeurs négatives indiquent un niveau inférieur.
- Le dépassement de la limite numérique entraîne du Clipping.

3.4 Waveform — forme d’onde

L’onde est une représentation visuelle de la variation du signal sonore au fil du temps.

Parmi les formes de base :

- Sine Wave : onde douce et simple.
- Square Wave : onde riche en harmoniques qui donne une tonalité numérique ou aiguë.
- Sawtooth Wave : onde riche en harmoniques.
- Triangle Wave : similaire à l’onde sinusoïdale, mais avec un contenu harmonique différent.
- Noise : signal non périodique contenant un large éventail de composantes fréquentielles.

Ces formes sont importantes pour générer des sons électroniques.

3.5 Envelope — enveloppe sonore

L’enveloppe décrit l’évolution du niveau sonore dans le temps.

L’un des modèles les plus connus est l’ADSR :

- Attack : temps nécessaire au son pour atteindre son niveau maximal.
- Decay : baisse du niveau maximal jusqu’au niveau de maintien.
- Sustain : niveau sonore pendant la durée de l’événement.
- Release : temps nécessaire au son pour disparaître après la fin de l’événement.

Exemple :

Un Click bref peut avoir un Attack très rapide et un Release court.

Un son de fenêtre électronique peut avoir un Attack rapide et un Release légèrement plus long.

3.6 Transient — attaque

Le Transient est la première partie rapide du son, qui aide souvent à marquer le moment où il se produit.

Par exemple :

- Début d’un clic.
- Petit coup.
- Petit choc.
- Début du son d’une touche.

Si le son est trop doux et que son Transient n’est pas bien marqué, il peut manquer de définition.

S’il est trop aigu, il peut devenir irritant.

3.7 Timbre — timbre

C’est ce qui différencie deux sons même lorsqu’ils ont à peu près la même fréquence et le même niveau.

Le son peut être :

- Métallique.
- Vitreux.
- Plastique.
- Doux.
- Numérique.
- Aérien.
- Boisé.
- Mécanique.

Le choix du timbre est l’un des éléments les plus importants pour créer l’identité d’un produit.

3.8 Pitch — hauteur tonale

Le Pitch correspond à la sensation que le son est plus aigu ou plus grave.

Augmenter le Pitch peut donner au son un caractère plus petit, plus léger ou plus aigu ; le diminuer peut le rendre plus grave ou plus lourd.

Mais l’effet dépend du matériau d’origine et de la méthode de traitement.

3.9 Duration — durée

La durée est un élément fondamental de l’identité d’un effet.

Un même son peut paraître :

- Rapide et direct lorsqu’il est bref.
- Doux lorsqu’il se prolonge un peu.
- Lourd lorsqu’il possède une longue traîne.
- Tendu lorsqu’il monte progressivement puis s’interrompt.

Il n’existe pas de durée uniforme pour tous les effets.

---

4. Les familles d’effets sonores

Voici les principales familles de sons dont vous aurez besoin pour les publicités de logiciels et d’applications, ainsi que pour le motion design.

4.1 Click / Tap / Tick

Sons très courts qui signalent une interaction ou un contact.

Utilisation :

- Pression sur un bouton.
- Clic sur un élément.
- Activation d’une option.
- Sélection d’un élément.
- Confirmation d’un choix mineur.

Caractéristiques possibles :

- Durée courte.
- Attaque claire.
- Corps sonore discret.
- Traîne limitée ou inexistante.

Différence approximative :

- Click : clic.
- Tap : contact plus doux.
- Tick : son précis évoquant un petit mouvement mécanique.

4.2 Pop

Son bref qui donne l’impression qu’un élément apparaît ou se dilate.

Utilisation :

- Apparition d’une carte.
- Apparition d’une fenêtre.
- Sortie d’un élément depuis un bouton.
- Apparition d’une notification.
- Déplacement d’un élément vers sa position.

Un Pop peut être :

- Doux.
- Plastique.
- Numérique.
- Aérien.
- Légèrement grave.

4.3 Confirmation Sounds

Sons qui confirment la réussite ou l’achèvement d’un événement.

Utilisation :

- Réussite d’une opération.
- Enregistrement d’un fichier.
- Fin d’un téléversement.
- Activation d’un paramètre.
- Réussite d’une connexion.

Le son peut être une note ou deux notes brèves.

L’important est qu’il soit clair et distinct des sons de navigation ordinaires.

4.4 Whoosh / Sweep

Sons de mouvement et de transition.

Utilisation :

- Transition de scène.
- Mouvement d’une carte.
- Entrée d’un élément depuis le bord de l’écran.
- Sortie d’un élément.
- Mouvement de caméra.
- Déplacement rapide d’un titre.

Le son peut être :

- Air Whoosh.
- Digital Sweep.
- Soft Sweep.
- Reverse Sweep.
- Short Transition.

4.5 Mechanical / Detent / Latch

Sons qui donnent l’impression d’un mécanisme.

Utilisation :

- Toggle.
- Slider.
- Switch.
- Verrouillage d’une carte.
- Verrouillage ou déverrouillage d’un élément.
- Mouvement d’une interface à l’allure technique.

Ils peuvent être construits à partir de sons enregistrés ou de couches synthétiques.

4.6 Digital Blips

Sons électroniques brefs.

Utilisation :

- Changement des chiffres.
- Données.
- Statistiques.
- Apparition d’informations.
- Interfaces d’intelligence artificielle.
- Chargement.
- Mouvement des indicateurs.

Il peut s’agir d’une brève note ou d’une série de notes successives.

4.7 Data / Count-up

Sons qui accompagnent l’évolution des chiffres.

Exemple :

Un compteur passe de 0 à 1000.

Vous pouvez utiliser une série de Ticks ou de Blips dont la vitesse ou la hauteur change pendant le mouvement.

Ne faites pas nécessairement émettre un son à chaque chiffre ; cela pourrait devenir bruyant.

4.8 Air / Texture

Couches sonores légères qui ajoutent une sensation de mouvement ou d’espace.

Par exemple :

- Air.
- Soft Hiss.
- Subtle Noise.
- Texture.
- Light Rumble.

À utiliser avec beaucoup de précaution, généralement à faible niveau.

4.9 Reverse Sounds

Sons qui semblent attirer le mouvement vers un moment précis.

Ils sont parfois utilisés avant :

- L’apparition d’un logo.
- Une transition importante.
- La révélation d’un élément.
- Un impact visuel.
- Le début d’une scène.

Ils peuvent être produits en inversant un autre son ou en générant du Noise et une enveloppe de volume.

4.10 Logo Stings

Son bref qui représente la marque.

Ce n’est pas simplement un impact sonore puissant, mais une signature sonore reconnaissable.

Il peut être composé de :

- Une note.
- Un Pop.
- Un Digital Blip.
- Une couche aérienne.
- Un bref mouvement fréquentiel.

---

5. Les méthodes de création sonore

Il y a quatre méthodes principales à apprendre.

5.1 Synthesis — synthèse

Créer un son électronique à partir de zéro au moyen de générateurs sonores.

Convient à :

- Clicks.
- Blips.
- Tones.
- Digital Pops.
- Sweeps.
- Rises.
- Certains sons de mouvement.

5.2 Foley — enregistrement réaliste

Enregistrer des objets réels, puis les modifier.

Par exemple :

- Appuyer sur des boutons.
- Toucher du plastique.
- Ouvrir une boîte.
- Déplacer du papier.
- Percuter légèrement un objet.
- Toucher du verre.
- Manipuler une clé.

Un enregistrement de quelque chose d’ordinaire peut sembler inadapté au départ, mais après découpage, modification et traitement, il peut devenir un excellent effet numérique.

5.3 Sampling — utilisation d’échantillons

Utiliser un enregistrement existant, puis le modifier.

La source peut être :

- Une bibliothèque gratuite.
- Un enregistrement personnel.
- Un échantillon sous licence.
- Un son généré précédemment.

5.4 Layering — combinaison de couches

Combiner plusieurs sons pour en créer un nouveau.

Par exemple :

Click + Plastic Tap + Digital Tone = UI Click composé.

Cette méthode est très importante, car elle permet de créer un son personnalisé au lieu d’utiliser tel quel un fichier prêt à l’emploi.

---

6. Créer du son par synthèse électronique Synthesis

Cette étape vous apprendra à créer des sons même lorsque vous ne disposez d’aucun fichier audio prêt à l’emploi.

6.1 Outils de base

Le logiciel Audacity permet de générer :

- Tone.
- Noise.
- Chirp.
- Silence.
- Rhythm.
- Pluck.
- Certains types d’effets supplémentaires au moyen de Plugins.

Consultez la liste officielle des générateurs d’Audacity :

https://www.audacityteam.org/manual/generators/

6.2 Créer un Digital Blip

Objectif : une brève note numérique.

Méthode :

1. Ouvrez Audacity.
2. Créez un nouveau projet.
3. Ouvrez Generate, puis Tone.
4. Choisissez Sine pour commencer.
5. Sélectionnez une fréquence adaptée.
6. Réglez une durée courte.
7. Générez le son.
8. Coupez le début et la fin si nécessaire.
9. Utilisez un court Fade Out.
10. Essayez différentes fréquences jusqu’à obtenir le caractère qui vous convient.

Vous pouvez aussi utiliser Square ou Triangle, mais ces formes peuvent être plus
https://www.audacityteam.org/ https://www.reaper.fm/ https://www.blackmagicdesign.com/products/davinciresolve https://github.com/Robj1925/free-sfx-library https://kenney.nl/assets/interface-sounds https://kenney.nl/ https://freesound.org/ https://pixabay.com/sound-effects/ https://developer.apple.com/videos/play/wwdc2017/803/ https://www.acoustics.asn.au/conference_proceedings/AAS2025/papers/p125.pdf https://onlinelibrary.wiley.com/doi/10.1155/hbe2/5925146 https://pub.dega-akustik.de/ICA2019/data/articles/000354.pdf https://m2.material.io/design/sound/about-sound.html https://design.samsung.com/global/contents/one-ui/download/oneui_design_guide_eng.pdf https://www.audacityteam.org/manual/generators/ https://www.audacityteam.org/manual/menu-bar/generate/ https://www.audacityteam.org/manual/effects/noise-removal-and-repair/noise-reduction/ https://support.audacityteam.org/audio-editing/reducing-dynamic-range-compressor-limiter https://github.com/Robj1925/free-sfx-library https://kenney.nl/assets/interface-sounds https://freesound.org/ https://freesound.org/help/faq/ https://pixabay.com/sound-effects/
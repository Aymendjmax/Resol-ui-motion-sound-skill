# Le métier : comprendre le client et finir le son

À lire avant l’entretien puis avant la livraison. Les numéros entre crochets renvoient à `sources.md`. Les lignes sans numéro relèvent de la pratique de Resolui.

## 1. Comprendre le client

Un brief vague n’est pas une liberté créative [2]. Cernez ce que le client veut vraiment avant de choisir un son.

**À découvrir (d’abord dans la vidéo, puis demander seulement ce qui manque, 3 questions au plus) :**
- Essence : de quoi parle le produit, en une phrase ? [1]
- Émotion : que doit ressentir le spectateur ? [1]
- Esthétique : quels sons iraient avec l’image (cartoon, minimal, technique) ? [1][2]
- Rôle du son : porte-t-il la pièce ou accompagne-t-il musique et voix ? [2]
- Destination : où sera-t-elle diffusée, sur quels haut-parleurs ? [1][3]
- Références : s’il en a, 2 ou 3, et ce qu’il aime dans chacune [3].

**Quand les mots ne suffisent pas :** rendez les 3 à 4 secondes les plus importantes dans deux directions nettement différentes et laissez le client choisir. Essayer des styles sur l’image, c’est ainsi qu’on construit un guide de style commun [2].

**Lisez le retour, pas le vocabulaire.** « Trop enfantin » touche au registre et à la brillance ; « vide » peut toucher à la profondeur ou à la densité. Changez une chose par version et nommez-la.

**Reformulez le brief** en un court paragraphe avant un long rendu en cas d’ambiguïté.

## 2. Maîtriser le son de cette vidéo-là

**Trouvez le moment héros.** Décidez quel moment doit porter (logo, résultat, action principale). Tout autre son reste en dessous.

**Le silence fait partie du design** [1]. Utilisez le son avec parcimonie [1]. Le style visuel fixe le niveau de détail : une image épurée demande une piste légère, et trop de détails provoquent du masquage [2]. Écartez les sons que la musique couvrirait de toute façon [2].

**Faites sonner un mouvement comme un mouvement.** Une transition demande une sensation de profondeur et de déplacement, avec une enveloppe de passage ; l’aller et le retour doivent se distinguer [1].

**Résistez à la répétition.** Les sons récurrents ne doivent pas fatiguer [1]. Pendant une frappe rapide, baissez légèrement chaque touche [1].

**Synchronisation.** On remarque plus vite un son en avance qu’en retard : des essais de diffusion situent la détection vers 45 ms d’avance et 125 ms de retard, l’acceptabilité vers 90 ms et 185 ms [4]. Ce sont des limites de diffusion, pas un objectif. Visez l’image d’arrivée, restez dans ±50 ms et, dans le doute, soyez en retard d’une image plutôt qu’en avance. De petits décalages peuvent changer la sensation : essayez-les [1].

**Petits haut-parleurs.** Ceux des téléphones restituent mal le grave : filtrez l’inaudible et testez sur l’appareil visé [1].

**Volume.** La valeur par défaut (-16,5 LUFS, -1,5 dBTP) est proche du repère pour les formats courts en ligne : jusqu’à -16 LUFS et -1 dBTP [5]. La spécification d’une plateforme ou d’un client l’emporte toujours.

**Premium veut dire retenue.** Moins d’événements et des queues maîtrisées. Une réverbération plus longue ne convient à un moment clé que si sa queue s’est éteinte avant l’événement suivant.

## 3. Autocontrôle avant livraison
- Chaque son répond à « qu’est-ce qui l’a causé à l’écran ? »
- Le moment héros est clairement le plus fort, sans bondir.
- Couper une couche ferait perdre quelque chose ; sinon supprimez-la.
- Les queues ne brouillent pas l’événement suivant.
- Rien n’agresse après trois écoutes (demandez à l’utilisateur : vous mesurez, il écoute).
- Niveaux et écarts passent `verify.py`.

Demandez au client de vivre un moment avec les sons d’interface ou de notification répétés avant de les figer [1].

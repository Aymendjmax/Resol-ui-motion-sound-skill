# Banque de questions (ne demander que ce qui manque : 3 questions au plus, un seul message)

Principe : les gens décrivent **le son comme un objet ou un ressenti**, jamais avec des termes audio. Le brief gagnant du projet de référence tenait en une phrase : *« comme si vous tourniez un engrenage neuf, parfait, usiné : léger, doux, fluide ».* Obtenez cette phrase (ou une proche) en un aller-retour au plus.

Format : outil de choix cliquable s’il existe, sinon liste numérotée. Ajoutez toujours « ou décrivez-le à votre façon ». Demandez dans la langue de l’utilisateur. Ne demandez rien de ce qui se voit dans la vidéo.

## Q1 : l’objet (ressenti) *(presque toujours, sauf si une métaphore est donnée)*
« Si ce son était un objet, lequel serait le plus proche ? »
1. Engrenage neuf parfait, clics doux de bois et métal → `soft_gear`
2. Verre, gouttes d’eau, aérien → `glass_minimal`
3. Bonbons, bulles, rebonds → `playful_pop`
4. Velours, cinéma, luxe → `premium_dark`
5. (texte libre) « papier », « clavier », « piano », « tissu », « magie »

## Q2 : énergie et densité
« À quel point doit-il être chargé ? »
1. Calme, seulement les moments importants → densité ×0,5 (pas de tics ; garder transitions et logo)
2. Fluide, un son doux par mouvement (défaut) → comme la référence
3. Riche et vif, chaque détail sonne → tics à chaque apparition, plinks, éclats

## Q3 : profondeur / corps
« Léger et aérien, ou avec un grave chaud ? »
1. Léger et aérien seulement → `depth_enabled:false`
2. Un peu de chaleur dessous (défaut) → profondeur aux moments clés, `depth_gain_db 0`
3. Profond et cinéma → nombreux événements graves, `depth_gain_db +2`, bloom sous les transitions

## Facultatif (seulement si la réponse change les décisions)
- Où sera-t-il diffusé ? → volume cible (-14 réseaux, -16,5 défaut, -18 cinéma)
- Voix off ou musique ? → atténuation, garder 1–4 kHz libre, demander la piste
- Une référence aimée ? → la faire nommer ; l’associer à une palette et un réglage
- Adjectifs de marque (3 mots) → les utiliser comme liste de contrôle
- Doit-il paraître *neuf*, *fiable*, *fun*, *luxueux* ? → fun : transposer +3..+5 ; fiable : majeur sans dissonance ; luxueux : plus grave, queue longue

## Dictionnaire des métaphores
| Mots | Sens sonore | Palette / réglage |
|---|---|---|
| engrenage, mécanisme, usiné | clics indexés, cliquets qui verrouillent | `soft_gear` (défaut) |
| doux, soyeux, fluide | attaques lentes, passe-bas, queues chevauchées | `master.lp` 12–14 kHz, longue réverbération |
| verre, cristal | cloches inharmoniques, aigus aériens | `glass_minimal` |
| eau, gouttes | pops à glissé montant, whooshes liquides | `glass_minimal` + plus de `pop` |
| papier, tissu | rafales `paper`, queue sèche | sur mesure : wood↑ reverb↓ |
| clavier, frappe | `keytick`/`text_burst`, discrets | au choix |
| magie, scintillement | éclats, accords inversés, nappe qui enfle | `glass_minimal` + accords `reverse` |
| premium, cher | retenue, grave, longues queues, espace | `premium_dark` |
| ludique, enfants | registre aigu, pops, queue courte | `playful_pop` |
| tech, IA, futuriste | choc serré, montées gliss, pièce sèche | `mechanical_tech` |
| profond, chaud, cosy | couche grave, bloom, nappe basse | profondeur +2 |
| confortable, reposant | peu d’impacts, longue nappe, rien au-dessus de -26 dB dans les aigus | densité calme |

## Après la livraison : UNE seule question ciblée
Jamais « qu’en pensez-vous ? ». Proposez une étape concrète : *« plus de profondeur sous les transitions, ou des aigus plus doux ? »*
La v2 du projet de référence (la couche de profondeur) est née d’une phrase de l’utilisateur : « ajoutez de petits sons doux, différents du ton un peu haut, qui changent beaucoup la profondeur ».

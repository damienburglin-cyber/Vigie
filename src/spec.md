# Vigie — dossier produit (source de vérité)

Toute personne ou tout agent qui modifie Vigie lit ce dossier d'abord et le met à jour avant de republier.

## 1. Le besoin

Damien habite à Wolfersdorf (Haut-Rhin, 300 m). Il veut être prévenu plusieurs jours à l'avance pour :
- **Gel** : couper les arrivées d'eau exposées, qui gèlent vers -10 °C. Il veut voir venir les épisodes froids dès -5 °C pour anticiper.
- **Chaleur** : savoir quand fermer les volets et fenêtres, et quand ouvrir pour faire entrer l'air frais.
- **Vent** : sa chatte a peur du vent. Ce sont surtout les rafales qui comptent. Le but est de l'isoler à temps dans un coin où elle se sent bien.

## 2. Règles de calcul (températures et vent RÉELS, jamais le ressenti)

Données horaires Open-Meteo, 14 jours, fuseau Europe/Paris. Pour aujourd'hui, seules les heures à venir comptent.
- Gel : min du jour ≤ `cold` (-5) → « Grand froid » ; ≤ `cut` (-10) → « Couper l'eau ». On affiche les heures sous le seuil et on conseille de couper la veille au soir.
- Chaleur : max ≥ `hot` (28) → « Chaud » ; ≥ `wave` (33) → « Canicule ».
  - Fermer : première heure entre 6 h et 14 h où il fait ≥ `fresh` (22) dehors.
  - Ouvrir : de 17 h jusqu'à 7 h le lendemain, première heure où il fait < `fresh` ; refermer à la première heure du lendemain matin (après 4 h) où il repasse ≥ `fresh`. Si la nuit ne descend jamais sous `fresh` : nuit chaude, rester fermé.
- Vent : rafales ≥ `gust` (40) ou vent moyen ≥ `wind` (20) → « Venteux » ; rafales ≥ `strong` (60) → « Fortes rafales » ; ≥ `storm` (80) → « Tempête ». On donne la plage horaire et l'heure du pic. Dès que les rafales atteignent `gust` (40), la carte conseille de rentrer la chatte (choix de Damien, 25/11/2026).
- Épisode : jours consécutifs de même type fusionnés en une carte. Niveau et valeur extrême = le pire jour.
- Confiance : J0-J2 fiable, J3-J6 probable, J7+ tendance.

## 2 bis. Arrosage (saison : 15 avril → 15 octobre)

Plantes grasses et albizia en pleine terre (confirmé par Damien le 25/11/2026). À confirmer : albizia installé depuis plus de 3 ans ; « le reste » = pots et massifs.
- Réserve d'eau du sol par groupe (mm), jour après jour : + pluie − kc × ET0 (évapotranspiration FAO d'Open-Meteo), plafonnée à `cap`. Départ : plein il y a 14 jours (`past_days=14`), ou plein le jour où Damien touche « Arrosé aujourd'hui » (localStorage `vigie-watered`, avec Annuler).
- Paramètres (estimations de jardinier, pas des mesures) : plantes grasses (pleine terre) cap 25, kc 0,3, arroser à ≤ 3 mm, 10 jours mini entre deux arrosages, matin seulement ; albizia cap 60, kc 0,6, à ≤ 15, 5 jours mini, 20 à 30 L au pied ; le reste cap 20, kc 0,8, à ≤ 5, 1 jour mini.
- Premier jour (aujourd'hui → J+13) où la réserve passe sous le seuil, sauf si la pluie du lendemain suffit (≥ 3 / 8 / 4 mm) : c'est le prochain arrosage.
- Heure : entre le lever du soleil et 2 h après ; sauf plantes grasses, aussi le soir dès la première heure ≥ 19 h à ≤ 26 °C. Si max ≥ 28 °C : jamais entre 11 h et 18 h.

## 3. Écrans (1.0, refonte sobre ; détail et décisions dans design/refonte/)

1. Deux onglets : « Aujourd'hui », « 14 jours » ; réglages derrière la roue dentée. Choix Wolfersdorf, Paris, Brest en haut.
2. Aujourd'hui : température, ciel en mots et en icône ; vent (moyen, rafales, direction), pluie (mm et risque sur 24 h), ressenti et min/max ; à faire ; conseil ; graphique 24 h (température, risque de pluie, vent) ; arrosage en saison ; à venir sur 7 jours.
3. 14 jours : tableau jour, ciel, min, max, pluie, rafales ; jaune = action ; après J+7 « tendance » ; toucher un jour = matin, après-midi, soir, nuit.
4. Actions, alertes, arrosage, couleurs : Wolfersdorf seulement. Paris et Brest informatifs.
5. Marmotte : petite icône (actions, icône d'app, notifications).
6. Notifications : une le matin (météo + à faire + conseil), le soir si une action, plus l'annonce d'un nouvel épisode (J+1 à J+7). Textes courts, tutoiement.
7. Le fond suit le temps de la ville choisie. Retirés : ciel animé, carrousel, onglets Jour/Semaine, frise, graphique min/max 14 jours.

## 4. Technique

- Une seule page HTML, Open-Meteo sans clé, Inter (Google Fonts). Wolfersdorf avec `past_days=14` (arrosage) ; Paris et Brest en un seul appel ; 14 jours partout.
- Dernières prévisions gardées sur le téléphone ; ouverture hors ligne par sw.js. Hébergée sur GitHub Pages.
- Source `src/template.html` + ce dossier, assemblés par `python3 src/build.py` en `index.html`. Pages de test : `python3 src/make_tests.py`. Notifications : `python3 -m unittest discover notify`.

## 4 bis. Notifications

- `notify.yml` lance `notify/notify.py` la nuit (matin) et l’après-midi (soir), tôt exprès car GitHub retarde de plusieurs heures ; ntfy remet à 7 h et 18 h, heure de Paris.
- Matin : toujours une météo du jour (ciel, min/max, vent, pluie, à faire ou conseil). Soir : seulement s'il faut couper l'eau ou rentrer la chatte. Épisode nouveau ou aggravé entre J+1 et J+7 : une annonce.
- ntfy (canal secret `NTFY_TOPIC`), icône marmotte sur Android, boutons « Ouvrir » et « 14 jours ». Mêmes règles que l'app, seuils par défaut.

## 5. Décisions ouvertes

- Orientation des façades : pour dire quel côté fermer selon l'heure du soleil.

## 6. Journal

- 0.1.0 · 25/11/2026 · première version : alertes gel, chaleur, vent, graphique 14 jours, détail horaire, seuils réglables, cache hors ligne.
- 0.1.1 · 25/11/2026 · passe design : grille « 10 prochains jours » (10 jours × gel/chaleur/vent, couleur + symbole + valeur, ouvre le jour), libellés clarifiés, étiquette de fiabilité explicite, chevron sur les jours, clavier avec signe moins pour les seuils de gel, « Annuler » après retour aux seuils d'origine, état sans données, graphique plus lisible, toast et barre d'état lisibles en sombre. Règles de calcul inchangées. Conseil « rentrer la chatte » dès les rafales de vigilance (40 km/h), plus seulement à 60.
- 0.1.2 · 25/11/2026 · grille passée à 10 jours (icônes de ligne, valeurs sans « ° », jours 8 à 10 plus pâles = tendance).
- 0.1.3 · 25/11/2026 · bascule d'onglet plus rapide (0,26 s sans rebond au lieu de 0,75 s).
- 0.1.4 · 25/11/2026 · onglet Jours : jour en alerte encadré à la couleur du pire niveau (fond teinté si action), étiquettes « ! / !! », seules les valeurs hors seuil en couleur et en gras.
- 0.2.0 · 25/11/2026 · arrosage d'été : réserve d'eau par groupe (plantes grasses, albizia, le reste), prochain arrosage et heure idéale, bouton « Arrosé aujourd'hui ».
- 0.2.1 · 25/11/2026 · plantes grasses en pleine terre : réserve plus grande, 10 jours mini entre deux arrosages.
- 0.3.0 · 25/11/2026 · nouveau thème « vigie » : en-tête ciel qui reflète l'état du moment (calme, gel, couper l'eau, chaleur, vent, arrosage) avec décor animé discret, papier froid et accent vert sapin, Barlow Condensed pour les titres et chiffres, jumelles pour Anticiper, sombre « nuit » retravaillé, animations courtes (cartes, grille, graphique, jours, jauges, toucher, actualisation). Règles de calcul, seuils et arrosage inchangés.
- 0.3.1 · 25/11/2026 · notifications ntfy matin et soir via GitHub Actions (anticipation à 7 jours, rappels du jour, arrosage en saison).
- 0.4.0 · 26/11/2026 · le ciel suit la météo à l'instant T (soleil, nuages, couvert, brouillard, bruine, pluie, neige, orage, vent, nuit, givre), animé et en fondu ; le message reste piloté par les alertes ; ligne « Maintenant » en mots ; sélecteur d'ambiance `#ambiance` pour les tests. Règles, seuils, arrosage et notifications inchangés.
- 0.5.0 · 26/11/2026 · toute la page vit avec la météo de l'instant : fond et barre d'onglets lavés de la couleur du temps et de la température, aube et coucher d'après le vrai lever et coucher du soleil, soleil qui suit sa course, nuit en thème sombre automatique, barre d'état du téléphone à la couleur du ciel, maison vivante (fenêtres la nuit, cheminée par froid, arbre au vent), pastilles « prochaines heures » (pluie, fin de pluie, rafales, vent qui retombe, gel, dégel, lever et coucher). Données ajoutées : `hourly.weather_code`, `hourly.precipitation`, `daily.sunset`. Règles, seuils, arrosage et notifications inchangés.
- 0.5.1 · 26/11/2026 · fond de page plus marqué par la météo (22 % au lieu de 9 %, 20 % en sombre ; barre d’onglets 12 %), texte secondaire un peu plus foncé pour garder le contraste. Rien d’autre ne change.
- 0.5.2 · 26/11/2026 · nouvelle icône : ciel d’aube, soleil, rafales, flocon, collines, maison qui veille (au lieu du flocon seul sur fond crème). Fond de démarrage bleu nuit.
- 0.5.3 · 26/11/2026 · couleurs plus vivantes sans trahir le temps : ciels et fonds sans gris (pluie bleu frais et aqua, orage indigo et lilas, couvert pervenche, brouillard nacré, neige glace rosée, nuit bleu outremer, sombre plus saturé). Contrastes revérifiés par calcul (texte du ciel ≥ 6,5:1, texte secondaire ≥ 5,2:1).
- 0.5.4 · 26/11/2026 · numéro de version affiché en bas de l’onglet Réglages (lu dans la balise meta vigie-version), pour savoir quelle version tourne sur le téléphone.
- 0.6.0 · 28/11/2026 · carte « météo du jour » sous le ciel, pour Wolfersdorf, Paris et Brest, qu'on fait défiler à gauche et à droite, avec un motif de chaque ville en fond. Onglet Jour (maintenant, prochaines heures, pluie, vent, soleil, frise 24 h lisible au doigt) et onglet Semaine (10 tuiles, zoom nuit / matin / après-midi / soir au toucher). La grille « 10 prochains jours » est remplacée par l'onglet Semaine ; la ligne « Maintenant » et les pastilles quittent le ciel pour la carte. Prototypes de la product designer dans `design/meteo-du-jour/` (option C2 retenue). Règles d'alerte, seuils, arrosage et notifications inchangés.
- 0.6.1 · 29/11/2026 · audit des règles UX de la product designer sur la carte météo du jour : textes à 12 px minimum, zones tactiles 44 px, plus d'opacité sur du texte (tendance en pointillés, moments passés sur encart), « ! » sur les rafales hors seuil de la frise, vue tableau repliée sous la frise. Rien d'autre ne change.
- 0.7.0 · 30/11/2026 · barre d’onglets compacte (66 px), remplacée dès la 1.0.0.
- 1.2.0 · 20/12/2026 · graphique heure par heure sur 24 h, à faire glisser, chiffres plus gros ; demande du propriétaire.
- 1.1.2 · 19/12/2026 · météo du matin remise à 7 h (alertes du soir à 18 h), malgré les retards de GitHub.
- 1.1.1 · 19/12/2026 · graphique 24 h : courbe du vent et des rafales.
- 1.1.0 · 19/12/2026 · le fond suit de nouveau le temps dehors (soleil, éclaircies, couvert, brouillard, pluie, neige, orage, nuit, gel, chaleur), en dégradé sobre ; demande du propriétaire.
- 1.0.2 · 19/12/2026 · rien ne dépasse plus en largeur sur petit écran.
- 1.0.1 · 19/12/2026 · marmotte à côté du conseil, qui change avec le temps (aussi icône de la météo du matin).
- 1.0.0 · 19/12/2026 · refonte sobre et simplifiée (maquette R), marmotte en icône, 14 jours, Paris et Brest en sélecteur, notifications réécrites avec météo du jour. Règles d'alerte et d'arrosage inchangées.

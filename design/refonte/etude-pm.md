# Vigie : étude PM pour la simplification (19/12/2026)

But : que ta femme comprenne l'app et les notifications en 5 secondes, sans mode d'emploi.

## Les apps populaires (recherche web)

| App | En premier | Longue durée | Notifications | Aimé / détesté |
|---|---|---|---|---|
| Météo-France | la ville du jour, pluie dans l'heure | 15 jours | Vigilance orange / rouge | 4,4/5 ; fiabilité saluée, pub, design jugé daté |
| La Chaîne Météo | prévisions, pluie au quart d'heure | 15 jours | présentes, contenu non précisé | 4,5/5 ; précision, mais confuse au début et lenteurs |
| Apple Météo | le temps maintenant | 10 jours, barres min → max | non vérifié | bien notée ; les barres ne sont pas comprises de tous |
| Google Pixel Météo | maintenant + heures sur une carte | 10 jours | résumé rédigé, activable | critiques surtout sur la fiabilité |
| CARROT | une phrase au ton marqué | non vérifié | non vérifié | personnalité et réglages ; payante, clivante |
| (Not Boring) Weather | les 24 h, en image animée | non vérifié | non vérifié | très belle, ludique |
| Yr | cartes, activités | prévisions longues en option | non vérifié | gratuite, bien notée par un testeur |

Limites : aucun classement officiel des téléchargements trouvé ; les avis cités sont peu nombreux et parfois anciens.

À retenir : 1) une ville, un grand chiffre, une phrase ; 2) la liste des jours est une simple colonne ;
3) au-delà d'une semaine, dire que c'est une tendance ; 4) les notifications disent le lieu et le jour, restent courtes.

## Constat sur Vigie

Le premier écran empile ciel + message, carte à 3 villes avec onglets Jour / Semaine, frise, alertes, arrosage, graphique.
La météo est montrée 4 fois (carte Jour, Semaine, graphique, onglet Jours). « 2 semaines » : l'onglet Jours et le
graphique vont déjà à 14 jours, mais la vue Semaine s'arrête à 10, et Paris / Brest ne chargent que 10 jours.

## 8 recommandations

1. **Un premier écran « Aujourd'hui » en 3 blocs** : le temps qu'il fait (grand chiffre, icône, une phrase), « À faire » (0 à 3 lignes avec un verbe : couper, fermer, rentrer, arroser), les prochaines heures (bandeau court). Rien d'autre.
2. **2 onglets au lieu de 3** : « Aujourd'hui » et « 14 jours ». Les réglages passent derrière une roue dentée.
3. **14 jours en une seule liste** : jour, icône, pluie, min → max, pastille d'alerte avec un mot (« Gel », « Vent »). Toucher déplie Nuit / Matin / Après-midi / Soir, les heures en second niveau. Séparateur « Tendance » après J+7. Valable pour les 3 villes (passer Paris et Brest à 14 jours).
4. **Supprimer** : le graphique 14 jours, les tuiles Semaine, les onglets Jour / Semaine, la frise à curseur et sa vue tableau (le tableau horaire du jour déplié suffit).
5. **Replier** : arrosage visible seulement s'il faut agir (« Arroser les pots » + « C'est fait »), jauge et explications au toucher ; dossier produit, sources et seuils fins dans « Avancé ».
6. **Villes** : Wolfersdorf par défaut, un simple sélecteur de nom en haut (Wolfersdorf · Paris · Brest) à la place du carrousel et des flèches.
7. **Des mots de tous les jours** : « 46 km/h de rafales » devient « Vent fort » avec le chiffre en petit ; « Fiable / Probable / Tendance » ne s'affiche que si la prévision est incertaine ; texte courant à 16 px.
8. **Une notification le matin, pas une rafale** : la météo du jour et les actions du jour dans le même message ; à part seulement l'urgent (couper l'eau, tempête) et l'annonce d'un nouvel épisode. Ta femme s'abonne au même canal ntfy.

## Notification météo quotidienne (vers 7 h, tous les jours)

> **Aujourd'hui 2° à 7° · pluie l'après-midi**
> Matin : couvert, sec. Pluie dès 14 h.
> Vent calme. Demain : 0° à 5°, éclaircies.
> Rien à faire.

S'il y a quelque chose à faire, la dernière ligne devient : « À faire : rentrer la chatte avant 15 h. »
Titre : mini, maxi, le fait marquant. Une icône selon le ciel (tags ntfy). Pas de mm ni de ressenti.
À savoir : un envoi programmé par GitHub Actions peut partir en retard ; l'heure n'est pas garantie.

## 3 alertes réécrites

**Gel** (la veille au soir, urgent)
> **Coupe l'eau ce soir**
> Jusqu'à -11° cette nuit à Wolfersdorf.
> À faire avant de te coucher.

**Vent**
> **Vent fort cet après-midi : rentre la chatte avant 14 h**
> Rafales jusqu'à 65 km/h, surtout vers 17 h. Calme après 21 h.

**Chaleur**
> **Chaud aujourd'hui (32°) : ferme les volets à 10 h**
> Tu pourras ouvrir à 22 h.

Règles d'écriture : l'action dans le titre ; 2 lignes dessous ; « ce soir », « demain » plutôt que des dates ; pas de « fiabilité » ni de « pire valeur » ; tutoiement (à valider : « vous » ou neutre pour vous deux).

## À valider par toi

- Supprimer le graphique, la frise et les tuiles (reco 4) : ma recommandation est oui.
- Paris et Brest : les garder en sélecteur (oui) ou les retirer ?
- L'heure de la météo du matin : 7 h ?

## Sources

- [Météo-France, nouvelle application](https://meteofrance.com/presse/meteo-france-lance-une-nouvelle-version-de-son-application-mobile) · [fiche App Store](https://apps.apple.com/fr/app/id376197239)
- [La Chaîne Météo, App Store](https://apps.apple.com/fr/app/id324565014)
- [Apple Météo, comparatif Fast Company](https://www.fastcompany.com/91587547/weather-app-iphone-apple-cnn-weather-channel-yahoo-compare) · [les barres des 10 jours, forum Apple](https://discussions.apple.com/thread/253179820?page=2)
- [Pixel Météo, aide Google](https://support.google.com/pixelphone/answer/15266029?hl=en) · [critiques, Android Authority](https://androidauthority.com/pixel-weather-accuracy-inaccurate-open-thread-3668062)
- [CARROT et autres, Softpicker](https://softpicker.com/best-weather-apps/) · [Yr, iTechGuides](https://www.itechguides.com/best/weather-apps/) · [(Not Boring) Weather](https://apps.apple.com/us/app/id1531063436)
- [Plaintes sur les notifications (lieu flou, données périmées)](https://community.windy.com/topic/30296/daily-notification-wrong)
- [Apple, règles des notifications](https://developer.apple.com/design/human-interface-guidelines/notifications) · [ntfy](https://docs.ntfy.sh/publish/) · [horaires GitHub Actions](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule)

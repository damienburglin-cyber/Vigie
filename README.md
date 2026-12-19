# Vigie

Petite app web pour téléphone : la météo de Wolfersdorf, Paris et Brest sur 14 jours, et ce qu'il y a à faire à la maison (couper l'eau, fermer les volets, rentrer la chatte, arroser).

Prévisions : [Open-Meteo](https://open-meteo.com) (gratuit, sans clé).

- `src/template.html` + `src/spec.md` → `python3 src/build.py` → `index.html`
- Le dossier produit (règles, décisions) : `src/spec.md`, lisible aussi dans les réglages de l'app.
- Tests : `python3 -m unittest discover notify` ; pages d'essai : `python3 src/make_tests.py`.

## Notifications

`notify/notify.py`, lancé par `.github/workflows/notify.yml`, envoie la météo du jour (remise à 7 h) et les alertes (18 h) sur ntfy (canal dans le secret `NTFY_TOPIC`).
Essai local sans envoi : `python3 notify/notify.py --dry-run`.

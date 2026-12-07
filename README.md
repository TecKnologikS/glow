# glow

Site de l'app iOS Glow (glow.tecknologiks.com) : présentation, politique de confidentialité, support et mentions légales, en anglais (racine) et en français (`fr/`). Ticket Plane `GLW-25`.

Site statique publié avec GitHub Pages (`.github/workflows/pages.yml`, à chaque push sur `main` ; Settings → Pages → Source « GitHub Actions »). Domaine donné par `CNAME` (enregistrement DNS `glow` à créer).

Les pages sont générées par `build.py` : modifier `build.py`, lancer `python3 build.py .`, committer les HTML.

## À compléter avant publication

- [ ] Lien App Store : repérer `<!-- App Store link: TODO -->` dans `build.py` (page d'accueil EN et FR), ajouter le bouton, et la balise `apple-itunes-app` si souhaité.

## À garder à jour

La politique de confidentialité décrit l'app : aucune donnée collectée, aucun réseau, caméra utilisée seulement pour le miroir. Toute évolution (photo, SDK, analytics, réseau…) doit y être reportée avant sa mise en ligne, ainsi que dans la fiche « Confidentialité » d'App Store Connect. Aucune ressource externe, aucune police distante, aucun cookie.

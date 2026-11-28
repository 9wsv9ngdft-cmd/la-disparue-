# La Disparue

Adaptation interactive de *La Disparue*, version film noir & épouvante. On y lit l'histoire chapitre par chapitre. Chaque chapitre s'ouvre sur une double-page pop-up en 3D, contient des animations SVG et des extraits vidéo.

> *Joyeuse fête des pères, je t'aime énormément papa.*

## Contenu

| Dossier | Contenu |
| :--- | :--- |
| `film.html` | **Le film interactif** : une version narrée à voix haute, avec bande-son générée en direct, mouvements de caméra, sous-titres et 11 moments où le lecteur agit (essuyer la vitre, fouiller, éclairer le tableau, freiner, poser le carnet…). |
| `index.html` | La web app : couverture, 8 chapitres, écran de fin, mode lampe torche, sommaire, taille du texte. |
| `popup/` | Le livre pop-up 3D seul : le lecteur `livre_popup_3d.html` et les 10 scènes autonomes `popup_0X_*.html`. |
| `anim/` | Les 13 animations SVG en boucle et leur page d'aperçu `apercu.html`. |
| `media/` | La bande-annonce, les séquences par chapitre et l'affiche. |
| `src/` | Les scripts Python qui génèrent tout le reste, et le texte de l'histoire (`story.md`). |

## Lancer en local

Tout est statique : aucune dépendance et aucune étape de build.

```bash
python3 -m http.server 8000
# puis ouvrir http://localhost:8000
```

## Mettre en ligne avec GitHub Pages

Dans **Settings → Pages**, choisir **Deploy from a branch**, puis la branche `main` et le dossier `/ (root)`. L'app sera publiée à l'adresse `https://<utilisateur>.github.io/la-disparue-/`.

## Intégrer une scène ou une animation ailleurs

```html
<iframe src="popup/popup_01_westale.html" width="100%" height="560" frameborder="0" title="Pop-up 3D — Westale"></iframe>
<img src="anim/01_pluie_noir.svg" alt="Pluie film noir">
```

## Régénérer

```bash
cd src
python3 popup.py ../popup         # livre pop-up (les vidéos sont dans ../media)
python3 anims.py ../anim          # animations SVG + apercu.html
python3 app.py /tmp/app ../popup ../anim   # web app (attend un dossier media/ dans ../popup)
python3 film.py ..                         # film interactif
```

Après la régénération du livre pop-up, les pages de `popup/` pointent vers `media/`. Dans ce dépôt, elles pointent vers `../media/`.

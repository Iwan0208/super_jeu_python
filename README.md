# Preview

Tu vas devoir modifier le programme.
Tu peux y faire absolument ce que tu veux, que ce soit :
- Ajouter des fonctionnalités
- Modifier des fonctionnalités
- Ajouter ou modifier des fichiers
- N'importe quoi qui vienne de ton imagination

Et dans le but que tu veux, que ce soit pour améliorer le programme, pour l'empirer, pour le rendre marrant...


# Règles à suivres
- NE PAS MODIFIER **CE FICHIER**
- **Ne pas** tout supprimer, ou **limiter** les suppressions, tout ce qui a été ajouté a été mis par une personne qui a fait des efforts !
- Avoir un code **qui fonctionne**, **sans aucune erreur** non-volontaire (éviter quand même toutes les erreurs)
- Éviter tout ce qui est à caractère discriminatoire ou insultant
- Éviter tout ce qui est à caractère sexuel, ou gore (+18 et tout), et tout ce qui est horreur
- Le fichier `main.py` doit rester **avec ce nom**, et en langage **Python**
- Pas d'utilisation **d'IA** pour générer du code, ça sert franchement à rien
- Pas d'utilisation de **librairies *lourdes*** comme scikit, qui demandent beaucoup de temps de chargement et peuvent rendre le code plus compliqué pour pas grand chose

Vous pouvez quand même utiliser des librairies qui n'ont pas encore été installées, dans ce cas il faut penser à rajouter la librairie dans le `requirements.txt` (et l'ajouter au commit)


# Instructions

## À faire une fois au début
- `python3 -m venv .venv` pour créer l'environnement virtuel
- `source .venv/bin/activate`
- `pip install -r requirements.txt` pour installer les librairies necessaires

## Exécution du code
- `source .venv/bin/activate` avant d'exécuter le code
- `python3 main.py` pour l'exécuter

## Ajouter et publier de nouvelles modifs (2 étapes)

### Choses à vérifier **avant** de publier
- Le code **fonctionne** sans erreur
- Le code respecte **toutes les règles** citées au-dessus
- Toutes les **librairies** ajoutées en import ont aussi été ajoutées **dans le fichier** `requirement.txt`

### Publier sur le dépôt Git
- `git switch -c <NOM/PSEUDO>`
- `git add .`
- `git commit -m"COMMIT DE <NOM/PSEUDO>"`
- `git push`

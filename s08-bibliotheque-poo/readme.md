# s08-bibliotheque-poo

Petit système de gestion de bibliothèque en programmation orientée objet (Python).

## Ce que ça fait

- `Livre` : titre, auteur, disponibilité.
- `LivreNumerique` : sous-classe de `Livre` avec un format et une taille en Mo.
- `Membre` : un nom et la liste des livres empruntés.
- `Emprunt` : un `dataclass` qui représente une ligne d'historique (membre, livre, action, date).
- `Bibliotheque` : contient les livres, les membres et l'historique. Elle sait `emprunter`, `rendre` et `afficher_historique`.

Un livre déjà emprunté ne peut pas être emprunté une seconde fois. Un membre ne peut rendre qu'un livre qu'il a emprunté.

## Comment le lancer

    python main.py

Le programme crée des livres et des membres, fait des emprunts et des retours (certains volontairement impossibles), puis affiche l'historique.

## Diagramme de classes

```mermaid
classDiagram
    class Livre {
        +str titre
        +str auteur
        +bool disponible
        +__repr__() str
    }
    class LivreNumerique {
        +str format
        +float taille_mo
        +__repr__() str
    }
    class Membre {
        +str nom
        +list livres_empruntes
        +__repr__() str
    }
    class Emprunt {
        <<dataclass>>
        +str membre
        +str livre
        +str action
        +str date
    }
    class Bibliotheque {
        +list livres
        +list membres
        +list historique
        +ajouter_livre(livre)
        +ajouter_membre(membre)
        +emprunter(membre, livre) bool
        +rendre(membre, livre) bool
        +afficher_historique()
    }
    Livre <|-- LivreNumerique
    Bibliotheque "1" o-- "*" Livre
    Bibliotheque "1" o-- "*" Membre
    Bibliotheque "1" *-- "*" Emprunt
    Membre "1" --> "*" Livre : emprunte
```

## Ce que j'ai appris

- **Classe et objet** : `__init__`, `self`, attributs. Une valeur de départ identique pour tous (`disponible = True`) ne passe pas en paramètre.
- **`__repr__`** : définit l'affichage d'un objet avec `print`. Il doit retourner un texte avec `return`.
- **Héritage** : `LivreNumerique(Livre)` réutilise `Livre` avec `super().__init__(...)`.
- **Composition** : `Bibliotheque` contient des `Livre`, des `Membre` et des `Emprunt`. Héritage = « est un », composition = « a un ».
- **`dataclass`** : une classe qui sert à stocker des données, avec `__init__` et `__repr__` générés automatiquement.
- **Qui possède quoi** : la disponibilité appartient au livre (`livre.disponible`), la liste des emprunts appartient au membre (`membre.livres_empruntes`).
- **`append` / `remove`** : ajouter ou retirer un seul élément d'une liste (`+=` attend plusieurs éléments).

## Ce qui m'a bloqué

- (à compléter avec ton vécu : par exemple `self.disponible` au lieu de `livre.disponible`, `+=` au lieu de `append`, le `__repr__` d'un `Membre` sans parenthèse fermante)
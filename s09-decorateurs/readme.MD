# 🛠️ Semaine 09 : Boîte à outils Python (`s09-decorateurs`)

Ce dépôt regroupe mes apprentissages et mon mini-projet de la semaine autour de concepts avancés de Python : les **décorateurs**, les **générateurs**, les **context managers** et les **annotations de type (*type hints*)**.

---

## 📚 Ce que j'ai appris cette semaine

* **Les Décorateurs (`@`) :** Envelopper une fonction pour modifier ou enrichir son comportement sans toucher à son code interne (avec `@wraps` pour préserver ses métadonnées), ainsi que créer des décorateurs acceptant des paramètres (`@retry(n)`).
* **La Mémoïsation :** Optimiser les fonctions coûteuses en mettant en cache les résultats déjà calculés à l'aide d'un dictionnaire.
* **Les Générateurs (`yield`) :** Produire des données à la demande (*lazy evaluation*) pour parcourir de grands volumes de données sans saturer la mémoire vive (RAM).
* **Les Context Managers (`with`) :** Garantir l'ouverture et la fermeture propre des ressources (fichiers, chronomètres, connexions) grâce aux méthodes spéciales `__enter__` et `__exit__` (ou via `@contextmanager`).
* **Les Type Hints :** Documenter les types attendus en entrée et en sortie des fonctions (`Callable`, `Iterator`, `TracebackType`, etc.) pour un code plus lisible et maintenable.

---

## 🧰 Contenu de la boîte à outils (`outils.py`)

| Outil | Type | Rôle |
| :--- | :--- | :--- |
| **`@chrono`** | Décorateur | Mesure et affiche le temps d'exécution exact d'une fonction. |
| **`@retry(n)`** | Décorateur paramétré | Relance automatiquement une fonction jusqu'à `n` fois en cas d'erreur. |
| **`@cache`** | Décorateur | Mémorise les résultats d'une fonction pour éviter de recalculer les mêmes entrées. |
| **`lire_gros_fichier()`** | Générateur | Lit un fichier texte ligne par ligne en économisant la mémoire. |
| **`Timer`** | Context Manager | Chronomètre la durée d'exécution d'un bloc de code via `with Timer():`. |

---

## 📂 Structure du projet

```text
s09-decorateurs/
├── outils.py    # Implémentation des décorateurs, du générateur et du context manager
├── main.py      # Exemples concrets et tests de chaque outil
└── README.md    # Documentation du projet
```

---

## 🚀 Lancer le projet

1. **Cloner le dépôt :**
   ```bash
   git clone https://github.com
   cd s09-decorateurs
   ```

2. **Exécuter les exemples :**
   *(Aucun package externe requis, uniquement la bibliothèque standard Python 3.10+)*
   ```bash
   python main.py
   ```

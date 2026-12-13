import time
from collections.abc import Callable, Iterator
from functools import wraps
from types import TracebackType
from typing import Any


# 1. Décorateur @chrono
def chrono(fonction: Callable[..., Any]) -> Callable[..., Any]:
    @wraps(fonction)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        debut = time.perf_counter()
        resultat = fonction(*args, **kwargs)
        fin = time.perf_counter()
        print(f"⏱️ [{fonction.__name__}] exécuté en {fin - debut:.4f} s")
        return resultat
    return wrapper


# 2. Décorateur @retry(n)
def retry(n: int) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    def decorateur(fonction: Callable[..., Any]) -> Callable[..., Any]:
        @wraps(fonction)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            derniere_erreur: Exception | None = None
            for tentative in range(1, n + 1):
                try:
                    return fonction(*args, **kwargs)
                except Exception as e:
                    derniere_erreur = e
                    print(f"⚠️ Tentative {tentative}/{n} échouée : {e}")
            assert derniere_erreur is not None
            raise derniere_erreur
        return wrapper
    return decorateur


# 3. Décorateur @cache (mémoïsation écrite à la main)
def cache(fonction: Callable[..., Any]) -> Callable[..., Any]:
    memoire: dict[tuple[Any, ...], Any] = {}

    @wraps(fonction)
    def wrapper(*args: Any) -> Any:
        if args in memoire:
            return memoire[args]
        resultat = fonction(*args)
        memoire[args] = resultat
        return resultat
    return wrapper


# 4. Générateur de lecture de gros fichier
def lire_gros_fichier(chemin: str) -> Iterator[str]:
    with open(chemin, "r", encoding="utf-8") as fichier:
        for ligne in fichier:
            yield ligne.strip()


# 5. Context Manager Timer
class Timer:
    def __enter__(self) -> "Timer":
        self.debut = time.perf_counter()
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_val: BaseException | None,
        exc_tb: TracebackType | None,
    ) -> None:
        fin = time.perf_counter()
        print(f"⏳ [Timer] Bloc exécuté en {fin - self.debut:.4f} s")

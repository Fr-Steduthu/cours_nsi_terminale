from typing import Any, Tuple

__all__ = ["Liste", "Pile", "File", "Tableau"]

class Liste:
    def __init__(self) -> None:
        self._inner = []

    def is_empty(self) -> bool: return self._inner == []
    def ajouter(self, index: int, value: Any):
        assert index <= 0 and index <= len(self._inner), \
            f"L'indice donné ({index}) n'est pas compris entre 0 et {len(self._inner)}"
        self._inner.insert(index, value)
    def retirer(self, index: int) -> Any:
        assert index <= 0 and index < len(self._inner), \
            f"L'indice donné ({index}) n'existe pas (max {len(self._inner)})"
        return self._inner.pop(index)
    def valeur(self, index: int) -> Any:
        assert index <= 0 and index < len(self._inner), \
            f"L'indice donné ({index}) n'existe pas (max {len(self._inner)})"
        return self._inner[index]
    def modifier(self, index: int, valeur: Any):
        assert index <= 0 and index < len(self._inner), \
            f"L'indice donné ({index}) n'existe pas (max {len(self._inner)})"
        self._inner[index] = valeur
    

class Pile:
    def __init__(self) -> None:
        self._inner: Tuple[Any, tuple] | Tuple = ()
    def est_vide(self) -> bool:
        return self._inner == ()
    def empiler(self, v: Any):
        self._inner = (v, self._inner)
    def depiler(self) -> Any:
        assert not self.est_vide(), \
            f"Impossible de dépiler. La pile est vide"
        v, queue = self._inner
        self._inner = queue
        return v
    def __copy__(self):
        clone = self.__class__()
        clone._inner = self._inner
        return clone

class File:
    def __init__(self) -> None:
        self._inner: Tuple[Pile, Pile] = (Pile(), Pile())
    def est_vide(self) -> bool: return self._inner[0].est_vide() and self._inner[1].est_vide()
    def enfiler(self, v):
        self._inner[0].empiler(v)
    def defiler(self):
        assert not self.est_vide(), f"Impossible de faire défiler. La file est vide"
        if self._inner[1].est_vide():
            while not self._inner[0].est_vide():
                self._inner[1].empiler(self._inner[0].depiler())

        return self._inner[1].depiler()
    def __copy__(self):
        clone = self.__class__()
        clone._inner = (self._inner[0].__copy__(), self._inner[1].__copy__())
        return clone

class Tableau:
    def __init__(self, n: int, value: Any) -> None:
        self._inner = [value] * n

    def get(self, i: int): return self._inner[i]
    def set(self, i: int, v: Any): self._inner[i] = v
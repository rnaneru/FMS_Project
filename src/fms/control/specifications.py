from abc import ABC, abstractmethod
from typing import Any
from ..entities.context import КонтекстПравил

class Спецификация(ABC):
    @abstractmethod
    def проверяется_ли(self, контекст: КонтекстПравил) -> bool:
        pass

class Равно(Спецификация):
    def __init__(self, ключ: str, значение: Any):
        self.ключ = ключ
        self.значение = значение

    def проверяется_ли(self, контекст: КонтекстПравил) -> bool:
        return контекст.получить(self.ключ) == self.значение

class ЕстьЗначение(Спецификация):
    def __init__(self, ключ: str):
        self.ключ = ключ

    def проверяется_ли(self, контекст: КонтекстПравил) -> bool:
        return контекст.содержит(self.ключ)

class И(Спецификация):
    def __init__(self, *спецификации: Спецификация):
        self.спецификации = спецификации

    def проверяется_ли(self, контекст: КонтекстПравил) -> bool:
        return all(спец.проверяется_ли(контекст) for спец in self.спецификации)

class ИЛИ(Спецификация):
    def __init__(self, *спецификации: Спецификация):
        self.спецификации = спецификации

    def проверяется_ли(self, контекст: КонтекстПравил) -> bool:
        return any(спец.проверяется_ли(контекст) for спец in self.спецификации)
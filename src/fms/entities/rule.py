from dataclasses import dataclass
from typing import List, Any
from .context import КонтекстПравил
from ..control.specifications import Спецификация

@dataclass
class ШагКарты:
    название: str
    смещение_дней: int
    описание: str
    рассчитанная_дата: Any = None

@dataclass
class Правило:
    идентификатор: str
    условие: Спецификация
    действие: ШагКарты

    def применить(self, контекст: КонтекстПравил) -> List[ШагКарты]:
        if self.условие.проверяется_ли(контекст):
            return [self.действие]
        return []
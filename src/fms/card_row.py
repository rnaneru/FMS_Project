from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True, slots=True)
class СтрокаКарты:
    название: str
    плановая_дата: date
    текст: str
    остаток_дней: int
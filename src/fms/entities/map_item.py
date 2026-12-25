from dataclasses import dataclass, field
from datetime import date

from ..card_row import СтрокаКарты


@dataclass(slots=True)
class ПунктКарты:
    название: str
    плановая_дата: date
    текст: str
    остаток_дней: int = field(init=False)

    def __init__(
        self, название: str, плановая_дата: date, текст: str, сегодня: date
    ) -> None:
        self.название = название
        self.плановая_дата = плановая_дата
        self.текст = текст
        self.остаток_дней = (плановая_дата - сегодня).days

    def строкаКарты(self) -> СтрокаКарты:
        return СтрокаКарты(
            self.название, self.плановая_дата, self.текст, self.остаток_дней
        )

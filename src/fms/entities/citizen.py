from dataclasses import dataclass, field
from datetime import date

from .map_item import ПунктКарты
from .patent import Патент
from .rvp import РВП
from ..enums import ВидДоговора


@dataclass(slots=True)
class ИностранныйГражданин:
    патент: Патент | None = field(default=None, repr=False)
    рвп: РВП | None = field(default=None, repr=False)
    карта: list[ПунктКарты] = field(default_factory=list, repr=False)

    def задатьПатент(
        self, серия: str, номер: str, дата_выдачи: date, регион: str, профессия: str
    ) -> None:
        if self.патент is None:
            self.патент = Патент(серия, номер, дата_выдачи, регион, профессия)
        else:
            self.патент.обновить(серия, номер, дата_выдачи, регион, профессия)

    def задатьДоговор(
        self, вид: ВидДоговора | None, дата_заключения: date | None
    ) -> None:
        if self.патент is None:
            raise ValueError("Сначала сохраните патент")
        self.патент.задатьДоговор(вид, дата_заключения)

    def задатьРВП(
        self, номер: str, дата_выдачи: date, дата_регистрации: date | None
    ) -> None:
        if self.рвп is None:
            self.рвп = РВП(номер, дата_выдачи, дата_регистрации)
        else:
            self.рвп.обновить(номер, дата_выдачи, дата_регистрации)

    def задатьКарту(self, пункты: list[ПунктКарты]) -> None:
        self.карта = list(пункты)

    def естьПатент(self) -> bool:
        return self.патент is not None

    def естьДоговор(self) -> bool:
        return self.патент is not None and self.патент.договор is not None

    def естьРВП(self) -> bool:
        return self.рвп is not None

    def датаВыдачиПатента(self) -> date:
        if self.патент is None:
            raise ValueError("Патент не указан")
        return self.патент.дата_выдачи

    def датаВыдачиРВП(self) -> date:
        if self.рвп is None:
            raise ValueError("РВП не указано")
        return self.рвп.дата_выдачи

    def описаниеДоговоров(self) -> str:
        if not self.естьДоговор():
            return ""
        договор = self.патент.договор
        return f"{договор.вид.value} от {договор.дата_заключения.isoformat()}"

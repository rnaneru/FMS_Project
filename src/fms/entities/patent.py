from dataclasses import dataclass, field
from datetime import date

from ..enums import ВидДоговора
from .contract import Договор


@dataclass(slots=True)
class Патент:
    серия: str
    номер: str
    дата_выдачи: date
    регион: str
    профессия: str
    договор: Договор | None = field(default=None, repr=False)

    def обновить(
        self, серия: str, номер: str, дата_выдачи: date, регион: str, профессия: str
    ) -> None:
        self.серия = серия
        self.номер = номер
        self.дата_выдачи = дата_выдачи
        self.регион = регион
        self.профессия = профессия

    def задатьДоговор(
        self, вид: ВидДоговора | None, дата_заключения: date | None
    ) -> None:
        if вид is None and дата_заключения is None:
            self.договор = None
            return
        if вид is None or дата_заключения is None:
            raise ValueError("Укажите вид договора и дату заключения вместе")
        if self.договор is None:
            self.договор = Договор(вид, дата_заключения)
        else:
            self.договор.обновить(вид, дата_заключения)
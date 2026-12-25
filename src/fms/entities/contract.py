from dataclasses import dataclass
from datetime import date

from ..enums import ВидДоговора


@dataclass(slots=True)
class Договор:
    вид: ВидДоговора
    дата_заключения: date

    def обновить(self, вид: ВидДоговора, дата_заключения: date) -> None:
        self.вид = вид
        self.дата_заключения = дата_заключения

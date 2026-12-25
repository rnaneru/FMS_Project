from dataclasses import dataclass
from datetime import date


@dataclass(slots=True)
class РВП:
    номер: str
    дата_выдачи: date
    дата_регистрации: date | None = None

    def обновить(
        self, номер: str, дата_выдачи: date, дата_регистрации: date | None
    ) -> None:
        self.номер = номер
        self.дата_выдачи = дата_выдачи
        self.дата_регистрации = дата_регистрации

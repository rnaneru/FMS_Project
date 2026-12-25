from abc import ABC, abstractmethod
from datetime import date, timedelta


class Календарь(ABC):
    @abstractmethod
    def добавитьРабочиеДни(self, дата: date, дни: int) -> date:
        """Вернуть дату через указанное число рабочих дней."""
        raise NotImplementedError


class РабочийКалендарь(Календарь):
    def __init__(self, праздники: frozenset[date] = frozenset()) -> None:
        self.праздники = праздники

    def добавитьРабочиеДни(self, дата: date, дни: int) -> date:
        текущая = дата
        осталось = дни
        while осталось > 0:
            текущая += timedelta(days=1)
            if текущая.weekday() < 5 and текущая not in self.праздники:
                осталось -= 1
        return текущая

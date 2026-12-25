from calendar import monthrange
from datetime import date

from ..enums import ЕдиницаСрока
from ..external.calendar import Календарь
from ..term import Срок


class КалькуляторСроков:
    def __init__(self, календарь: Календарь) -> None:
        self.календарь = календарь

    def плановаяДата(self, начало: date, срок: Срок) -> date:
        if срок.единица is ЕдиницаСрока.МЕСЯЦЫ:
            return self._прибавитьМесяцы(начало, срок.значение)
        if срок.единица is ЕдиницаСрока.РАБОЧИЕ_ДНИ:
            return self.календарь.добавитьРабочиеДни(начало, срок.значение)
        raise ValueError(f"Неизвестная единица срока: {срок.единица}")

    def _прибавитьМесяцы(self, начало: date, месяцы: int) -> date:
        индекс = начало.month - 1 + месяцы
        год = начало.year + индекс // 12
        месяц = индекс % 12 + 1
        день = min(начало.day, monthrange(год, месяц)[1])
        return date(год, месяц, день)

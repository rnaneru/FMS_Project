from abc import ABC, abstractmethod
from datetime import date


class Часы(ABC):
    @abstractmethod
    def сегодня(self) -> date:
        """Вернуть текущую дату."""
        raise NotImplementedError


class СистемныеЧасы(Часы):
    def сегодня(self) -> date:
        return date.today()

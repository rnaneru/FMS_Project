from dataclasses import dataclass

from .enums import ЕдиницаСрока


@dataclass(frozen=True, slots=True)
class Срок:
    значение: int
    единица: ЕдиницаСрока

    def __post_init__(self) -> None:
        if self.значение <= 0:
            raise ValueError("Значение срока должно быть положительным")

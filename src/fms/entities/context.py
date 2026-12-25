from typing import Any, Dict

class КонтекстПравил:
    def __init__(self, факты: Dict[str, Any]):
        self._факты = факты

    def получить(self, ключ: str, по_умолчанию: Any = None) -> Any:
        return self._факты.get(ключ, по_умолчанию)

    def содержит(self, ключ: str) -> bool:
        return ключ in self._факты and self._факты[ключ] is not None
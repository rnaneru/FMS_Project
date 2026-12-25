"""Консольная точка входа."""

from .boundaries.screen_ankety import заполнитьАнкету
from .boundaries.screen_karty import показатьКарту
from .control.calculator import КалькуляторСроков
from .control.service_anket import СервисАнкет
from .control.service_karta import СервисКарты
from .errors import ОшибкаВалидации
from .external.calendar import РабочийКалендарь
from .external.clock import СистемныеЧасы
from .storage.repo_anket import РепозиторийАнкетPostgreSQL
from .storage.repo_rules import РепозиторийПравил


def main() -> None:
    репозиторий = РепозиторийАнкетPostgreSQL()
    часы = СистемныеЧасы()
    сервис_анкет = СервисАнкет(репозиторий, часы)
    сервис_карты = СервисКарты(
        репозиторий,
        РепозиторийПравил(),
        КалькуляторСроков(РабочийКалендарь()),
        часы,
    )

    while True:
        print("\n1 — заполнить анкету")
        print("2 — показать дорожную карту")
        print("0 — выход")
        выбор = input("Выберите пункт: ").strip()
        try:
            if выбор == "1":
                заполнитьАнкету(сервис_анкет)
            elif выбор == "2":
                показатьКарту(сервис_карты)
            elif выбор == "0":
                print("До свидания.")
                break
            else:
                print("Неизвестный пункт меню.")
        except (ОшибкаВалидации, ValueError) as ошибка:
            print(f"Ошибка: {ошибка}")


if __name__ == "__main__":
    main()

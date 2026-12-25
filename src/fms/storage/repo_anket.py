import os
from abc import ABC, abstractmethod

import psycopg

from ..entities.citizen import ИностранныйГражданин
from ..entities.contract import Договор
from ..entities.patent import Патент
from ..entities.rvp import РВП
from ..enums import ВидДоговора

_ДСН_ПО_УМОЛЧАНИЮ = "postgresql://postgres:postgres@localhost:5432/fms"

_СХЕМА = """
CREATE TABLE IF NOT EXISTS citizens (
    id SMALLINT PRIMARY KEY CHECK (id = 1)
);
CREATE TABLE IF NOT EXISTS patents (
    citizen_id SMALLINT PRIMARY KEY REFERENCES citizens(id) ON DELETE CASCADE,
    series TEXT NOT NULL,
    number TEXT NOT NULL,
    issue_date DATE NOT NULL,
    region TEXT NOT NULL,
    profession TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS contracts (
    patent_id SMALLINT PRIMARY KEY REFERENCES patents(citizen_id) ON DELETE CASCADE,
    kind TEXT NOT NULL,
    conclusion_date DATE NOT NULL
);
CREATE TABLE IF NOT EXISTS rvp (
    citizen_id SMALLINT PRIMARY KEY REFERENCES citizens(id) ON DELETE CASCADE,
    number TEXT NOT NULL,
    issue_date DATE NOT NULL,
    registration_date DATE
);
"""


class РепозиторийАнкет(ABC):
    @abstractmethod
    def найтиГражданина(self) -> ИностранныйГражданин:
        raise NotImplementedError

    @abstractmethod
    def сохранить(self, гражданин: ИностранныйГражданин) -> None:
        raise NotImplementedError


class РепозиторийАнкетPostgreSQL(РепозиторийАнкет):
    def __init__(self, dsn: str | None = None) -> None:
        self.dsn = dsn or os.getenv("DATABASE_URL", _ДСН_ПО_УМОЛЧАНИЮ)
        with psycopg.connect(self.dsn) as conn:
            with conn.cursor() as cur:
                cur.execute(_СХЕМА)

    def найтиГражданина(self) -> ИностранныйГражданин:
        with psycopg.connect(self.dsn) as conn:
            with conn.cursor() as cur:
                cur.execute(
                    "INSERT INTO citizens (id) VALUES (1) ON CONFLICT (id) DO NOTHING"
                )
                cur.execute(
                    "SELECT series, number, issue_date, region, profession "
                    "FROM patents WHERE citizen_id = 1"
                )
                строка = cur.fetchone()
                патент: Патент | None = None
                if строка is not None:
                    cur.execute(
                        "SELECT kind, conclusion_date FROM contracts WHERE patent_id = 1"
                    )
                    строка_договора = cur.fetchone()
                    договор: Договор | None = None
                    if строка_договора is not None:
                        договор = Договор(
                            ВидДоговора(строка_договора[0]), строка_договора[1]
                        )
                    патент = Патент(*строка, договор)

                cur.execute(
                    "SELECT number, issue_date, registration_date FROM rvp "
                    "WHERE citizen_id = 1"
                )
                строка_рвп = cur.fetchone()
                рвп = РВП(*строка_рвп) if строка_рвп is not None else None

        return ИностранныйГражданин(патент=патент, рвп=рвп)

    def сохранить(self, гражданин: ИностранныйГражданин) -> None:
        with psycopg.connect(self.dsn) as conn:
            with conn.cursor() as cur:
                cur.execute(
                    "INSERT INTO citizens (id) VALUES (1) ON CONFLICT (id) DO NOTHING"
                )

                if гражданин.патент is None:
                    cur.execute("DELETE FROM patents WHERE citizen_id = 1")
                else:
                    патент = гражданин.патент
                    cur.execute(
                        """
                        INSERT INTO patents
                            (citizen_id, series, number, issue_date, region, profession)
                        VALUES (1, %s, %s, %s, %s, %s)
                        ON CONFLICT (citizen_id) DO UPDATE SET
                            series = EXCLUDED.series,
                            number = EXCLUDED.number,
                            issue_date = EXCLUDED.issue_date,
                            region = EXCLUDED.region,
                            profession = EXCLUDED.profession
                        """,
                        (
                            патент.серия,
                            патент.номер,
                            патент.дата_выдачи,
                            патент.регион,
                            патент.профессия,
                        ),
                    )

                    if патент.договор is None:
                        cur.execute("DELETE FROM contracts WHERE patent_id = 1")
                    else:
                        договор = патент.договор
                        cur.execute(
                            """
                            INSERT INTO contracts (patent_id, kind, conclusion_date)
                            VALUES (1, %s, %s)
                            ON CONFLICT (patent_id) DO UPDATE SET
                                kind = EXCLUDED.kind,
                                conclusion_date = EXCLUDED.conclusion_date
                            """,
                            (договор.вид.value, договор.дата_заключения),
                        )

                if гражданин.рвп is None:
                    cur.execute("DELETE FROM rvp WHERE citizen_id = 1")
                else:
                    рвп = гражданин.рвп
                    cur.execute(
                        """
                        INSERT INTO rvp
                            (citizen_id, number, issue_date, registration_date)
                        VALUES (1, %s, %s, %s)
                        ON CONFLICT (citizen_id) DO UPDATE SET
                            number = EXCLUDED.number,
                            issue_date = EXCLUDED.issue_date,
                            registration_date = EXCLUDED.registration_date
                        """,
                        (рвп.номер, рвп.дата_выдачи, рвп.дата_регистрации),
                    )

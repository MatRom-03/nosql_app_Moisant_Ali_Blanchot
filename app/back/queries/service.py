"""Query registry and execution entrypoint."""

from __future__ import annotations

from app.back.queries.base import QueryContext
from app.back.queries.questions.cross.q27 import Q27
from app.back.queries.questions.cross.q28 import Q28
from app.back.queries.questions.cross.q29 import Q29
from app.back.queries.questions.cross.q30 import Q30
from app.back.queries.questions.mongo.q01 import Q01
from app.back.queries.questions.mongo.q02 import Q02
from app.back.queries.questions.mongo.q03 import Q03
from app.back.queries.questions.mongo.q04 import Q04
from app.back.queries.questions.mongo.q05 import Q05
from app.back.queries.questions.mongo.q06 import Q06
from app.back.queries.questions.mongo.q07 import Q07
from app.back.queries.questions.mongo.q08 import Q08
from app.back.queries.questions.mongo.q09 import Q09
from app.back.queries.questions.mongo.q10 import Q10
from app.back.queries.questions.mongo.q11 import Q11
from app.back.queries.questions.mongo.q12 import Q12
from app.back.queries.questions.mongo.q13 import Q13
from app.back.queries.questions.neo4j.q14 import Q14
from app.back.queries.questions.neo4j.q15 import Q15
from app.back.queries.questions.neo4j.q16 import Q16
from app.back.queries.questions.neo4j.q17 import Q17
from app.back.queries.questions.neo4j.q18 import Q18
from app.back.queries.questions.neo4j.q19 import Q19
from app.back.queries.questions.neo4j.q20 import Q20
from app.back.queries.questions.neo4j.q21 import Q21
from app.back.queries.questions.neo4j.q22 import Q22
from app.back.queries.questions.neo4j.q23 import Q23
from app.back.queries.questions.neo4j.q24 import Q24
from app.back.queries.questions.neo4j.q25 import Q25
from app.back.queries.questions.neo4j.q26 import Q26


REGISTRY = {
    "q01": Q01(),
    "q02": Q02(),
    "q03": Q03(),
    "q04": Q04(),
    "q05": Q05(),
    "q06": Q06(),
    "q07": Q07(),
    "q08": Q08(),
    "q09": Q09(),
    "q10": Q10(),
    "q11": Q11(),
    "q12": Q12(),
    "q13": Q13(),
    "q14": Q14(),
    "q15": Q15(),
    "q16": Q16(),
    "q17": Q17(),
    "q18": Q18(),
    "q19": Q19(),
    "q20": Q20(),
    "q21": Q21(),
    "q22": Q22(),
    "q23": Q23(),
    "q24": Q24(),
    "q25": Q25(),
    "q26": Q26(),
    "q27": Q27(),
    "q28": Q28(),
    "q29": Q29(),
    "q30": Q30(),
}

GROUPS = {
    "mongo": [f"q{index:02d}" for index in range(1, 14)],
    "neo4j": [f"q{index:02d}" for index in range(14, 27)],
    "cross": [f"q{index:02d}" for index in range(27, 31)],
}


def execute(question_id: str, *, db=None, driver=None, **params):
    query = REGISTRY[question_id]
    context = QueryContext(db=db, driver=driver, params=params)
    return query.run(context).payload


def get_questions(group: str) -> list[tuple[str, str]]:
    return [(question_id, REGISTRY[question_id].question) for question_id in GROUPS[group]]

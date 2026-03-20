"""Query abstraction and shared response types."""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any


@dataclass
class QueryContext:
    db: Any = None
    driver: Any = None
    params: dict[str, Any] = field(default_factory=dict)


@dataclass
class QueryResponse:
    payload: Any


class BaseQuery(ABC):
    question_id: str
    question: str

    @abstractmethod
    def run(self, context: QueryContext) -> QueryResponse:
        raise NotImplementedError

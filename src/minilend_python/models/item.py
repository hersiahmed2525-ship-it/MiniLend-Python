from __future__ import annotations

from abc import ABC
from typing import List

from .money import Money
from .category import Category
from .owner import Owner
from .borrower import Borrower


class Item(ABC):
    def __init__(
        self,
        name: str,
        due_date: str,
        value: Money,
    ) -> None:
        self.name = name
        self.due_date = due_date
        self.value = value

        self.categories: List[Category] = []
        self.owner: Owner | None = None
        self.borrower: Borrower | None = None

    @property
    def returned(self) -> bool:
        return self.borrower is None

    def add_category(
        self,
        category: Category
    ) -> None:
        if category not in self.categories:
            self.categories.append(category)

    def set_owner(
        self,
        owner: Owner
    ) -> None:
        self.owner = owner
        owner.add_item(self)

    def set_borrower(
        self,
        borrower: Borrower | None
    ) -> None:
        self.borrower = borrower

        if borrower is not None:
            borrower.borrow_item(self)

    def __str__(self) -> str:
        return self.name


class Tool(Item):
    pass


class Book(Item):
    pass
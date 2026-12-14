from __future__ import annotations

from typing import TYPE_CHECKING, List

from .phone_number import PhoneNumber

if TYPE_CHECKING:
    from .item import Item


class Borrower:
    def __init__(self, name: str) -> None:
        self.__name = name
        self.phone_numbers: List[PhoneNumber] = []
        self.items: List["Item"] = []

    @property
    def name(self, name: str) -> str:
        return self.__name
    
    def add_phone_number(self, phone: PhoneNumber) -> None:
        self.phone_numbers.append(phone)

    def borrow_item(self, item: "Item") -> None:
        if item not in self.items:
            self.items.append(item)

    def __str__(self) -> str:
        return self.name
from __future__ import annotations

from typing import TYPE_CHECKING, List

from .phone_number import PhoneNumber

if TYPE_CHECKING:
    from .item import Item


class Owner:
    def __init__(self, name: str) -> None:
        self.__name = name
        self._phone_numbers: List[PhoneNumber] = []
        self.items: List[Item] = []

    @property
    def name(self) -> str:
        return self.__name
    
    @property
    def phone_numbers(self) -> List[PhoneNumber]:
        return self._phone_numbers

    def add_phone_number(self, phone: PhoneNumber) -> None:
        if phone not in self._phone_numbers:
            self.phone_numbers.append(phone)

    def update_phone_number(self, number: PhoneNumber, new_number: PhoneNumber) -> bool:
        if number not in self._phone_numbers:
            return False

        index = self._phone_numbers.index(number)
        if new_number not in self._phone_numbers:
            self._phone_numbers[index] = new_number
        elif new_number != number:
            self._phone_numbers.pop(index)
        return True

    def add_item(self, item: "Item") -> None:
        if item not in self.items:
            self.items.append(item)

    def __str__(self) -> str:
        return self.name
from __future__ import annotations

from typing import TYPE_CHECKING, List

if TYPE_CHECKING:
    from .item import Item


class Category:
    def __init__(self, name: str) -> None:
        self.name = name
        self.items: List["Item"] = []

    def add_item(self, item: "Item") -> None:
        if item not in self.items:
            self.items.append(item)
            item.add_category(self)

    def __str__(self) -> str:
        return self.name
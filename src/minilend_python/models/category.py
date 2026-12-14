from __future__ import annotations

from typing import TYPE_CHECKING, List

if TYPE_CHECKING:
    from .item import Item


class Category:
    def __init__(self, name: str) -> None:
        self.name = name
        self.items: List[Item] = []

    def view_items(self) -> List[Item]:
        return [item.name for item in self.items]

    def add_item(self, item: Item) -> None:
        if item not in self.items:
            self.items.append(item)
            item.add_category(self)

    def update_item(self, item: Item, new_item: Item) -> bool:
        if item not in self.items:
            return False

        index = self.items.index(item)
        if new_item not in self.items:
            self.items[index] = new_item
        elif new_item != item:
            self.items.pop(index)
        return True

    def delete_item(self, item: Item) -> None:
        if item in self.items:
            self.items.remove(item)
            item.delete_category(self)


    def __str__(self) -> str:
        return self.name
from __future__ import annotations

from typing import TYPE_CHECKING, List

if TYPE_CHECKING:
    from .item import Item


class Category:
    def __init__(self, name: str) -> None:
        self.name = name
        self.items: List[Item] = []

    def view_items(self) -> List[Item]:
        return list(self.items)

    def get_item(self, item: Item):
        if item in self.items:
            return item
        return None

    def get_item(self, item: Item) -> Item | None:
        if item in self.items:
            return item
        return None


    def add_item(self, item: Item) -> None:
        if item not in self.items:
            self.items.append(item)
            item.add_category(self)

    def update_item(self, item: Item, new_item: Item) -> None:
        try:
            index = self.items.index(item)
        except ValueError:
            raise Exception("Item not found in category")
        else:
            self.items[index] = new_item

    def delete_item(self, item: Item) -> None:
        if item in self.items:
            self.items.remove(item)
            item.delete_category(self)


    def __str__(self) -> str:
        return self.name
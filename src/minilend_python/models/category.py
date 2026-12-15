from minilend_python.models.item import Item
class Category:
    """A simple group for items, e.g. Books or Tools."""

    def __init__(self, name: str):
        self.name = name
        self.items: list[Item] = []

    def add_item(self, item: Item) -> None:
        self.items.append(item)

    def __str__(self) -> str:
        return self.name
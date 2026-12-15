from minilend_python.models.person import Person

class Item:
    """Something that can be lent out."""

    def __init__(
        self,
        name: str,
        value: float,
        due_date: str,
        owner: Person,
        category: Person,
    ):
        self.name = name
        self._value = value
        self.due_date = due_date
        self.returned = False

        self.owner = owner          # Person
        self.category = category    # Category
    @property
    def value(self):
        return self._value
    def mark_returned(self) -> None:
        self.returned = True

    def __str__(self) -> str:
        status = "returned" if self.returned else "lent out"
        return f"{self.name} ({self.category.name}) - {status}"
class Item:
    """Something that can be lent out."""

    def __init__(self, name, value, due_date, owner, category):
        self.name = name
        self.value = value
        self.due_date = due_date
        self.returned = False
        self.owner = owner          # Person
        self.category = category    # Category

    def mark_returned(self):
        self.returned = True

    def __str__(self):
        status = "returned" if self.returned else "lent out"
        return f"{self.name} ({self.category}) - {status}"
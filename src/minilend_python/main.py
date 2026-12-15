from datetime import date


class Person:
    """Someone who owns or borrows items."""

    def __init__(self, name, phone):
        self.name = name
        self.phone = phone

    def __str__(self):
        return f"{self.name} ({self.phone})"


class Category:
    """A simple group for items, e.g. 'Tools' or 'Books'."""

    def __init__(self, name):
        self.name = name

    def __str__(self):
        return self.name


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


class LendingRecord:
    """One loan of one item to one person."""

    def __init__(self, item, borrower, lend_date, return_date=None):
        self.item = item
        self.borrower = borrower
        self.lend_date = lend_date
        self.return_date = return_date

    def is_open(self):
        return self.return_date is None

    def __str__(self):
        return (f"{self.borrower.name} borrowed {self.item.name} "
                f"on {self.lend_date}")
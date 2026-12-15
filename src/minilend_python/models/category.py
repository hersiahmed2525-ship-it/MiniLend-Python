class Category:
    """A simple group for items, e.g. 'Tools' or 'Books'."""

    def __init__(self, name):
        self.name = name

    def __str__(self):
        return self.name
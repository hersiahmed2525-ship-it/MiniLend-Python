class Person:
    """Someone who owns or borrows items."""

    def __init__(self, name: str, phone: str):
        self.__name = name
        self.phone = phone

    @property
    def name(self):
        return self.__name
    
    def __str__(self):
        return f"{self.name} ({self.phone})"

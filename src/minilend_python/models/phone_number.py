class PhoneNumber:
    def __init__(self, number: str) -> None:
        self.__number = number
    @property
    def number(self) -> str:
        return self.__number
    @number.setter
    def number(self, number: str) -> None:
        self.__number = number
    def __str__(self) -> str:
        return self.number
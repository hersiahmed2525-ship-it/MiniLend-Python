from decimal import Decimal


class Money:
    def __init__(self, amount: Decimal, currency: str) -> None:
        self._amount = amount
        self.currency = currency
    @property
    def amount(self) -> Decimal:
        return self._amount
    @amount.setter
    def amount(self, amount: Decimal) -> None:
        self._amount = amount
    def __str__(self) -> str:
        return f"{self.amount} {self.currency}"
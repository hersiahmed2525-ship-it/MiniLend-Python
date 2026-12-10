from ..models.item import Item
from ..models.borrower import Borrower

class LendingService:

    def lend_item(
        self,
        item: Item,
        borrower: Borrower
    ) -> None:

        item.set_borrower(borrower)
        item.returned = False

    def return_item(
        self,
        item: Item
    ) -> None:

        item.borrower = None
        item.returned = True
class LendingRecord:
    def __init__(
        self,
        borrower,
        item,
        lend_date: str,
    ):
        self.borrower = borrower
        self.item = item
        self.lend_date = lend_date
        self.return_date = None

    def return_item(self, return_date: str) -> None:
        self.return_date = return_date
        self.item.mark_returned()

    def __str__(self) -> str:
        return (
            f"{self.borrower.name} borrowed "
            f"{self.item.name} on "
            f"{self.lend_date}"
        )
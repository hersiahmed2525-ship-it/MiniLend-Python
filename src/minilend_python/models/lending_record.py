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
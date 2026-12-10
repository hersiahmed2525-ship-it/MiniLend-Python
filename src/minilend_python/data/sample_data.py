# sample_data.py

from ..models.owner import Owner
from ..models.borrower import Borrower

def create_sample_data():
    owner = Owner("Hersi")
    borrower = Borrower("Ali")

    return owner, borrower
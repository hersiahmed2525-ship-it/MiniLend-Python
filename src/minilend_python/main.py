from decimal import Decimal
from datetime import datetime

from minilend_python.models.money import Money
from minilend_python.models.phone_number import PhoneNumber
from minilend_python.models.owner import Owner
from minilend_python.models.borrower import Borrower
from minilend_python.models.category import Category
from minilend_python.models.item import Tool


def main() -> None:
    money = Money(Decimal("1500.00"), "KES")

    owner = Owner("John")
    owner.add_phone_number(
        PhoneNumber("+254700111222")
    )

    borrower = Borrower("Jane")
    borrower.add_phone_number(
        PhoneNumber("+254711333444")
    )

    category1 = Category("Tools")
    category2 = Category("Workshop")
    category3 = Category("Electronics")

    drill = Tool(
        name="Power Drill",
        due_date="2026-12-20",
        value=money,
    )
    drill2 = Tool(
            name="Power Drill 2",
            due_date="2026-12-20",
            value=money,
        )

    drill.set_owner(owner)
    drill.set_borrower(borrower)

    category1.add_item(drill)
    category2.add_item(drill)
    category3.add_item(drill)

    category1.update_item(drill, drill2)
    print(drill)
    print(f"Value: {drill.value}")
    print(f"Owner: {drill.owner}")
    print(f"Borrower: {drill.borrower}")
    print(
        "Categories:",
        [c.name for c in drill.categories]
    )
    print([item.name for item in borrower.items])
    drill.set_borrower(None)
    print(f"Returned: {drill.returned}")
    overdue = drill.due_date <= datetime.now().strftime("%Y-%m-%d")
    print(f"Overdue: {overdue}")
    print(f"Categories of the item: {drill.view_categories()}.")

if __name__ == "__main__":
    main()
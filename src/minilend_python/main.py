from minilend_python.models.person import Person
from minilend_python.models.category import Category
from minilend_python.models.item import Item
from minilend_python.models.lending_record import LendingRecord

from datetime import date


# ---- in-memory collections (no IDs, just lists of objects) ----

people = []
categories = []
items = []
records = []


# ---- lookup helpers ----

def find_person(name):
    for p in people:
        if p.name.lower() == name.lower():
            return p
    return None


def find_category(name):
    for c in categories:
        if c.name.lower() == name.lower():
            return c
    return None


def find_item(name):
    for i in items:
        if i.name.lower() == name.lower():
            return i
    return None


# ---- actions ----

def add_person():
    name = input("Name: ").strip()
    phone = input("Phone: ").strip()
    if find_person(name):
        print(f"{name} already exists.")
        return
    people.append(Person(name, phone))
    print(f"Added person: {name}")


def add_category():
    name = input("Category name: ").strip()
    if find_category(name):
        print(f"Category {name} already exists.")
        return
    categories.append(Category(name))
    print(f"Added category: {name}")


def add_item():
    if not people or not categories:
        print("Add a person and a category first.")
        return

    name = input("Item name: ").strip()
    value = float(input("Value: "))
    due = input("Due date (YYYY-MM-DD): ").strip()
    owner = find_person(input("Owner name: ").strip())
    category = find_category(input("Category name: ").strip())

    if not owner:
        print("Owner not found.")
        return
    if not category:
        print("Category not found.")
        return

    item = Item(name=name, value=value, due_date=due,
                owner=owner, category=category)
    items.append(item)
    category.add_item(item)          # keep category's own list in sync
    print(f"Added item: {item}")


def lend_item():
    item = find_item(input("Item to lend: ").strip())
    borrower = find_person(input("Borrower name: ").strip())

    if not item:
        print("Item not found.")
        return
    if not borrower:
        print("Borrower not found.")
        return
    if not item.returned:
        print("That item is already lent out.")
        return

    record = LendingRecord(
        borrower=borrower,
        item=item,
        lend_date=str(date.today()),
    )
    records.append(record)
    print(f"Lent {item.name} to {borrower.name} on {record.lend_date}")


def return_item():
    item = find_item(input("Item being returned: ").strip())
    if not item:
        print("Item not found.")
        return

    for rec in reversed(records):
        if rec.item is item and rec.return_date is None:
            rec.return_item(str(date.today()))
            print(f"{item.name} returned on {rec.return_date}")
            return

    print("No open lending record for that item.")


def list_all():
    print("\n--- People ---")
    for p in people:
        print(f"  {p}")

    print("--- Categories ---")
    for c in categories:
        print(f"  {c}")

    print("--- Items ---")
    for i in items:
        status = "returned" if i.returned else "lent out"
        print(f"  {i} | owner: {i.owner.name} | {status}")

    print("--- Records ---")
    for r in records:
        back = r.return_date or "not returned"
        print(f"  {r.borrower.name} -> {r.item.name} "
              f"({r.lend_date} .. {back})")
    print()


# ---- menu ----

def main():
    try:
        while True:

            print("\n1) Add person   2) Add category   3) Add item")
            print("4) Lend item    5) Return item    6) List all   0) Quit")
            choice = input("> ").strip()

            if choice == "1":
                add_person()
            elif choice == "2":
                add_category()
            elif choice == "3":
                add_item()
            elif choice == "4":
                lend_item()
            elif choice == "5":
                return_item()
            elif choice == "6":
                list_all()
            elif choice == "0":
                print("Bye.")
                break
            else:
                print("Invalid choice.")
    except Exception as e:
            print(f"An error occured: {e}")


if __name__ == "__main__":
    main()
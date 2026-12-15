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

def required_input(prompt):
    value = input(prompt).strip()
    if not value:
        print("Input cannot be empty.")
        return None
    return value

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
    name = required_input("Name: ")
    phone = required_input("Phone: ")
    if name is None or phone is None:
        return
    if find_person(name):
        print(f"{name} already exists.")
        return
    people.append(Person(name, phone))
    print(f"Added person: {name}")


def add_category():
    name = required_input("Category name: ")
    if name is None:
        return
    if find_category(name):
        print(f"Category {name} already exists.")
        return
    categories.append(Category(name))
    print(f"Added category: {name}")


def add_item():
    if not people or not categories:
        print("Add a person and a category first.")
        return

    name = required_input("Item name: ")
    value_input = required_input("Value: ")
    due = required_input("Due date (YYYY-MM-DD): ")
    owner_name = required_input("Owner name: ")
    category_name = required_input("Category name: ")
    if any(value is None for value in (name, value_input, due, owner_name, category_name)):
        return

    value = float(value_input)
    owner = find_person(owner_name)
    category = find_category(category_name)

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
    item_name = required_input("Item to lend: ")
    borrower_name = required_input("Borrower name: ")
    if item_name is None or borrower_name is None:
        return
    item = find_item(item_name)
    borrower = find_person(borrower_name)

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
    item_name = required_input("Item being returned: ")
    if item_name is None:
        return
    item = find_item(item_name)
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
    for item in items:
        status = "returned" if item.returned else "lent out"
        print(f"  {item} | owner: {item.owner.name} | {status}")

    print("--- Records ---")
    for record in records:
        back = record.return_date or "not returned"
        print(f"  {record.borrower.name} -> {record.item.name} "
              f"({record.lend_date} .. {back})")
    print()


# ---- menu ----

def main():
    while True:
        try:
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
        except KeyboardInterrupt:
            print("\nExiting...")
            break
        except Exception as error:
            print(f"An error occurred: {error}")


if __name__ == "__main__":
    main()
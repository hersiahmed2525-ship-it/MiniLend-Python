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


# ---- input helpers ----

def get_required_input(prompt):
    value = input(prompt).strip()
    while not value:
        print("This field is required.")
        value = input(prompt).strip()
    return value


# ---- lookup helpers ----

def find_person(name):
    for person in people:
        if person.name.lower() == name.lower():
            return person
    return None


def find_category(name):
    for category in categories:
        if category.name.lower() == name.lower():
            return category
    return None


def find_item(name):
    for category in categories:
        for item in category.view_items():
            if item.name.lower() == name.lower():
                return item
    return None


# ---- actions ----

def add_person():
    name = get_required_input("Name: ")
    phone = get_required_input("Phone: ")
    if find_person(name):
        print(f"{name} already exists.")
        return
    people.append(Person(name, phone))
    print(f"Added person: {name}")


def add_category():
    name = get_required_input("Category name: ")
    if find_category(name):
        print(f"Category {name} already exists.")
        return
    categories.append(Category(name))
    print(f"Added category: {name}")


def add_item():
    if not people or not categories:
        print("Add a person and a category first.")
        return

    name = get_required_input("Item name: ")
    value = float(get_required_input("Value: "))
    due = get_required_input("Due date (YYYY-MM-DD): ")
    owner = find_person(get_required_input("Owner name: "))
    category = find_category(get_required_input("Category name: "))

    if not owner:
        print("Owner not found.")
        return
    if not category:
        print("Category not found.")
        return

    item = Item(name=name, value=value, due_date=due,
                owner=owner, category=category)
    category.add_item(item)          # keep category's own list in sync
    print(f"Added item: {item}")


def lend_item():
    item = find_item(get_required_input("Item to lend: "))
    borrower = find_person(get_required_input("Borrower name: "))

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
    item = find_item(get_required_input("Item being returned: "))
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
    for person in people:
        print(f"  {person}")

    print("--- Categories ---")
    for category in categories:
        print(f"  {category}")

    print("--- Items ---")
    for category in categories:
        for item in category.view_items():
            status = "returned" if item.returned else "lent out"
            print(f"  {item} | owner: {item.owner.name} | {status}")

    print("--- Records ---")
    for record in records:
        return_date = record.return_date or "not returned"
        print(f"  {record.borrower.name} -> {record.item.name} "
              f"({record.lend_date} .. {return_date})")
    print()


# ---- menu ----

def main():
    try:
        print("="*30, "MiniLend","="*30)
        while True:

            print("\n1) Add person   2) Add category   3) Add item")
            print("4) Lend item    5) Return item    6) List all   0) Quit")
            choice = get_required_input("> ")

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
    except (KeyboardInterrupt, EOFError):
        print("\n Exiting...")
        SystemExit(1)
    except Exception as error:
        print(f"An error occured: {error}")


if __name__ == "__main__":
    main()
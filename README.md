# MiniLend Python

MiniLend is a small Python command-line project for practicing domain modeling and object-oriented lending workflows. It maintains people, categories, lendable items, and lending records in memory during a session.

## Current Features

The interactive CLI can:

- add people with names and phone numbers;
- add categories and attach one category to a new item;
- add items with a name, numeric value, due date, owner, and category;
- lend an item to a person and create a lending record;
- mark an item returned using the current date; and
- list people, categories, items, and lending records.

## Domain Model

| Concept | Implementation |
|---|---|
| `Person` | Stores a name and phone number. |
| `Category` | Stores a name and a list of items. |
| `Item` | Stores a name, numeric value, due date, owner `Person`, category, and returned status. |
| `LendingRecord` | Links a borrower `Person` to an item and records lend and return dates. |

Ownership is currently represented by a `Person` on `Item.owner`; the CLI asks for a person by name and does not require a separate `Owner` class. Likewise, borrowers are `Person` instances rather than a separate `Borrower` class. The test module demonstrates inheritance by defining a test-local `Owner(Person)` subclass and checking that it inherits the `name` property.

The in-memory design means data is reset whenever the program exits. Given time constraints, it does not currently load or save `data/data.json`.

## Project Structure

```text
MiniLend-Python/
├── src/minilend_python/
│   ├── main.py                 # Interactive menu and in-memory collections
│   ├── models/                 # Person, Category, Item, and LendingRecord
│   ├── scripts/
│   │   ├── git_management.py   # Git management
│   ├── services/
│   │   └── __init__.py         # Future implementation of data services
│   ├── data/
│   │   ├── data.json           # Example serialized domain data
│   │   └── sample_data.py      # Experimental sample-data module
│   ├── storage/
│   │   ├── __init__.py         # Future implementation of data
│   └── tests/
│       └── test_lending.py     # Tests an Owner subclass of Person
├── src/design/
│   ├── current_design.wsd
│   └── future_design.wsd
├── pyproject.toml
└── CONTRIBUTING.md
```

`LendingService` is separate from the CLI and currently changes an item's borrower state directly. The CLI uses `LendingRecord` and `Item.returned` instead.

## UML Designs

PlantUML sources are maintained in:

- [src/design/current_design.wsd](src/design/current_design.wsd)
- [src/design/future_design.wsd](src/design/future_design.wsd)

To preview a diagram in Visual Studio Code:

1. Install the [PlantUML extension](https://marketplace.visualstudio.com/items?itemName=jebbs.plantuml).
2. Open a `.wsd` file.
3. Use **PlantUML: Preview Current Diagram** or press `Alt+D`.

A Java runtime is required for PlantUML rendering.

## Requirements

- Python 3.15 or later
- `pytest` 9 or later for development tests
- No third-party runtime dependencies

This project uses `uv_build` for packaging.

## Getting Started

Create or activate the project virtual environment, then run the CLI:

```powershell
& ".venv\Scripts\python.exe" -m minilend_python.main
```

After installing the package, the configured console command is:

```powershell
minilend-python
```

Run the test command from the project root:

```powershell
& ".venv\Scripts\python.exe" -m pytest
```

## Easy Setup (Modern)

```powershell
pip install uv                  # Install uv, a fast Python project and package manager
uv run minilend-python          # Run the configured MiniLend CLI command
uv run pytest                   # Run the test suite in the project environment
```

## Example Session

A typical flow is:

1. add Hersi as a person;
2. add Ali as a person;
3. add a category such as `Tools`;
4. add a cordless drill with Hersi as owner and `Tools` as category;
5. lend the drill to Ali; and
6. mark the drill returned.

Use menu option `6` to view the current in-memory state.

## Current Limitations

- records and objects are not persisted;
- an item has one category in the CLI model, although `Category.items` supports category membership;
- the CLI does not use separate owner or borrower subclasses; the `Owner` subclass exists only in `test_lending.py` to demonstrate inheritance;
- due dates and lending dates are stored as strings.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for the local check commands and Git workflow. Pull requests should follow [the PR template](.github/pull_request_template.md).
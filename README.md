# MiniLend Python

MiniLend is my personal Python project. I'm **Hersi Ahmed**, and I'm using it to explore a familiar lending story: I own something useful, lend it to someone, and need a clear way to track ownership, possession, value, and category.

I started the project on **Thursday, December 10, 2026**. I'm building it as a practical exploration of object-oriented modeling, with the goal of keeping the code and UML design understandable as the project grows.

## Domain Model

| Concept | Responsibility |
|---|---|
| `Item` | Represents a lendable object and its value, status, owner, and borrower |
| `Tool` / `Book` | Specialized item types |
| `Owner` | Owns one or more items |
| `Borrower` | Currently possesses one or more items |
| `Category` | Classifies items into one or more categories |
| `Money` | Represents an item's monetary value |
| `PhoneNumber` | Stores contact information for an owner or borrower |

The model separates ownership from possession so that an owner and the person borrowing an item may be represented independently.

## Relationships

- An `Owner` can own multiple `Item` objects.
- A `Borrower` can possess multiple `Item` objects.
- An `Item` can belong to multiple `Category` objects.
- An `Item` is associated with a `Money` value.
- `Owner` and `Borrower` can have one or more `PhoneNumber` objects.
- `Tool` and `Book` specialize `Item`.

## Project Structure

```text
MiniLend Python/
├── README.md
├── pyproject.toml
└── src/
    ├── design/
    │   └── design.wsd
    └── minilend_python/
        ├── __init__.py
        ├── main.py
        ├── data/
        ├── models/
        ├── services/
        └── tests/
```

## UML Design

The PlantUML source is maintained in [src/design/design.wsd](src/design/design.wsd).

To view or edit the diagram in Visual Studio Code:

1. Install the [PlantUML extension](https://marketplace.visualstudio.com/items?itemName=jebbs.plantuml).
2. Open `src/design/design.wsd`.
3. Press `Alt+D` or use **PlantUML: Preview Current Diagram** from the Command Palette.

A Java runtime is required for PlantUML rendering.

## My Project Story and Progress

I started with a concrete scenario: I own a power drill, Ali borrows it, and the drill belongs to the Tools and Workshop categories. Modeling this scenario helps me work through practical questions: does ownership change when I lend an item, can an item have several categories, and how should its value be represented?

The current model keeps ownership separate from possession, allows items to belong to multiple categories, and represents value with `Money`. I'm building MiniLend incrementally, using a runnable example, tests, and a PlantUML diagram to keep the design grounded in the lending story.

### Project Timeline

This timeline follows the project from its start:

| Date | Milestone |
|---|---|
| **Thursday, December 10, 2026** | **Project start and initial commit.** I began MiniLend and recorded its starting point in Git. |
| **Sunday, December 13, 2026** | **Project documentation.** I expanded the README with the project narrative, setup instructions, and contribution workflow. |

The timeline reflects the dates I use for these milestones. To view the commit history, run `git log --oneline --reverse`.

## Getting Started

### Requirements

- Python 3.15 or later
- A virtual environment
- `pytest` for tests

### Run the Example

```powershell
& ".venv\Scripts\python.exe" -m minilend_python.main
```

### Run Tests

```powershell
& ".venv\Scripts\python.exe" -m pytest
```

### Run the Installed Command

After installing the project, run:

```powershell
minilend-python
```

## Contributing and Git

Changes should be made on a short-lived branch, tested locally, and submitted as a pull request. See [CONTRIBUTING.md](CONTRIBUTING.md) for the suggested Git workflow and commit conventions. New pull requests use the checklist in [the PR template](.github/pull_request_template.md).

## Example Scenario

- **Owner:** Hersi
- **Borrower:** Ali
- **Item:** Power Drill
- **Categories:** Tools, Workshop
- **Value:** 1,500 KES

The example creates the objects, assigns ownership and borrowing relationships, and categorizes the item.
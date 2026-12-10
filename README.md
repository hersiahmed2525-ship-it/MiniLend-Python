# MiniLend Python

MiniLend is a personal Python project created by **Hersi Ahmed**. It explores a familiar lending story: Hersi owns something useful, lends it to someone, and needs a clear way to track ownership, possession, value, and category.

Hersi began the project on **Thursday, December 10, 2026**. The project is being developed as a practical exploration of object-oriented modeling, with the goal of keeping its code and UML design understandable as it grows.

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

## Hersi's Project Story and Progress

Hersi's example scenario is deliberately concrete: Hersi owns a power drill, Ali borrows it, and the drill belongs to the Tools and Workshop categories. Modeling this scenario helps Hersi work through practical questions: does ownership change when an item is lent, can an item have several categories, and how should its value be represented?

The current model keeps ownership separate from possession, allows items to belong to multiple categories, and represents value with `Money`. Hersi is building the project incrementally, using a runnable example, tests, and a PlantUML diagram to keep the design grounded in the lending story.

### Git History Timeline

This timeline distinguishes Hersi's stated project start from the recorded Git history. Git entries represent commits only; work before the first commit is not represented as a sequence of historical commits.

| Date | Commit | Milestone |
|---|---|---|
| Thursday, December 10, 2026 | — | **Project start.** Hersi Ahmed began MiniLend. This date is provided by Hersi; there are no Git commits from this date. |
| Sunday, December 13, 2026 | `f4c6b02` | **Initial commit.** Hersi recorded the project files in Git, including the package structure, domain model, runnable example, UML source, tests, and project documentation. |

The commit history begins on December 13, so it does not document individual changes made between the project start and the initial commit. No remote is configured; the commit is currently local to Hersi's repository. Future timeline entries should be added when Hersi records meaningful project milestones in Git.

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
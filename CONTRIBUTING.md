# Contributing

Thanks for helping improve MiniLend. Keep changes focused, preserve the domain model's clarity, and include tests when behavior changes.

## Local checks

Run the test suite before opening a pull request:

```powershell
& ".venv\Scripts\python.exe" -m pytest
```

For changes to the example, make sure it still runs:

```powershell
& ".venv\Scripts\python.exe" -m minilend_python.main
```

## Git workflow

For a new repository, create its initial commit and configure the `origin` remote before using the pull and push commands below.

Start from an up-to-date default branch and create a descriptive branch:

```powershell
git switch main
git pull
git switch -c feature/short-description
```

Use `fix/short-description` for bug fixes and `docs/short-description` for documentation-only changes. If this repository still uses `master` as its default branch, substitute `master` for `main`.

Review the changes before staging and committing:

```powershell
git status
git diff
git add <files>
git diff --cached
git commit -m "Add concise imperative summary"
git push -u origin feature/short-description
```

Keep commits focused and use imperative summaries, such as `Add category membership tests`. Do not commit virtual environments, generated caches, credentials, or unrelated local settings. Open a pull request against the repository's default branch and complete the pull request template.

## Pull request expectations

- Explain the user-visible or maintenance reason for the change.
- Describe the implementation and any design decisions.
- Report the tests and checks that were run.
- Link relevant issues or include an updated PlantUML preview when the domain model changes.
- Keep the change scoped; call out known limitations explicitly.

# Development guide

## Project structure

| Path | Purpose |
|---|---|
| `calculator/operations.py` | The arithmetic functions |
| `calculator/cli.py` | Asks for input, checks it and prints the result |
| `calculator/__main__.py` | Lets the project run with `python -m calculator` |
| `tests/` | Automated tests |
| `docs/` | Documentation |
| `conflict_file.txt` | Used for the merge conflict exercise |

The arithmetic is kept apart from the input and output so that each part can be tested on its own.

## Running the tests

```
python -m pip install pytest
python -m pytest
```

## Making a change

1. Update `main` and create a branch, for example `feat/add-power` or `fix/input-message`.
2. Make one change per commit.
3. Run the tests.
4. Push the branch and open a pull request into `main`.

## Commit messages

Commit messages follow the Conventional Commits style, `type: short description`:

| Type | Used for |
|---|---|
| `feat` | A new feature |
| `fix` | A bug fix |
| `refactor` | A code change that does not change behaviour |
| `test` | Adding or changing tests |
| `docs` | Documentation |
| `build` | Project configuration and dependencies |
| `chore` | Other maintenance |

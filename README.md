# Git and GitHub Workflow Practice

I used this repository to learn Git and GitHub from the basics. The code is a small Python calculator, kept simple on purpose. The main thing to look at is the history: the commits, branches, pull requests, a resolved merge conflict and a revert.

It is based on a tutorial from my Web Application Development module (INTE 21323).

## What I practised

| Skill | Where to see it |
|---|---|
| Making commits with clear messages | [Commit history](https://github.com/Pavithira-R/git-workflow-assignment/commits/main) |
| Working on a feature branch and merging it with a pull request | [Pull request #1](https://github.com/Pavithira-R/git-workflow-assignment/pull/1) |
| Creating and resolving a merge conflict | [Commit 544cb59](https://github.com/Pavithira-R/git-workflow-assignment/commit/544cb59), merged in [pull request #3](https://github.com/Pavithira-R/git-workflow-assignment/pull/3) |
| Splitting a bigger change into small commits, with tests and documentation | [Pull request #4](https://github.com/Pavithira-R/git-workflow-assignment/pull/4) |
| Fixing a bug on a separate branch | [Pull request #2](https://github.com/Pavithira-R/git-workflow-assignment/pull/2) |
| Undoing a commit safely with `git revert` | [Commit 7cd37f1](https://github.com/Pavithira-R/git-workflow-assignment/commit/7cd37f1) |
| Keeping unwanted files out of the repository | [.gitignore](.gitignore) |

## Commit graph

This is the history up to pull request #5. It shows the branches, the merges, the resolved conflict and the revert.

![Commit graph showing the branches and merges in this repository](docs/images/commit-graph.png)

## How the merge conflict happened

1. `branchA` and `branchB` both started from the same commit on `main`, where `conflict_file.txt` was empty.
2. Each branch added a different line in the same place in that file.
3. When I merged `branchA` into `branchB`, Git could not choose between the two versions and reported a conflict.
4. I edited the file to keep both lines, removed the conflict markers and committed the result.

## What I learned

- **Commits:** I learned to make small commits with clear messages, so anyone can see what changed and why.
- **Branches:** I learned to work on a separate branch, so `main` stays safe until my change is ready.
- **Pull requests:** I learned to use a pull request to show my changes before merging them into `main`.
- **Merge conflicts:** I learned that a conflict is not an error in my code. Git is asking me to choose which version to keep.
- **Revert:** I learned that `git revert` undoes a change by adding a new commit, so the history is not lost.
- **.gitignore:** I learned to keep cache files and editor settings out of the repository. If Git already tracks a file, adding it to `.gitignore` is not enough. I also have to stop tracking it.

## Project structure

| Path | Purpose |
|---|---|
| `calculator/` | The calculator code |
| `tests/` | Automated tests |
| `docs/` | Documentation |
| `conflict_file.txt` | Used for the merge conflict exercise |
| `pyproject.toml` | Project and test configuration |
| `.gitignore` | Lists the files Git should not track |

## Run the calculator

You need Python 3.8 or newer. Run this from the main project folder:

```
python -m calculator
```

It can add, subtract, multiply and divide. The [usage guide](docs/usage.md) has an example and explains the error messages.

## Run the tests

```
python -m pip install pytest
python -m pytest
```

The [development guide](docs/development.md) explains how the code is organised and how to make a change.

## See the history yourself

```
git clone https://github.com/Pavithira-R/git-workflow-assignment.git
cd git-workflow-assignment
git log --oneline --graph --all
```

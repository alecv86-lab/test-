# Todo Manager (CLI)

A simple command-line to-do list manager, built as a learning project to practice
a real software development workflow (planning, coding, version control, testing, docs).

## Spec

- Add, list, complete, and delete tasks from the command line
- Tasks persist between runs in a local JSON file (`tasks.json`)
- No external dependencies — pure Python standard library

## Planned commands

```
python todo.py add "buy milk"      # add a new task
python todo.py list                # list all tasks
python todo.py done 1              # mark task #1 as complete
python todo.py delete 1            # delete task #1
```

## Setup

Requires Python 3.7+. No external dependencies to run the app itself.

```bash
git clone <your-repo-url>
cd todo-manager
python3 todo.py list
```

## Usage

```bash
python3 todo.py add "buy milk"    # add a new task
python3 todo.py list              # list all tasks
python3 todo.py done 1            # mark task #1 as complete
python3 todo.py delete 1          # delete task #1
```

Tasks are stored in `tasks.json` in the project folder (not committed to git — see `.gitignore`).

## Running tests

```bash
pip install pytest
pytest tests/ -v
```

## Project structure

```
todo-manager/
├── todo.py              # CLI application
├── tests/
│   └── test_todo.py     # automated test suite (pytest)
├── .gitignore
└── README.md
```

## Development notes

Built incrementally with one feature per commit, following a simple SDLC workflow:
planning → core features → additional commands → automated tests → documentation.
The test suite caught a real bug (task IDs being reused after deletion), which was
then fixed and re-verified — see commit history for the full process.

## Status

✅ Complete — core functionality implemented and tested. Possible next steps: due
dates, priority levels, filtering by status.

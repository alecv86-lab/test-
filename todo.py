#!/usr/bin/env python3
"""A simple command-line to-do list manager."""

import argparse
import json
import os
import sys

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tasks.json")


def _load_store(path=DATA_FILE):
    """Load the full store (tasks + next_id counter). Creates a fresh one if none exists."""
    if not os.path.exists(path):
        return {"next_id": 1, "tasks": []}
    with open(path, "r") as f:
        return json.load(f)


def _save_store(store, path=DATA_FILE):
    """Save the full store to the JSON data file."""
    with open(path, "w") as f:
        json.dump(store, f, indent=2)


def add_task(description, path=DATA_FILE):
    """Add a new task with the given description. Returns the new task's id.

    IDs are never reused, even after deletion — the counter only increases.
    """
    store = _load_store(path)
    new_id = store["next_id"]
    store["tasks"].append({"id": new_id, "description": description, "done": False})
    store["next_id"] += 1
    _save_store(store, path)
    return new_id


def list_tasks(path=DATA_FILE):
    """Return all tasks."""
    return _load_store(path)["tasks"]


def mark_done(task_id, path=DATA_FILE):
    """Mark the task with the given id as done. Returns True if found, False otherwise."""
    store = _load_store(path)
    for task in store["tasks"]:
        if task["id"] == task_id:
            task["done"] = True
            _save_store(store, path)
            return True
    return False


def delete_task(task_id, path=DATA_FILE):
    """Delete the task with the given id. Returns True if found, False otherwise."""
    store = _load_store(path)
    remaining = [t for t in store["tasks"] if t["id"] != task_id]
    if len(remaining) == len(store["tasks"]):
        return False
    store["tasks"] = remaining
    _save_store(store, path)
    return True


def format_task_line(task):
    status = "x" if task["done"] else " "
    return f"[{status}] {task['id']}. {task['description']}"


def main():
    parser = argparse.ArgumentParser(description="A simple command-line to-do list manager.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("description", help="Description of the task")

    subparsers.add_parser("list", help="List all tasks")

    done_parser = subparsers.add_parser("done", help="Mark a task as complete")
    done_parser.add_argument("id", type=int, help="ID of the task to mark done")

    delete_parser = subparsers.add_parser("delete", help="Delete a task")
    delete_parser.add_argument("id", type=int, help="ID of the task to delete")

    args = parser.parse_args()

    if args.command == "add":
        new_id = add_task(args.description)
        print(f"Added task {new_id}: {args.description}")
    elif args.command == "list":
        tasks = list_tasks()
        if not tasks:
            print("No tasks yet. Add one with: python todo.py add \"your task\"")
        else:
            for task in tasks:
                print(format_task_line(task))
    elif args.command == "done":
        if mark_done(args.id):
            print(f"Marked task {args.id} as done")
        else:
            print(f"No task with id {args.id}")
    elif args.command == "delete":
        if delete_task(args.id):
            print(f"Deleted task {args.id}")
        else:
            print(f"No task with id {args.id}")


if __name__ == "__main__":
    sys.exit(main())

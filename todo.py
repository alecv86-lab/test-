#!/usr/bin/env python3
"""A simple command-line to-do list manager."""

import argparse
import json
import os
import sys

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tasks.json")


def load_tasks(path=DATA_FILE):
    """Load tasks from the JSON data file. Returns an empty list if none exists."""
    if not os.path.exists(path):
        return []
    with open(path, "r") as f:
        return json.load(f)


def save_tasks(tasks, path=DATA_FILE):
    """Save the given list of tasks to the JSON data file."""
    with open(path, "w") as f:
        json.dump(tasks, f, indent=2)


def add_task(description, path=DATA_FILE):
    """Add a new task with the given description. Returns the new task's id."""
    tasks = load_tasks(path)
    new_id = (max((t["id"] for t in tasks), default=0)) + 1
    tasks.append({"id": new_id, "description": description, "done": False})
    save_tasks(tasks, path)
    return new_id


def list_tasks(path=DATA_FILE):
    """Return all tasks."""
    return load_tasks(path)


def format_task_line(task):
    status = "x" if task["done"] else " "
    return f"[{status}] {task['id']}. {task['description']}"


def main():
    parser = argparse.ArgumentParser(description="A simple command-line to-do list manager.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("description", help="Description of the task")

    subparsers.add_parser("list", help="List all tasks")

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


if __name__ == "__main__":
    sys.exit(main())

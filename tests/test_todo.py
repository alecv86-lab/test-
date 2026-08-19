"""Tests for todo.py — run with: pytest"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import todo


def make_temp_path(tmp_path):
    return str(tmp_path / "tasks.json")


def test_add_task_creates_task_with_incrementing_id(tmp_path):
    path = make_temp_path(tmp_path)
    first_id = todo.add_task("first task", path)
    second_id = todo.add_task("second task", path)
    assert first_id == 1
    assert second_id == 2


def test_list_tasks_returns_added_tasks(tmp_path):
    path = make_temp_path(tmp_path)
    todo.add_task("buy milk", path)
    tasks = todo.list_tasks(path)
    assert len(tasks) == 1
    assert tasks[0]["description"] == "buy milk"
    assert tasks[0]["done"] is False


def test_list_tasks_on_empty_file_returns_empty_list(tmp_path):
    path = make_temp_path(tmp_path)
    assert todo.list_tasks(path) == []


def test_mark_done_updates_existing_task(tmp_path):
    path = make_temp_path(tmp_path)
    task_id = todo.add_task("buy milk", path)
    result = todo.mark_done(task_id, path)
    tasks = todo.list_tasks(path)
    assert result is True
    assert tasks[0]["done"] is True


def test_mark_done_returns_false_for_missing_task(tmp_path):
    path = make_temp_path(tmp_path)
    result = todo.mark_done(999, path)
    assert result is False


def test_delete_task_removes_it(tmp_path):
    path = make_temp_path(tmp_path)
    task_id = todo.add_task("buy milk", path)
    result = todo.delete_task(task_id, path)
    assert result is True
    assert todo.list_tasks(path) == []


def test_delete_task_returns_false_for_missing_task(tmp_path):
    path = make_temp_path(tmp_path)
    result = todo.delete_task(999, path)
    assert result is False


def test_new_task_id_after_deletion_does_not_reuse_ids(tmp_path):
    path = make_temp_path(tmp_path)
    first_id = todo.add_task("task one", path)
    todo.delete_task(first_id, path)
    second_id = todo.add_task("task two", path)
    assert second_id == 2

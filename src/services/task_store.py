"""
In-memory task storage for the Todo CLI application.

This module provides an in-memory store for tasks using a list and dictionary
for efficient operations.
"""

from typing import Dict, List
from ..models.task import Task


class TaskStore:
    """
    In-memory storage for tasks with both list and dictionary access patterns.
    """
    def __init__(self):
        self._tasks: List[Task] = []
        self._task_dict: Dict[str, Task] = {}
        self._used_ids: set = set()

    @property
    def tasks(self) -> List[Task]:
        """
        Get all tasks in the store.

        Returns:
            List of all tasks
        """
        return self._tasks.copy()  # Return a copy to prevent external modification

    def add_task(self, task: Task) -> bool:
        """
        Add a task to the store.

        Args:
            task: The task to add

        Returns:
            True if the task was added successfully, False otherwise
        """
        if task.id in self._used_ids:
            return False  # Task ID already exists

        self._tasks.append(task)
        self._task_dict[task.id] = task
        self._used_ids.add(task.id)
        return True

    def get_task_by_id(self, task_id: str) -> Task:
        """
        Get a task by its ID.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            The task if found, None otherwise
        """
        return self._task_dict.get(task_id)

    def update_task(self, task_id: str, updated_task: Task) -> bool:
        """
        Update a task in the store.

        Args:
            task_id: The ID of the task to update
            updated_task: The updated task object

        Returns:
            True if the task was updated successfully, False otherwise
        """
        if task_id not in self._used_ids:
            return False

        # Find the task in the list and update it
        for i, task in enumerate(self._tasks):
            if task.id == task_id:
                self._tasks[i] = updated_task
                self._task_dict[task_id] = updated_task
                return True
        return False

    def delete_task(self, task_id: str) -> bool:
        """
        Delete a task from the store.

        Args:
            task_id: The ID of the task to delete

        Returns:
            True if the task was deleted successfully, False otherwise
        """
        if task_id not in self._used_ids:
            return False

        # Remove from list
        self._tasks = [task for task in self._tasks if task.id != task_id]

        # Remove from dictionary
        if task_id in self._task_dict:
            del self._task_dict[task_id]

        # Remove from used IDs set
        self._used_ids.discard(task_id)

        return True

    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks in the store.

        Returns:
            List of all tasks
        """
        return self._tasks.copy()

    def clear_all(self):
        """
        Clear all tasks from the store.
        """
        self._tasks.clear()
        self._task_dict.clear()
        self._used_ids.clear()
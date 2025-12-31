"""
Task service for the Todo CLI application.

This module contains the business logic for task operations.
"""

from typing import List, Optional
from ..models.task import Task, validate_task_title, validate_task_description, validate_task_status
from .task_store import TaskStore
from ..lib.utils import id_generator


class TaskService:
    """
    Provides business logic for task operations.
    """
    def __init__(self, task_store: TaskStore):
        self.task_store = task_store

    def add_task(self, title: str, description: Optional[str] = None) -> bool:
        """
        Creates and stores a new task.

        Args:
            title: The title of the task (required)
            description: The description of the task (optional)

        Returns:
            True if the task was added successfully, False otherwise
        """
        # Validate inputs
        if not validate_task_title(title):
            return False

        if description and not validate_task_description(description):
            return False

        # Generate unique ID
        task_id = id_generator.generate_id()

        # Create task object
        task = Task(
            id=task_id,
            title=title.strip(),
            description=description.strip() if description else "",
            status="Incomplete"
        )

        # Add to store
        return self.task_store.add_task(task)

    def get_all_tasks(self) -> List[Task]:
        """
        Returns all stored tasks.

        Returns:
            List of all tasks
        """
        return self.task_store.get_all_tasks()

    def update_task(self, task_id: str, new_title: str = None, new_description: str = None) -> bool:
        """
        Updates existing task.

        Args:
            task_id: The ID of the task to update
            new_title: The new title (optional)
            new_description: The new description (optional)

        Returns:
            True if the task was updated successfully, False otherwise
        """
        # Get existing task
        existing_task = self.task_store.get_task_by_id(task_id)
        if not existing_task:
            return False

        # Use existing values if new values not provided
        updated_title = new_title.strip() if new_title else existing_task.title
        updated_description = new_description.strip() if new_description is not None else existing_task.description
        updated_status = existing_task.status

        # Validate inputs
        if new_title and not validate_task_title(updated_title):
            return False

        if new_description is not None and not validate_task_description(updated_description):
            return False

        # Create updated task object
        updated_task = Task(
            id=existing_task.id,
            title=updated_title,
            description=updated_description,
            status=updated_status
        )

        # Update in store
        return self.task_store.update_task(task_id, updated_task)

    def delete_task(self, task_id: str) -> bool:
        """
        Removes task by ID.

        Args:
            task_id: The ID of the task to delete

        Returns:
            True if the task was deleted successfully, False otherwise
        """
        return self.task_store.delete_task(task_id)

    def toggle_task_status(self, task_id: str) -> bool:
        """
        Toggles completion status.

        Args:
            task_id: The ID of the task to toggle

        Returns:
            True if the status was toggled successfully, False otherwise
        """
        # Get existing task
        existing_task = self.task_store.get_task_by_id(task_id)
        if not existing_task:
            return False

        # Determine new status
        new_status = "Complete" if existing_task.status == "Incomplete" else "Incomplete"

        # Create updated task object
        updated_task = Task(
            id=existing_task.id,
            title=existing_task.title,
            description=existing_task.description,
            status=new_status
        )

        # Update in store
        return self.task_store.update_task(task_id, updated_task)

    def get_task_by_id(self, task_id: str) -> Task:
        """
        Retrieves task by ID.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            The task if found, None otherwise
        """
        return self.task_store.get_task_by_id(task_id)

    def validate_task_id(self, task_id: str) -> bool:
        """
        Validates if task ID exists.

        Args:
            task_id: The task ID to validate

        Returns:
            True if the task ID exists, False otherwise
        """
        return self.task_store.get_task_by_id(task_id) is not None
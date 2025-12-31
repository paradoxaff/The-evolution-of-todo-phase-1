"""
Utility functions for the Todo CLI application.

This module contains various utility functions including ID generation
and input validation.
"""

import re
from typing import Optional
from ..models.task import Task


class IDGenerator:
    """
    Generates unique task IDs using an incrementing counter.
    """
    def __init__(self):
        self._counter = 1

    def generate_id(self) -> str:
        """
        Generate a unique task ID.

        Returns:
            A unique string ID
        """
        new_id = str(self._counter)
        self._counter += 1
        return new_id


def validate_input(text: str, min_length: int = 1, max_length: int = 200) -> bool:
    """
    Validates input text based on length constraints.

    Args:
        text: The text to validate
        min_length: Minimum allowed length (default 1)
        max_length: Maximum allowed length (default 200)

    Returns:
        True if the input is valid, False otherwise
    """
    if text is None:
        return False
    if len(text) < min_length:
        return False
    if len(text) > max_length:
        return False
    return True


def format_task_output(task: Task) -> str:
    """
    Formats a task for display to the user.

    Args:
        task: The task to format

    Returns:
        A formatted string representation of the task
    """
    return f"ID: {task.id} | Title: {task.title} | Status: {task.status} | Description: {task.description or 'None'}"


def validate_task_id(task_id: str) -> bool:
    """
    Validates that a task ID is a valid format (currently just non-empty string).

    Args:
        task_id: The task ID to validate

    Returns:
        True if the task ID is valid, False otherwise
    """
    if not task_id:
        return False
    # Task ID should be alphanumeric or just numeric
    return bool(re.match(r'^[a-zA-Z0-9_]+$', task_id))


def validate_task_title_length(title: str) -> bool:
    """
    Validates that the task title is within length constraints.

    Args:
        title: The title to validate

    Returns:
        True if the title length is valid, False otherwise
    """
    if not title:
        return False
    return 1 <= len(title) <= 200


def validate_task_description_length(description: str) -> bool:
    """
    Validates that the task description is within length constraints.

    Args:
        description: The description to validate

    Returns:
        True if the description length is valid, False otherwise
    """
    if description is None:
        description = ""
    return len(description) <= 1000


def validate_task_status_value(status: str) -> bool:
    """
    Validates that the task status is one of the allowed values.

    Args:
        status: The status to validate

    Returns:
        True if the status is valid, False otherwise
    """
    return status in ["Complete", "Incomplete"]


# Global ID generator instance
id_generator = IDGenerator()
"""
Task data model for the Todo CLI application.

This module defines the Task data class that represents a single todo item
with ID, title, description, and status attributes.
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class Task:
    """
    Represents a single todo item with the following attributes:
    - id: Unique identifier for the task
    - title: Required text description of the task
    - description: Optional additional details about the task
    - status: Completion status (either "Complete" or "Incomplete")
    """
    id: str
    title: str
    description: Optional[str] = ""
    status: str = "Incomplete"


def validate_task_title(title: str) -> bool:
    """
    Validates that the task title is not empty or contain only whitespace.

    Args:
        title: The title to validate

    Returns:
        True if the title is valid, False otherwise
    """
    return title is not None and title.strip() != "" and len(title.strip()) <= 200


def validate_task_description(description: str) -> bool:
    """
    Validates that the task description is within the allowed length.

    Args:
        description: The description to validate

    Returns:
        True if the description is valid, False otherwise
    """
    if description is None:
        return True
    return len(description) <= 1000


def validate_task_status(status: str) -> bool:
    """
    Validates that the task status is either "Complete" or "Incomplete".

    Args:
        status: The status to validate

    Returns:
        True if the status is valid, False otherwise
    """
    return status in ["Complete", "Incomplete"]
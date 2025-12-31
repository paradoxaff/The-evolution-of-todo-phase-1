"""
Simple test script to validate the Todo CLI application functionality.
"""
import sys
import os

# Add the project root to the path
project_root = os.path.dirname(os.path.abspath('.'))
sys.path.insert(0, project_root)

from src.services.task_store import TaskStore
from src.services.task_service import TaskService
from src.models.task import Task


def test_basic_functionality():
    """Test the basic functionality of the todo app."""
    print("Testing basic functionality...")

    # Initialize components
    task_store = TaskStore()
    task_service = TaskService(task_store)

    # Test 1: Add a task
    print("1. Testing add task...")
    result = task_service.add_task("Test task", "This is a test description")
    assert result == True, "Failed to add task"
    print("   [PASS] Task added successfully")

    # Test 2: Get all tasks
    print("2. Testing get all tasks...")
    tasks = task_service.get_all_tasks()
    assert len(tasks) == 1, f"Expected 1 task, got {len(tasks)}"
    assert tasks[0].title == "Test task", f"Expected title 'Test task', got '{tasks[0].title}'"
    assert tasks[0].description == "This is a test description", f"Expected description 'This is a test description', got '{tasks[0].description}'"
    assert tasks[0].status == "Incomplete", f"Expected status 'Incomplete', got '{tasks[0].status}'"
    print("   [PASS] All tasks retrieved successfully")

    # Test 3: Update a task
    print("3. Testing update task...")
    result = task_service.update_task(tasks[0].id, "Updated task", "Updated description")
    assert result == True, "Failed to update task"

    updated_task = task_service.get_task_by_id(tasks[0].id)
    assert updated_task.title == "Updated task", f"Expected updated title 'Updated task', got '{updated_task.title}'"
    assert updated_task.description == "Updated description", f"Expected updated description 'Updated description', got '{updated_task.description}'"
    print("   [PASS] Task updated successfully")

    # Test 4: Toggle task status
    print("4. Testing toggle task status...")
    result = task_service.toggle_task_status(tasks[0].id)
    assert result == True, "Failed to toggle task status"

    toggled_task = task_service.get_task_by_id(tasks[0].id)
    assert toggled_task.status == "Complete", f"Expected status 'Complete' after toggle, got '{toggled_task.status}'"

    # Toggle again to make sure it works both ways
    result = task_service.toggle_task_status(tasks[0].id)
    toggled_task = task_service.get_task_by_id(tasks[0].id)
    assert toggled_task.status == "Incomplete", f"Expected status 'Incomplete' after second toggle, got '{toggled_task.status}'"
    print("   [PASS] Task status toggled successfully")

    # Test 5: Delete a task
    print("5. Testing delete task...")
    result = task_service.delete_task(tasks[0].id)
    assert result == True, "Failed to delete task"

    tasks = task_service.get_all_tasks()
    assert len(tasks) == 0, f"Expected 0 tasks after deletion, got {len(tasks)}"
    print("   [PASS] Task deleted successfully")

    print("\nAll tests passed! The basic functionality is working correctly.")


if __name__ == "__main__":
    test_basic_functionality()
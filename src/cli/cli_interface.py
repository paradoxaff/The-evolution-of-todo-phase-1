"""
CLI interface for the Todo CLI application.

This module handles user interaction through a menu-driven interface.
"""

from typing import Optional
from ..services.task_service import TaskService
from ..models.task import Task


class CLIInterface:
    """
    Handles the command-line interface for the todo application.
    """
    def __init__(self, task_service: TaskService):
        self.task_service = task_service

    def display_menu(self):
        """
        Display the main menu options to the user.
        """
        print("\n" + "="*50)
        print("TODO CLI APPLICATION")
        print("="*50)
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task Complete/Incomplete")
        print("6. Exit")
        print("-"*50)

    def get_user_input(self, prompt: str) -> str:
        """
        Get input from the user with a prompt.

        Args:
            prompt: The prompt to display to the user

        Returns:
            The user's input as a string
        """
        return input(prompt).strip()

    def get_task_details(self) -> tuple[str, Optional[str]]:
        """
        Get task details (title and description) from the user.

        Returns:
            A tuple containing the title and optional description
        """
        title = self.get_user_input("Enter task title: ")
        description_input = self.get_user_input("Enter task description (optional, press Enter to skip): ")
        description = description_input if description_input else None
        return title, description

    def get_task_id(self) -> str:
        """
        Get a task ID from the user.

        Returns:
            The task ID as a string
        """
        return self.get_user_input("Enter task ID: ")

    def display_tasks(self, tasks: list[Task]):
        """
        Display a list of tasks to the user.

        Args:
            tasks: The list of tasks to display
        """
        if not tasks:
            print("\nNo tasks found.")
            return

        print(f"\nFound {len(tasks)} task(s):")
        print("-" * 80)
        for task in tasks:
            status_icon = "✓" if task.status == "Complete" else "○"
            print(f"{status_icon} ID: {task.id} | Title: {task.title}")
            print(f"   Status: {task.status}")
            if task.description:
                print(f"   Description: {task.description}")
            print("-" * 80)

    def display_message(self, message: str):
        """
        Display a message to the user.

        Args:
            message: The message to display
        """
        print(f"\n{message}")

    def handle_add_task(self):
        """
        Handle the add task functionality.
        """
        try:
            title, description = self.get_task_details()
            result = self.task_service.add_task(title, description)
            if result:
                self.display_message("Task added successfully!")
            else:
                self.display_message("Failed to add task. Please check your input.")
        except Exception as e:
            self.display_message(f"Error adding task: {str(e)}")

    def handle_view_tasks(self):
        """
        Handle the view tasks functionality.
        """
        try:
            tasks = self.task_service.get_all_tasks()
            self.display_tasks(tasks)
        except Exception as e:
            self.display_message(f"Error viewing tasks: {str(e)}")

    def handle_update_task(self):
        """
        Handle the update task functionality.
        """
        try:
            task_id = self.get_task_id()
            if not self.task_service.validate_task_id(task_id):
                self.display_message("Invalid task ID.")
                return

            task = self.task_service.get_task_by_id(task_id)
            if not task:
                self.display_message("Task not found.")
                return

            print(f"Current task: {task.title}")
            new_title_input = self.get_user_input(f"Enter new title (current: '{task.title}', press Enter to keep current): ")
            new_title = new_title_input if new_title_input else task.title

            print(f"Current description: {task.description or 'None'}")
            new_description_input = self.get_user_input(f"Enter new description (current: '{task.description or 'None'}', press Enter to keep current): ")
            new_description = new_description_input if new_description_input != "" else task.description

            result = self.task_service.update_task(task_id, new_title, new_description)
            if result:
                self.display_message("Task updated successfully!")
            else:
                self.display_message("Failed to update task. Please check your input.")
        except Exception as e:
            self.display_message(f"Error updating task: {str(e)}")

    def handle_delete_task(self):
        """
        Handle the delete task functionality.
        """
        try:
            task_id = self.get_task_id()
            if not self.task_service.validate_task_id(task_id):
                self.display_message("Invalid task ID.")
                return

            task = self.task_service.get_task_by_id(task_id)
            if not task:
                self.display_message("Task not found.")
                return

            confirm = self.get_user_input(f"Are you sure you want to delete task '{task.title}'? (y/N): ")
            if confirm.lower() in ['y', 'yes']:
                result = self.task_service.delete_task(task_id)
                if result:
                    self.display_message("Task deleted successfully!")
                else:
                    self.display_message("Failed to delete task.")
            else:
                self.display_message("Delete operation cancelled.")
        except Exception as e:
            self.display_message(f"Error deleting task: {str(e)}")

    def handle_toggle_task_status(self):
        """
        Handle the toggle task status functionality.
        """
        try:
            task_id = self.get_task_id()
            if not self.task_service.validate_task_id(task_id):
                self.display_message("Invalid task ID.")
                return

            task = self.task_service.get_task_by_id(task_id)
            if not task:
                self.display_message("Task not found.")
                return

            result = self.task_service.toggle_task_status(task_id)
            if result:
                new_status = "Complete" if task.status == "Incomplete" else "Incomplete"
                self.display_message(f"Task status updated to '{new_status}' successfully!")
            else:
                self.display_message("Failed to update task status.")
        except Exception as e:
            self.display_message(f"Error toggling task status: {str(e)}")

    def handle_user_input(self, choice: str):
        """
        Process the user's menu choice.

        Args:
            choice: The user's menu choice as a string

        Returns:
            True if the application should continue, False to exit
        """
        if choice == "1":
            self.handle_add_task()
        elif choice == "2":
            self.handle_view_tasks()
        elif choice == "3":
            self.handle_update_task()
        elif choice == "4":
            self.handle_delete_task()
        elif choice == "5":
            self.handle_toggle_task_status()
        elif choice == "6":
            self.display_message("Thank you for using the Todo CLI App. Goodbye!")
            return False
        else:
            self.display_message("Invalid choice. Please enter a number between 1 and 6.")
        return True
"""
Main entry point for the Todo CLI application.

This module initializes and runs the application.
"""

import sys
import os
# Add the project root directory to the path so modules can be imported
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)

from src.services.task_store import TaskStore
from src.services.task_service import TaskService
from src.cli.cli_interface import CLIInterface


def main():
    """
    Entry point function that initializes and runs the application.
    """
    print("Welcome to the Todo CLI Application!")
    print("Initializing application...")

    try:
        # Initialize the application 
        task_store = TaskStore()
        task_service = TaskService(task_store)
        cli_interface = CLIInterface(task_service)

        print("Application initialized successfully!")
        print("Starting the main application loop...")

        # Main application loop
        run_app(cli_interface)

    except Exception as e:
        print(f"Error initializing application: {str(e)}")
        print("Application failed to start.")
        return 1

    print("Application terminated successfully.")
    return 0


def run_app(cli_interface: CLIInterface):
    """
    Main application loop that displays menu and processes commands.

    Args:
        cli_interface: The CLI interface instance to use
    """
    running = True
    while running:
        try:
            # Display the menu
            cli_interface.display_menu()

            # Get user input
            choice = cli_interface.get_user_input("Enter your choice (1-6): ")

            # Process the user's choice
            running = cli_interface.handle_user_input(choice)

        except KeyboardInterrupt:
            print("\n\nApplication interrupted by user. Exiting...")
            break
        except Exception as e:
            print(f"An unexpected error occurred: {str(e)}")
            print("The application will continue running. Please try again.")
            continue

    print("Thank you for using the Todo CLI App!")


if __name__ == "__main__":
    exit_code = main()
    exit(exit_code)
# Todo CLI Application

A command-line based todo application that manages tasks entirely in memory. This application follows a menu-driven interface with clear prompts and human-readable output.

## Features

- Add new tasks with titles and optional descriptions
- View all tasks with ID, title, description, and status
- Update existing task titles and descriptions
- Delete tasks by ID
- Mark tasks as complete/incomplete
- Menu-driven interface for easy navigation

## Requirements

- Python 3.13+ (as required by constitution)

## Installation

1. Clone or download this repository
2. Ensure you have Python 3.13+ installed on your system

## Running the Application

To run the application, navigate to the project root directory and execute:

```bash
python src/main.py
```

## Usage

Once the application starts, you'll see a menu with the following options:

1. **Add Task** - Create a new task with title and optional description
2. **View Tasks** - Display all tasks with ID, title, description, and status
3. **Update Task** - Modify an existing task's title or description
4. **Delete Task** - Remove a task by its ID
5. **Mark Task Complete/Incomplete** - Toggle the completion status of a task
6. **Exit** - Quit the application

## Data Persistence

All data is stored in memory only. When you exit the application, all tasks will be lost. This is intentional based on the application requirements.

## Architecture

The application follows clean architecture principles with separation of concerns:

- `src/models/` - Data models and validation logic
- `src/services/` - Business logic and operations
- `src/cli/` - Command-line interface and user interaction
- `src/lib/` - Utility functions and helpers

## Project Structure

```
src/
├── main.py              # Application entry point
├── models/
│   └── task.py          # Task data model
├── services/
│   ├── task_service.py  # Business logic for task operations
│   └── task_store.py    # In-memory storage for tasks
├── cli/
│   └── cli_interface.py # Menu-driven CLI interface
└── lib/
    └── utils.py         # Utility functions (ID generation, validation, etc.)
```
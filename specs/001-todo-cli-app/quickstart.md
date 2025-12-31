# Quickstart Guide: Todo CLI App

**Date**: 2025-12-30
**Feature**: Todo CLI App
**Branch**: 001-todo-cli-app

## Getting Started

### Prerequisites
- Python 3.13+ installed on your system

### Setup
1. Ensure you're in the project root directory
2. The application entry point is at `src/main.py`
3. No additional setup required - the application runs in memory only

### Running the Application
```bash
python src/main.py
```

### Main Menu Options
Once the application starts, you'll see a menu with the following options:
1. Add Task - Create a new task with title and optional description
2. View Tasks - Display all tasks with ID, title, description, and status
3. Update Task - Modify an existing task's title or description
4. Delete Task - Remove a task by its ID
5. Mark Task Complete/Incomplete - Toggle the completion status of a task
6. Exit - Quit the application

### Example Usage
1. Select "Add Task" to create a new task
2. Enter a title when prompted
3. Optionally enter a description
4. The system will assign a unique ID and mark it as incomplete
5. Use "View Tasks" to see all your tasks
6. Use other menu options to manage your tasks as needed

### Error Handling
- If you enter an invalid task ID, the system will show a helpful error message
- Input validation prevents empty titles and other invalid data
- The application will continue running even if you make an error

### Data Persistence
- All data is stored in memory only
- When you exit the application, all tasks will be lost
- This is intentional based on the application requirements

### Validation
Run the application and test each menu option to ensure all functionality works correctly.
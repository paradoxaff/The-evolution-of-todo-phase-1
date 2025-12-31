# API Contracts: Todo CLI App

**Date**: 2025-12-30
**Feature**: Todo CLI App
**Branch**: 001-todo-cli-app

## Task Management Operations

### Add Task
- **Command**: User selects option 1 from main menu
- **Input**:
  - title (required, string, 1-200 characters)
  - description (optional, string, 0-1000 characters)
- **Output**:
  - Success: Task object with generated ID and "Incomplete" status
  - Error: Error message string
- **Behavior**: Creates a new task with unique ID and adds to in-memory storage

### View Tasks
- **Command**: User selects option 2 from main menu
- **Input**: None
- **Output**:
  - Success: List of Task objects (ID, title, description, status)
  - Error: Error message string
- **Behavior**: Returns all tasks in the in-memory storage

### Update Task
- **Command**: User selects option 3 from main menu
- **Input**:
  - task_id (required, string)
  - new_title (optional, string, 1-200 characters)
  - new_description (optional, string, 0-1000 characters)
- **Output**:
  - Success: Updated Task object
  - Error: Error message string
- **Behavior**: Updates specified task fields if task exists

### Delete Task
- **Command**: User selects option 4 from main menu
- **Input**:
  - task_id (required, string)
- **Output**:
  - Success: Confirmation message
  - Error: Error message string
- **Behavior**: Removes task from in-memory storage if it exists

### Mark Task Complete/Incomplete
- **Command**: User selects option 5 from main menu
- **Input**:
  - task_id (required, string)
- **Output**:
  - Success: Updated Task object with toggled status
  - Error: Error message string
- **Behavior**: Toggles the status between "Complete" and "Incomplete"

### Exit
- **Command**: User selects option 6 from main menu
- **Input**: None
- **Output**: Application termination
- **Behavior**: Gracefully exits the application
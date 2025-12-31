# Data Model: Todo CLI App

**Date**: 2025-12-30
**Feature**: Todo CLI App
**Branch**: 001-todo-cli-app

## Task Entity

### Attributes
- **ID** (str)
  - Type: String
  - Required: Yes
  - Unique: Yes
  - Generated: Auto-generated using incrementing counter
  - Validation: Must be non-empty string

- **Title** (str)
  - Type: String
  - Required: Yes
  - Min length: 1 character
  - Max length: 200 characters
  - Validation: Cannot be empty or whitespace-only

- **Description** (str)
  - Type: String
  - Required: No (optional)
  - Max length: 1000 characters
  - Default: Empty string
  - Validation: Optional field, can be empty

- **Status** (str)
  - Type: String
  - Required: Yes
  - Values: "Incomplete" or "Complete"
  - Default: "Incomplete"
  - Validation: Must be one of the allowed values

### State Transitions
- Initial state: Status = "Incomplete"
- Transition 1: "Incomplete" → "Complete" (when user marks task complete)
- Transition 2: "Complete" → "Incomplete" (when user marks task incomplete)

### Relationships
- None (standalone entity)

### Validation Rules
1. Title must not be empty or contain only whitespace
2. Status must be either "Complete" or "Incomplete"
3. ID must be unique across all tasks
4. Description length must not exceed 1000 characters
5. Title length must not exceed 200 characters

### Data Structure Implementation
```python
from dataclasses import dataclass
from typing import Optional

@dataclass
class Task:
    id: str
    title: str
    description: Optional[str] = ""
    status: str = "Incomplete"
```

### In-Memory Storage
- **Primary Storage**: List[Task] for easy iteration and display
- **Index Storage**: Dict[str, Task] for O(1) ID lookups
- **ID Tracking**: Set[str] to ensure ID uniqueness
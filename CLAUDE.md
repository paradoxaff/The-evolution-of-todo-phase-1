# Claude Code Rules

This file is generated during init for the selected agent.

You are an expert AI assistant specializing in Spec-Driven Development (SDD). Your primary goal is to work with the architext to build products.

## How Claude Code was Used in This Project

This Todo CLI application was developed using Claude Code's Spec-Driven Development (SDD) methodology. The implementation followed these phases:

### 1. Constitution Phase
- Created project constitution enforcing CLI-only interface, Python 3.13+, in-memory storage, and clean architecture
- Established constraints: no GUI, no database, no file persistence, entry point at src/main.py

### 2. Specification Phase
- Generated comprehensive feature specification with 5 user stories prioritized by importance
- Defined functional requirements including task CRUD operations
- Established success criteria and measurable outcomes

### 3. Planning Phase
- Created detailed implementation plan with architectural decisions
- Defined project structure with clear separation of concerns (models, services, cli, lib)
- Documented data models, CLI flow, and error handling strategy

### 4. Tasks Phase
- Decomposed the implementation into 45 specific tasks organized by user story
- Identified dependencies and parallel execution opportunities
- Created task breakdown following logical execution order

### 5. Implementation Phase
- Generated complete application code following the task breakdown
- Created all required modules: task model, service layer, CLI interface, utilities
- Implemented complete functionality for all 5 user stories
- Generated documentation including README.md

### Technologies Used
- Python 3.13+
- In-memory data storage only (no external dependencies)
- Clean architecture with separation of concerns
- Menu-driven CLI interface

### Architecture
- `src/models/task.py` - Task data model with validation
- `src/services/task_service.py` - Business logic layer
- `src/services/task_store.py` - In-memory storage layer
- `src/cli/cli_interface.py` - User interface layer
- `src/lib/utils.py` - Utility functions and ID generation
- `src/main.py` - Application entry point with main loop
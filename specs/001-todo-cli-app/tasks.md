# Tasks: Todo CLI App

**Input**: Design documents from `/specs/001-todo-cli-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure per implementation plan in src/
- [x] T002 Initialize Python project with src/main.py entry point
- [x] T003 [P] Create directory structure: src/models/, src/services/, src/cli/, src/lib/

---
## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [x] T004 Create Task data model in src/models/task.py with ID, title, description, status
- [x] T005 [P] Create in-memory task store with List[Task] and Dict[str, Task] in src/services/task_store.py
- [x] T006 [P] Create unique ID generator utility in src/lib/utils.py
- [x] T007 Create basic CLI menu system in src/cli/cli_interface.py
- [x] T008 Create application loop in src/main.py
- [x] T009 [P] Create input validation utilities in src/lib/utils.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---
## Phase 3: User Story 1 - Add New Tasks (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new tasks with title and optional description

**Independent Test**: Can be fully tested by running the CLI app, selecting the "Add Task" option, entering a title, and verifying that the task appears in the task list with a unique ID and "Incomplete" status.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T010 [P] [US1] Unit test for add_task functionality in tests/unit/test_task_service.py
- [ ] T011 [P] [US1] Integration test for adding tasks via CLI in tests/integration/test_cli_add_task.py

- [x] T012 [P] [US1] Create add_task function in src/services/task_service.py
- [x] T013 [US1] Implement CLI handler for adding tasks in src/cli/cli_interface.py
- [x] T014 [US1] Add command handler for Add Task menu option in src/cli/cli_interface.py
- [x] T015 [US1] Implement input validation for task creation in src/lib/utils.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---
## Phase 4: User Story 2 - View All Tasks (Priority: P2)

**Goal**: Allow users to see all their tasks with ID, title, description, and status

**Independent Test**: Can be fully tested by adding one or more tasks and then selecting the "View Tasks" option to verify all tasks are displayed with correct information.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T016 [P] [US2] Unit test for get_all_tasks functionality in tests/unit/test_task_service.py
- [ ] T017 [P] [US2] Integration test for viewing tasks via CLI in tests/integration/test_cli_view_tasks.py

- [x] T018 [P] [US2] Create get_all_tasks function in src/services/task_service.py
- [x] T019 [US2] Implement CLI handler for viewing tasks in src/cli/cli_interface.py
- [x] T020 [US2] Add command handler for View Tasks menu option in src/cli/cli_interface.py
- [x] T021 [US2] Create task display formatting utility in src/lib/utils.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---
## Phase 5: User Story 3 - Update Task Details (Priority: P3)

**Goal**: Allow users to modify existing task's title or description by ID

**Independent Test**: Can be fully tested by adding a task, then selecting "Update Task", providing the ID and new details, and verifying the changes are reflected when viewing tasks.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T022 [P] [US3] Unit test for update_task functionality in tests/unit/test_task_service.py
- [ ] T023 [P] [US3] Integration test for updating tasks via CLI in tests/integration/test_cli_update_task.py

- [x] T024 [P] [US3] Create update_task function in src/services/task_service.py
- [x] T025 [US3] Implement CLI handler for updating tasks in src/cli/cli_interface.py
- [x] T026 [US3] Add command handler for Update Task menu option in src/cli/cli_interface.py
- [x] T027 [US3] Implement validation for update operations in src/lib/utils.py

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---
## Phase 6: User Story 4 - Delete Tasks (Priority: P4)

**Goal**: Allow users to remove tasks by providing their ID

**Independent Test**: Can be fully tested by adding a task, then selecting "Delete Task", providing the ID, and verifying the task no longer appears in the task list.

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [ ] T028 [P] [US4] Unit test for delete_task functionality in tests/unit/test_task_service.py
- [ ] T029 [P] [US4] Integration test for deleting tasks via CLI in tests/integration/test_cli_delete_task.py

- [x] T030 [P] [US4] Create delete_task function in src/services/task_service.py
- [x] T031 [US4] Implement CLI handler for deleting tasks in src/cli/cli_interface.py
- [x] T032 [US4] Add command handler for Delete Task menu option in src/cli/cli_interface.py
- [x] T033 [US4] Implement validation for delete operations in src/lib/utils.py

**Checkpoint**: At this point, User Stories 1, 2, 3 AND 4 should all work independently

---
## Phase 7: User Story 5 - Mark Task Complete/Incomplete (Priority: P5)

**Goal**: Allow users to toggle completion status of tasks by ID

**Independent Test**: Can be fully tested by adding a task, then selecting "Mark Complete/Incomplete", providing the ID, and verifying the status changes appropriately.

### Tests for User Story 5 (OPTIONAL - only if tests requested) ⚠️

- [ ] T034 [P] [US5] Unit test for toggle_task_status functionality in tests/unit/test_task_service.py
- [ ] T035 [P] [US5] Integration test for toggling task status via CLI in tests/integration/test_cli_toggle_status.py

- [x] T036 [P] [US5] Create toggle_task_status function in src/services/task_service.py
- [x] T037 [US5] Implement CLI handler for toggling task status in src/cli/cli_interface.py
- [x] T038 [US5] Add command handler for Mark Complete/Incomplete menu option in src/cli/cli_interface.py
- [x] T039 [US5] Implement validation for status toggle operations in src/lib/utils.py

**Checkpoint**: All user stories should now be independently functional

---
## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T040 [P] Add comprehensive error handling and user-friendly messages in all modules
- [x] T041 [P] Documentation updates in src/README.md
- [x] T042 Code cleanup and refactoring
- [ ] T043 [P] Additional unit tests (if requested) in tests/unit/
- [x] T044 Security hardening
- [x] T045 Run quickstart.md validation

---
## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3 → P4 → P5)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable
- **User Story 5 (P5)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3/US4 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---
## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Unit test for add_task functionality in tests/unit/test_task_service.py"
Task: "Integration test for adding tasks via CLI in tests/integration/test_cli_add_task.py"

# Launch all implementation for User Story 1 together:
Task: "Create add_task function in src/services/task_service.py"
Task: "Implement CLI handler for adding tasks in src/cli/cli_interface.py"
```

---
## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
3. Stories complete and integrate independently

---
## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
<!-- Sync Impact Report:
Version change: N/A -> 1.0.0
Modified principles: N/A (new constitution)
Added sections: All sections (new constitution)
Removed sections: N/A
Templates requiring updates: All templates need to be checked for alignment with new principles
Follow-up TODOs: None
-->

# Todo App Constitution

## Core Principles

### I. Hackathon Compliance (NON-NEGOTIABLE)
This project operates under strict hackathon evaluation criteria; All development follows the Spec-Driven Development workflow; No manual code writing allowed - all code must be generated from specs only
<!-- Example: Every feature starts as a standalone library; Libraries must be self-contained, independently testable, documented; Clear purpose required - no organizational-only libraries -->

### II. CLI-Only Interface
The application is strictly command-line based; No GUI, web, API, or frontend components allowed; All user interaction occurs through CLI commands and text-based I/O
<!-- Example: Every library exposes functionality via CLI; Text in/out protocol: stdin/args → stdout, errors → stderr; Support JSON + human-readable formats -->

### III. Spec-Driven Development (NON-NEGOTIABLE)
All code generation must be justified by specifications; Every feature must be explicitly defined in the spec before implementation; No speculative or premature feature development allowed
<!-- Example: TDD mandatory: Tests written → User approved → Tests fail → Then implement; Red-Green-Refactor cycle strictly enforced -->

### IV. Python 3.13+ Standard
All code must be written in Python 3.13+; Strict adherence to modern Python syntax and features; Compatibility with specified Python version required
<!-- Example: Focus areas requiring integration tests: New library contract tests, Contract changes, Inter-service communication, Shared schemas -->

### V. In-Memory Storage Only
Data storage limited to in-memory only; No file system persistence, no database connections; All data exists only during runtime and is lost upon termination
<!-- Example: Text I/O ensures debuggability; Structured logging required; Or: MAJOR.MINOR.BUILD format; Or: Start simple, YAGNI principles -->

### VI. Entry Point Constraint
Application entry point must be src/main.py; All execution flows originate from this single entry file; Clean architecture patterns required with proper layer separation

## Additional Constraints

Technology stack requirements:
- Language: Python 3.13+
- Runtime: CLI-based execution only
- Storage: In-memory data structures only (no persistence)
- Architecture: Clean architecture with layered design
- Entry point: src/main.py file

Project structure:
- Source code: src/ directory
- Tests: tests/ directory (if needed)
- Documentation: docs/ directory (if needed)
- No external dependencies beyond Python standard library unless explicitly specified

## Development Workflow

Spec-Driven Development workflow required:
1. Constitution (current document) defines project constraints
2. Spec: Feature requirements documented before implementation
3. Tasks: Testable tasks derived from spec
4. Plan: Architecture decisions documented
5. Implement: Code generation from spec only

Quality gates:
- All code must be justified by spec
- No manual code changes allowed
- All features must be CLI-based
- Storage must be in-memory only
- Entry point must be src/main.py

## Governance

This constitution supersedes all other development practices for this project. All code changes must comply with these principles. Amendments require explicit documentation and approval.

**Version**: 1.0.0 | **Ratified**: 2025-12-30 | **Last Amended**: 2025-12-30

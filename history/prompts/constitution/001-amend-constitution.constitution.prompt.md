---
id: 1
title: amend-constitution
stage: constitution
date: 2025-12-30
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: Claude Code
command: /sp.constitution
labels: [constitution, hackathon, spec-driven-development]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
 - .specify/templates/plan-template.md
 - .specify/templates/spec-template.md
 - .specify/templates/tasks-template.md
tests:
 - none
---

## Prompt

You are Claude Code operating under Spec-Kit Plus.

Global Rules (NON-NEGOTIABLE):
- This project is evaluated under a hackathon.
- The engineer must NOT write code manually.
- All code MUST be generated from specs only.
- Spec-Driven Development is mandatory.
- Every feature must be justified by the spec.
- The application is strictly CLI-based.
- No GUI, no web, no API, no frontend.
- Language: Python 3.13+
- Storage: In-memory only (no files, no DB).
- Entry file MUST be src/main.py
- Clean architecture and readable code required.
- Follow Agentic Dev Stack workflow:
  Constitution → Spec → Tasks → Plan → Implement
- Phase I only. No future-phase leakage.

Acknowledge and confirm compliance.

## Response snapshot

Updated the project constitution to reflect the hackathon-specific requirements and constraints. The new constitution enforces:
1. Hackathon compliance and Spec-Driven Development workflow
2. CLI-only interface with no GUI/web/API components
3. Python 3.13+ requirement
4. In-memory storage only (no file persistence)
5. Entry point constraint at src/main.py
6. Clean architecture patterns

Also updated dependent templates (plan, spec, tasks) to align with these constitutional requirements.

## Outcome

- ✅ Impact: Updated constitution with 6 core principles and aligned templates
- 🧪 Tests: No tests affected
- 📁 Files: 4 files updated (.specify/memory/constitution.md, .specify/templates/plan-template.md, .specify/templates/spec-template.md, .specify/templates/tasks-template.md)
- 🔁 Next prompts: Proceed with feature specification using /sp.specify
- 🧠 Reflection: Constitution now properly constrains the project to hackathon requirements

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Begin feature specification with /sp.specify
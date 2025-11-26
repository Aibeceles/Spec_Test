# Tasks: Python Hello World Library

**Input**: Design documents from `/specs/001-hello-world-library/`  
**Prerequisites**: plan.md, spec.md, data-model.md, contracts/function-api.md, quickstart.md, research.md

**Tests**: Test-first development (TDD) is REQUIRED per Constitution Article III. All tests must be written, approved, and verified to fail before implementation.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project structure**: `hello_world/`, `tests/` at repository root
- Package structure:
  - `hello_world/__init__.py` - Package exports
  - `hello_world/core.py` - Core greeting logic
  - `hello_world/__main__.py` - CLI entry point
- Test structure:
  - `tests/contract/` - Function signature tests
  - `tests/integration/` - CLI integration tests
  - `tests/unit/` - Unit tests

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create project directory structure: hello_world/, tests/contract/, tests/integration/, tests/unit/
- [ ] T002 Create pyproject.toml with Python 3.11+ requirement and pytest dev dependency
- [ ] T003 [P] Create hello_world/__init__.py (empty initially)
- [ ] T004 [P] Create README.md with project overview and placeholder usage examples
- [ ] T005 [P] Create .gitignore for Python projects (ignore __pycache__, *.pyc, .pytest_cache, dist/, build/)

**Checkpoint**: Project structure ready for implementation

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T006 Create hello_world/core.py with function stubs (empty functions with type hints)
- [ ] T007 Add type hints: `from typing import Optional` (for Python 3.9 compatibility fallback)

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Basic Greeting Functionality (Priority: P1) 🎯 MVP

**Goal**: Implement core greeting function that returns "Hello, World!" by default

**Independent Test**: Import greet() function and call with no arguments → returns "Hello, World!"

### Tests for User Story 1 (TDD - Write FIRST)

> **CONSTITUTIONAL REQUIREMENT**: Write these tests FIRST, get user approval, ensure they FAIL before implementation

- [ ] T008 [P] [US1] Write contract test for greet() signature in tests/contract/test_greet_contract.py
- [ ] T009 [P] [US1] Write unit test for default greeting in tests/unit/test_core.py
- [ ] T010 [P] [US1] Write unit test for None handling in tests/unit/test_core.py
- [ ] T011 [US1] Run tests and verify they FAIL (Red phase) - document failure in commit message
- [ ] T012 [US1] Get test approval from user/team before proceeding to implementation

### Implementation for User Story 1

- [ ] T013 [US1] Implement greet() function with default "World" parameter in hello_world/core.py
- [ ] T014 [US1] Add basic input validation (handle None) in hello_world/core.py
- [ ] T015 [US1] Export greet() in hello_world/__init__.py (__all__ = ['greet'])
- [ ] T016 [US1] Run tests and verify they PASS (Green phase)
- [ ] T017 [US1] Verify acceptance scenario: greet() returns "Hello, World!"
- [ ] T018 [US1] Verify acceptance scenario: greet(None) returns "Hello, World!"
- [ ] T019 [US1] Verify acceptance scenario: consistent output on multiple calls

**Checkpoint**: At this point, User Story 1 should be fully functional - basic greeting works! 🎯

---

## Phase 4: User Story 2 - Custom Name Greetings (Priority: P2)

**Goal**: Enable personalized greetings with custom names

**Independent Test**: Call greet("Alice") → returns "Hello, Alice!"

### Tests for User Story 2 (TDD - Write FIRST)

> **CONSTITUTIONAL REQUIREMENT**: Write these tests FIRST, ensure they FAIL before implementation

- [ ] T020 [P] [US2] Write unit test for custom name greeting in tests/unit/test_core.py
- [ ] T021 [P] [US2] Write unit test for empty string handling in tests/unit/test_core.py
- [ ] T022 [P] [US2] Write unit test for whitespace stripping in tests/unit/test_core.py
- [ ] T023 [P] [US2] Write unit test for Unicode character support in tests/unit/test_core.py
- [ ] T024 [P] [US2] Write unit test for control character filtering in tests/unit/test_core.py
- [ ] T025 [P] [US2] Write unit test for name length limiting (100 char max) in tests/unit/test_core.py
- [ ] T026 [US2] Run tests and verify they FAIL (Red phase)
- [ ] T027 [US2] Get test approval before proceeding

### Implementation for User Story 2

- [ ] T028 [US2] Implement _sanitize_name() helper function in hello_world/core.py
- [ ] T029 [US2] Add whitespace stripping logic to _sanitize_name() in hello_world/core.py
- [ ] T030 [US2] Add empty string fallback to "World" in _sanitize_name() in hello_world/core.py
- [ ] T031 [US2] Add control character filtering using str.isprintable() in hello_world/core.py
- [ ] T032 [US2] Add length limiting (100 char max) in _sanitize_name() in hello_world/core.py
- [ ] T033 [US2] Update greet() to use _sanitize_name() in hello_world/core.py
- [ ] T034 [US2] Run tests and verify they PASS (Green phase)
- [ ] T035 [US2] Verify acceptance scenario: greet("Alice") returns "Hello, Alice!"
- [ ] T036 [US2] Verify acceptance scenario: greet("") returns "Hello, World!"
- [ ] T037 [US2] Verify acceptance scenario: Unicode names work correctly

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently - customization works!

---

## Phase 5: User Story 3 - Command-Line Interface (Priority: P3)

**Goal**: Provide CLI access to greeting functionality

**Independent Test**: Run `python -m hello_world` → prints "Hello, World!" to stdout

### Tests for User Story 3 (TDD - Write FIRST)

> **CONSTITUTIONAL REQUIREMENT**: Write these tests FIRST, ensure they FAIL before implementation

- [ ] T038 [P] [US3] Write integration test for CLI default output in tests/integration/test_cli_integration.py
- [ ] T039 [P] [US3] Write integration test for CLI with --name argument in tests/integration/test_cli_integration.py
- [ ] T040 [P] [US3] Write integration test for CLI help display in tests/integration/test_cli_integration.py
- [ ] T041 [P] [US3] Write integration test for CLI exit codes in tests/integration/test_cli_integration.py
- [ ] T042 [P] [US3] Write unit test for argument parsing in tests/unit/test_cli.py
- [ ] T043 [US3] Run tests and verify they FAIL (Red phase)
- [ ] T044 [US3] Get test approval before proceeding

### Implementation for User Story 3

- [ ] T045 [US3] Create hello_world/__main__.py with main() function stub
- [ ] T046 [US3] Implement argument parser using argparse in hello_world/__main__.py
- [ ] T047 [US3] Add --name argument definition in hello_world/__main__.py
- [ ] T048 [US3] Add --help/-h flag handling in hello_world/__main__.py
- [ ] T049 [US3] Implement main() logic: parse args → call greet() → print to stdout in hello_world/__main__.py
- [ ] T050 [US3] Add if __name__ == "__main__" guard and main() call in hello_world/__main__.py
- [ ] T051 [US3] Update pyproject.toml with [project.scripts] entry point (optional convenience)
- [ ] T052 [US3] Run tests and verify they PASS (Green phase)
- [ ] T053 [US3] Verify acceptance scenario: `python -m hello_world` prints "Hello, World!"
- [ ] T054 [US3] Verify acceptance scenario: `python -m hello_world --name Alice` prints "Hello, Alice!"
- [ ] T055 [US3] Verify acceptance scenario: `python -m hello_world --help` displays usage

**Checkpoint**: All user stories should now be independently functional - CLI works!

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T056 [P] Add docstrings to greet() function in hello_world/core.py
- [ ] T057 [P] Add docstrings to _sanitize_name() function in hello_world/core.py
- [ ] T058 [P] Add docstrings to main() function in hello_world/__main__.py
- [ ] T059 [P] Update README.md with installation instructions
- [ ] T060 [P] Update README.md with library usage examples
- [ ] T061 [P] Update README.md with CLI usage examples
- [ ] T062 [P] Add package metadata to pyproject.toml (version, description, author, license)
- [ ] T063 Run full test suite with pytest -v
- [ ] T064 Verify all acceptance criteria from spec.md are met
- [ ] T065 Run quickstart.md validation scenarios manually
- [ ] T066 Test installation with `pip install .` in clean environment
- [ ] T067 [P] Add LICENSE file (choose appropriate license)
- [ ] T068 [P] Add CHANGELOG.md with version 1.0.0 entry
- [ ] T069 Code cleanup and refactoring (if needed)
- [ ] T070 Performance verification: Run quickstart.md performance tests

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-5)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Phase 6)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories ✅ INDEPENDENT
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - Builds on US1 but independently testable ✅ INDEPENDENT
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - Uses US1/US2 but independently testable ✅ INDEPENDENT

### Within Each User Story

1. **Tests FIRST** (Constitutional requirement - Article III):
   - Write all tests for the story
   - Get tests approved
   - Verify tests FAIL (Red phase)
2. **Implementation SECOND**:
   - Helper functions before main functions
   - Core logic before integration
   - Verify tests PASS (Green phase)
3. **Validation THIRD**:
   - Run acceptance scenarios
   - Verify independent testability

### Parallel Opportunities

#### Phase 1 (Setup):
- T003, T004, T005 can run in parallel

#### Phase 2 (Foundational):
- T006 and T007 must be sequential

#### User Story 1 (P1):
- Tests: T008, T009, T010 can run in parallel
- Implementation: T013, T014 can run in parallel, then T015-T019 sequentially

#### User Story 2 (P2):
- Tests: T020-T025 can run in parallel
- Implementation: T028-T032 can run in parallel (different parts of same function)

#### User Story 3 (P3):
- Tests: T038-T042 can run in parallel
- Implementation: T045-T050 are sequential (building up __main__.py)

#### Phase 6 (Polish):
- T056, T057, T058, T059, T060, T061, T062, T067, T068 can all run in parallel

### Cross-Story Parallelization

Once Foundational phase (T006-T007) is complete:
- **Developer A** can work on US1 (T008-T019)
- **Developer B** can work on US2 (T020-T037) 
- **Developer C** can work on US3 (T038-T055)

All stories are independent and can be completed in any order!

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together:
Task: "Write contract test for greet() signature in tests/contract/test_greet_contract.py" (T008)
Task: "Write unit test for default greeting in tests/unit/test_core.py" (T009)
Task: "Write unit test for None handling in tests/unit/test_core.py" (T010)

# After tests pass review and fail:
# Launch implementation:
Task: "Implement greet() function with default parameter in hello_world/core.py" (T013)
Task: "Add basic input validation in hello_world/core.py" (T014)
```

## Parallel Example: User Story 2

```bash
# Launch all tests for User Story 2 together:
Task: "Write unit test for custom name greeting in tests/unit/test_core.py" (T020)
Task: "Write unit test for empty string handling in tests/unit/test_core.py" (T021)
Task: "Write unit test for whitespace stripping in tests/unit/test_core.py" (T022)
Task: "Write unit test for Unicode support in tests/unit/test_core.py" (T023)
Task: "Write unit test for control character filtering in tests/unit/test_core.py" (T024)
Task: "Write unit test for name length limiting in tests/unit/test_core.py" (T025)

# After implementation work:
Task: "Implement _sanitize_name() helper in hello_world/core.py" (T028-T032)
```

## Parallel Example: User Story 3

```bash
# Launch all tests for User Story 3 together:
Task: "Write integration test for CLI default in tests/integration/test_cli_integration.py" (T038)
Task: "Write integration test for CLI --name in tests/integration/test_cli_integration.py" (T039)
Task: "Write integration test for CLI help in tests/integration/test_cli_integration.py" (T040)
Task: "Write integration test for CLI exit codes in tests/integration/test_cli_integration.py" (T041)
Task: "Write unit test for argument parsing in tests/unit/test_cli.py" (T042)
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

**Fastest path to working library**:

1. Complete Phase 1: Setup (T001-T005) → ~10 minutes
2. Complete Phase 2: Foundational (T006-T007) → ~5 minutes
3. Complete Phase 3: User Story 1 (T008-T019) → ~30-45 minutes
4. **STOP and VALIDATE**: Test User Story 1 independently
5. You now have a working greeting library! 🎉

**Total MVP Time**: ~45-60 minutes

**MVP Deliverable**: Basic greeting function with tests, ready to use

### Incremental Delivery

**Add features progressively**:

1. **Day 1**: Complete Setup + Foundational + US1 → MVP ready (basic greeting)
2. **Day 2**: Add US2 → Customization feature ready (custom names with validation)
3. **Day 3**: Add US3 → CLI convenience ready (command-line interface)
4. **Day 4**: Polish → Production-ready (docs, package, testing)

Each day delivers independently testable value!

### Parallel Team Strategy

**With 3 developers**:

1. **Together** (30 min): Complete Setup (Phase 1) + Foundational (Phase 2)
2. **Parallel** (1-2 hours each):
   - **Developer A**: User Story 1 (T008-T019) - Core functionality
   - **Developer B**: User Story 2 (T020-T037) - Custom names
   - **Developer C**: User Story 3 (T038-T055) - CLI interface
3. **Together** (30 min): Polish phase (T056-T070) and final integration

**Total Time with 3 developers**: ~2-3 hours to completion!

### Solo Developer Strategy

**Working alone - priority order**:

1. Setup + Foundational → Foundation ready
2. **US1 first** (P1) → Test → MVP ready (deploy if needed)
3. **US2 next** (P2) → Test → Enhanced version (deploy if needed)
4. **US3 last** (P3) → Test → Full-featured (deploy)
5. Polish → Production-ready

**Stop at any checkpoint to deploy a working increment!**

---

## Notes

- **[P] tasks** = different files, no dependencies, safe to parallelize
- **[Story] label** maps task to specific user story for traceability
- **Each user story** should be independently completable and testable
- **TDD enforced**: Tests → Approval → Fail verification → Implementation → Pass verification
- **Commit after each task** or logical group for clear history
- **Stop at any checkpoint** to validate story independently
- **Avoid**: vague tasks, same file conflicts, cross-story dependencies that break independence

---

## Task Summary

**Total Tasks**: 70 tasks

**Task Breakdown by Phase**:
- Phase 1 (Setup): 5 tasks
- Phase 2 (Foundational): 2 tasks
- Phase 3 (US1 - Basic Greeting): 12 tasks
- Phase 4 (US2 - Custom Names): 18 tasks
- Phase 5 (US3 - CLI): 18 tasks
- Phase 6 (Polish): 15 tasks

**Task Breakdown by User Story**:
- User Story 1 (P1): 12 tasks (T008-T019) - MVP priority
- User Story 2 (P2): 18 tasks (T020-T037) - Enhancement
- User Story 3 (P3): 18 tasks (T038-T055) - Convenience

**Parallel Opportunities Identified**: 40 tasks marked [P] can be parallelized

**Independent Test Criteria**:
- ✅ US1: Call greet() → "Hello, World!" (no dependencies)
- ✅ US2: Call greet("Alice") → "Hello, Alice!" (no dependencies)
- ✅ US3: Run CLI → output verified (no dependencies)

**Suggested MVP Scope**: User Story 1 only (T001-T019) = 19 tasks

**Format Validation**: ✅ All tasks follow checklist format with Task ID, [P] markers, [Story] labels, and file paths

---

**Status**: ✅ COMPLETE - Task list ready for execution  
**Next**: Begin implementation with Phase 1 (Setup) or run `/speckit.implement`  
**Estimated Total Time**: 4-6 hours solo, 2-3 hours with 3 developers


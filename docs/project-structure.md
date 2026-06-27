# Project Structure

Book Tools is a local-first Python project for authors and producers working with ebooks, audiobooks, and videobooks.

The current version is only a clean project foundation. It does not implement audio analysis, FFmpeg integration, GUI code, or the future INaudio validator yet.

## Directory Tree

```text
book-tools/
  pyproject.toml
  README.md
  .gitignore
  docs/
    README.md
    AI.md
    CONTRIBUTING.md
    roadmap.md
    project-structure.md
    vision/
      000-vision.md
    architecture/
      000-overview.md
      001-domain-model.md
    specs/
      001-project-bootstrap.md
      002-architecture-consolidation.md
      003-domain-foundation.md
    adr/
      ADR-0001-local-first.md
      ADR-0002-project-structure.md
    reviews/
      001-architecture-review.md
  examples/
    README.md
  src/
    book_tools/
      __init__.py
      cli.py
      commands/
        __init__.py
      core/
        __init__.py
      domain/
        __init__.py
      infrastructure/
        __init__.py
      models/
        __init__.py
      tools/
        __init__.py
      utils/
        __init__.py
  tests/
    unit/
      test_cli.py
    integration/
      .gitkeep
    fixtures/
      .gitkeep
```

## File Purposes

### `pyproject.toml`

Defines the Python project metadata, build system, dependencies, optional development dependencies, pytest configuration, and the CLI entry point.

The CLI command is registered as `book-tools` and points to `book_tools.cli:app`.

### `README.md`

Main project README.

Explains what Book Tools is, the current project status, what is implemented, what is intentionally not implemented yet, and how to set up the development environment.

It includes commands for creating a virtual environment, installing the project in editable mode, running the CLI, and running the tests.

### `.gitignore`

Excludes generated and local-only files from version control.

It covers common Python artifacts, packaging output, test caches, virtual environments, environment files, editor folders, and OS-specific files.

### `docs/README.md`

Explains how the documentation is organized.

It describes the purpose of the documentation files and folders: `roadmap.md`, `project-structure.md`, `AI.md`, `CONTRIBUTING.md`, `vision/`, `architecture/`, `specs/`, `adr/`, and `reviews/`.

### `docs/AI.md`

Defines how humans and AI assistants collaborate on the project.

It records roles, workflow expectations, and rules such as requiring a specification before implementation and keeping the repository as the source of truth.

### `docs/CONTRIBUTING.md`

Defines contribution expectations.

It emphasizes maintainability, specification-first work, passing tests, documentation updates, and avoiding unexplained dead code or TODOs.

### `docs/roadmap.md`

Defines the planned project roadmap from `v0.1` to `v1.0`.

It starts with the current foundation work in `v0.1` and gradually moves toward FFmpeg integration, audiobook metadata inspection, INaudio validation, structured reports, batch workflows, and a stable local toolset.

### `docs/project-structure.md`

Describes the current project structure, shows the directory tree, and explains the purpose of every file.

This document is intended as a compact onboarding reference for humans and AI assistants.

### `docs/vision/000-vision.md`

Describes the long-term purpose of Book Tools.

It covers the product philosophy, target audience, and non-goals so future implementation work can stay aligned with the local-first toolbox direction.

### `docs/architecture/000-overview.md`

Describes the initial architecture.

The architecture is local-first and layered:

- CLI layer
- Application layer
- Domain layer
- Infrastructure layer

It also records the principle that future tools should remain modular and that FFmpeg will be treated as a local external executable.

### `docs/architecture/001-domain-model.md`

Defines the conceptual domain vocabulary for Book Tools.

It describes projects, books, editions, assets, chapters, metadata, validation rules, validation results, validation reports, and tools. This is currently a conceptual model, not a completed Python implementation.

### `docs/specs/001-project-bootstrap.md`

Records the original bootstrap specification.

It includes the project brief, goals, scope, explicit exclusions, requirements, and acceptance criteria.

This file documents what the first project setup was meant to accomplish.

### `docs/specs/002-architecture-consolidation.md`

Records the architecture consolidation brief.

It defines the modular package layout, documentation additions, examples directory, and test structure required before implementing functional features.

### `docs/specs/003-domain-foundation.md`

Draft specification for the first Python implementation of the domain model.

It is intentionally not implemented yet. It defines the expected future domain objects, package exports, and tests while keeping functional behavior out of scope.

### `docs/adr/ADR-0001-local-first.md`

Architecture Decision Record for the local-first approach.

It explains why Book Tools is being built as a local-first application instead of a cloud-first application.

The main reasons are privacy, large media files, offline usefulness, and avoiding unnecessary dependency on accounts, uploads, hosting, or cloud availability.

### `docs/adr/ADR-0002-project-structure.md`

Architecture Decision Record for the modular source layout.

It documents why Book Tools separates CLI, commands, core application code, domain logic, infrastructure integrations, tools, shared models, and utilities.

### `docs/reviews/001-architecture-review.md`

Architecture review of the current repository.

It evaluates consistency between documentation and code, directory structure, package organization, separation of concerns, maintainability, simplification opportunities, and architectural risks.

### `examples/README.md`

Documents the purpose of the future examples directory.

This directory is reserved for small sample assets and metadata such as FLAC, WAV, EPUB, and metadata files. It should not contain private production files or large media assets.

### `src/book_tools/__init__.py`

Marks `book_tools` as a Python package.

It also defines the current package version: `0.1.0`.

### `src/book_tools/cli.py`

Contains the minimal command-line interface.

It uses Typer for CLI structure and Rich for terminal output.

Currently, it provides:

- `book-tools --help`
- `book-tools --version`

No actual ebook, audiobook, videobook, FFmpeg, or INaudio functionality is implemented yet.

### `src/book_tools/commands/__init__.py`

Marks `commands` as the package for future CLI command modules.

### `src/book_tools/core/__init__.py`

Marks `core` as the package for application orchestration and shared core services.

### `src/book_tools/domain/__init__.py`

Marks `domain` as the package for domain concepts and business rules.

Domain objects should represent Book Tools business vocabulary and rules. They should not depend on the CLI, filesystem, FFmpeg, configuration files, or other infrastructure.

### `src/book_tools/infrastructure/__init__.py`

Marks `infrastructure` as the package for local filesystem and external executable integrations.

### `src/book_tools/models/__init__.py`

Marks `models` as the package for shared data models.

Use `models` only for shared transport or representation objects that are not themselves core business concepts. If an object represents the publishing domain vocabulary, it belongs in `domain`.

### `src/book_tools/tools/__init__.py`

Marks `tools` as the package for independent tool implementations.

### `src/book_tools/utils/__init__.py`

Marks `utils` as the package for small reusable utilities.

Use `utils` as a last resort for genuinely generic helpers. Prefer placing code in a specific package when it belongs to CLI behavior, domain concepts, infrastructure, or a tool workflow.

### `tests/unit/test_cli.py`

Contains the initial CLI test.

It verifies that the help command runs successfully, the output includes the project command name, and the output includes the expected local-first project description.

### `tests/integration/.gitkeep`

Keeps the integration test directory in version control until integration tests are added.

### `tests/fixtures/.gitkeep`

Keeps the fixtures directory in version control until test fixtures are added.

## Current Acceptance Status

The project can be installed in editable mode:

```powershell
python -m pip install -e ".[dev]"
```

The CLI works:

```powershell
book-tools --help
```

The tests run successfully:

```powershell
python -m pytest
```

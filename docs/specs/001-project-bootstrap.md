# Spec 001: Project Bootstrap

## Brief

Create the initial foundation for Book Tools, a local-first Python project for authors and producers working with ebooks, audiobooks, and videobooks.

## Goals

- Establish a standard Python `src` layout.
- Add project packaging through `pyproject.toml`.
- Add a minimal CLI entry point available as `book-tools`.
- Add initial tests.
- Create a documentation structure for roadmap, architecture, specifications, and architecture decisions.

## Scope

Included:

- `pyproject.toml`
- `README.md`
- `.gitignore`
- `src/book_tools/`
- `tests/`
- `docs/`
- A minimal Typer CLI using Rich for terminal output.

Excluded:

- INaudio validation logic.
- Audio analysis.
- FFmpeg or FFprobe integration.
- GUI code.
- Cloud services.

## Requirements

- The project is local-first, not cloud-first.
- The architecture is modular.
- FFmpeg will be used later as an external executable.
- Code clarity is more important than cleverness.
- Dependencies are limited to what is needed for the foundation.

## Acceptance Criteria

- The project can be installed in editable mode.
- Running `book-tools --help` works.
- Running tests works.
- The documentation structure exists and contains meaningful initial content.

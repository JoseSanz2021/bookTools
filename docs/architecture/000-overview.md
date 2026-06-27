# Architecture Overview

Book Tools is a local-first command-line application. It should run on a producer's machine, work with local files, and avoid requiring network services for core workflows.

## Layers

### CLI Layer

The CLI layer is the user-facing entry point. It parses commands and options, formats terminal output, and maps results to process exit codes. Typer is used for command definition and Rich is used for readable terminal output.

CLI entry point code lives in `src/book_tools/cli.py`. Future command modules should live in `src/book_tools/commands/`.

### Application Layer

The application layer will coordinate use cases such as validating an audiobook or generating a report. It should contain workflow logic without depending on presentation details.

Application orchestration belongs in `src/book_tools/core/`.

### Domain Layer

The domain layer will hold concepts such as projects, media assets, validation checks, and validation results. These objects should be plain, testable Python code.

Domain code belongs in `src/book_tools/domain/`. Shared data models belong in `src/book_tools/models/` when they are used across multiple tools or layers.

### Infrastructure Layer

The infrastructure layer will handle local file access and external executables such as FFmpeg and FFprobe. External commands should be wrapped behind small interfaces so validation logic remains easy to test.

Infrastructure code belongs in `src/book_tools/infrastructure/`.

### Tool Layer

Independent tools belong in `src/book_tools/tools/`. A future INaudio validator should be one tool module, not the shape of the whole application.

### Utility Layer

Small generic helpers may live in `src/book_tools/utils/`. Utility code should stay small and should not become a place for hidden domain behavior.

## Local-First Principles

- Files remain on the user's machine by default.
- Core tools do not require a cloud account or network connection.
- External dependencies such as FFmpeg are treated as local executables.
- Reports are written locally unless a future feature explicitly adds another destination.

## Modularity

Each tool should live behind a clear boundary. The future INaudio validator should not force ebook or videobook tools to inherit audiobook-specific assumptions.

The current package structure establishes these boundaries before functional implementation begins. Most packages are intentionally empty until there is a concrete feature that belongs there.

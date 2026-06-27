# ADR-0002: Modular Project Structure

## Status

Accepted

## Context

Book Tools is expected to grow beyond a single command. The project will eventually include independent tools for ebook, audiobook, and videobook workflows.

The first planned feature is an INaudio audiobook validator, but designing the source tree only around that validator would make later tools harder to add cleanly.

The project also needs clear boundaries between command-line presentation, workflow orchestration, domain rules, and infrastructure such as local files or external executables.

## Decision

Book Tools will use a modular source layout under `src/book_tools/`:

- `cli.py` for the Typer application entry point.
- `commands/` for command modules.
- `core/` for application orchestration and shared services.
- `domain/` for business rules and domain concepts.
- `infrastructure/` for local filesystem and external executable integrations.
- `tools/` for independent tool implementations.
- `models/` for shared data models.
- `utils/` for small reusable helpers.

These packages may start empty. Their purpose is to establish architectural boundaries before functional implementation begins.

## Consequences

- Future tools have clear places to live.
- CLI code can stay thin and avoid business logic.
- FFmpeg and other external dependencies can be isolated behind infrastructure modules.
- Tests can be organized by scope as unit or integration tests.
- The project starts with more directories than strictly needed, but the structure documents intended boundaries early.

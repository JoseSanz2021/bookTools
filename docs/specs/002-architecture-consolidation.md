# Spec 002 - Architecture Consolidation

**Status:** Accepted

**Author:** José Sanz + ChatGPT

**Implementation:** Completed

**Target Version:** v0.1

---

# Objective

Consolidate the project architecture before implementing any functional features.

Book Tools is intended to become a long-lived local-first toolbox for authors and publishers. The architecture should support future growth without requiring structural refactoring.

---

# Motivation

Book Tools is not a single application.

It is a platform of independent tools for:

- ebooks
- audiobooks
- videobooks

The architecture should prioritize clarity, modularity and maintainability.

---

# Architectural Principles

## Local First

All processing should happen locally whenever possible.

Cloud services are optional integrations and must never become mandatory.

---

## Modular Design

Every major capability must become an independent tool.

Examples:

- validator
- converter
- metadata
- report
- epub
- video

Shared functionality belongs in reusable modules.

---

## Separation of Concerns

The project should clearly separate:

- CLI
- Application
- Domain
- Infrastructure

Business logic must never live inside the CLI.

---

## Explicit over Clever

Readable code is preferred over clever code.

Future maintainability has higher priority than short implementations.

---

# Required Project Structure

Reorganize the source tree to prepare future growth.

```
src/
    book_tools/

        cli.py

        commands/

        core/

        domain/

        infrastructure/

        tools/

        models/

        utils/
```

Directories may initially contain only `__init__.py`.

The goal is to establish architectural boundaries before adding functionality.

---

# Documentation

Create:

```
docs/vision/
    000-vision.md
```

The vision document should describe:

- purpose
- philosophy
- target audience
- non-goals

---

Create:

```
docs/adr/ADR-0002-project-structure.md
```

Document why the modular architecture has been selected.

---

# Examples

Create:

```
examples/
    README.md
```

This directory will eventually contain:

- sample FLAC
- sample WAV
- sample EPUB
- sample metadata

---

# Tests

Prepare the following structure:

```
tests/

    unit/

    integration/

    fixtures/
```

Existing tests must continue to pass.

---

# Acceptance Criteria

- Existing CLI still works.
- Existing tests still pass.
- Documentation is updated.
- No functionality is added.
- No audio processing is implemented.
- Architecture is ready for future modules.

---

# Open Questions

- Should every tool expose both CLI and Python APIs?
- How should future plugins be discovered?
- Will Book Tools eventually support third-party extensions?
- Should configuration become project-based or user-based?

These questions remain intentionally open.

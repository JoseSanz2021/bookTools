# Spec 003 - Domain Foundation

**Status:** Draft

**Author:** José Sanz + ChatGPT

**Implementation:** Pending

**Target Version:** v0.1

---

# Objective

Create the first Python implementation of the Book Tools domain model.

This specification intentionally introduces **no functional behavior**.

Its goal is to establish the vocabulary of the application inside the source code.

---

# Motivation

The previous specifications defined:

* the project architecture;
* the documentation structure;
* the domain vocabulary.

This specification creates the corresponding Python domain objects.

Future functionality will be built on these objects.

---

# Design Principles

## Domain First

The domain model represents the business concepts.

It must not depend on:

* FFmpeg
* the command line
* configuration files
* external libraries
* file system operations

---

## Dataclasses

Use Python `dataclasses` whenever appropriate.

The initial domain objects represent data rather than behavior.

Business logic will be introduced incrementally in future specifications.

---

## Immutable by Default

Prefer immutable objects (`frozen=True`) whenever practical.

Mutability should be introduced only when there is a clear business reason.

---

## Explicit Types

All public attributes should use type annotations.

Avoid generic dictionaries where domain objects are more expressive.

---

# Initial Domain Objects

Create the following modules under:

```text
src/book_tools/domain/
```

## project.py

Represents a publishing project.

Contains:

* name
* books

---

## book.py

Represents a logical book.

Contains:

* title
* chapters
* editions

---

## edition.py

Represents one published edition.

Examples:

* EPUB
* Paperback
* Audiobook
* Videobook

Contains:

* format
* assets

---

## chapter.py

Represents one logical chapter.

Contains:

* title
* assets

---

## asset.py

Represents one physical file.

Contains:

* filename
* file type
* path

Do not access the filesystem.

The object only represents metadata known by the application.

---

## metadata.py

Represents descriptive metadata.

Initially this class may remain almost empty.

It exists to establish the domain vocabulary.

---

## validation.py

Create the following domain objects:

* ValidationRule
* ValidationResult
* ValidationReport

No validation logic should be implemented.

These objects only model the concepts.

---

# Relationships

The following relationships should already exist:

* Project contains Books.
* Book contains Chapters.
* Book contains Editions.
* Edition contains Assets.
* Assets may have Metadata.
* ValidationReport contains ValidationResults.

No persistence is required.

---

# Package Exports

Update the package so that the primary domain objects can be imported clearly.

Example:

```python
from book_tools.domain import Book
from book_tools.domain import Chapter
```

Avoid exposing internal implementation details.

---

# Tests

Create initial unit tests that verify:

* objects can be instantiated;
* relationships work correctly;
* type hints are respected where appropriate.

No filesystem access.

No FFmpeg.

No audio processing.

---

# Documentation

Update:

* `docs/architecture/001-domain-model.md`

Include a short note indicating that the conceptual model now has an initial Python implementation.

---

# Acceptance Criteria

* All domain objects exist.
* They are implemented as dataclasses where appropriate.
* The CLI continues to work.
* Existing tests continue to pass.
* New domain tests pass.
* No business logic has been implemented.
* No external dependencies have been added.

---

# Non Goals

This specification does **not** implement:

* audio analysis;
* FFmpeg integration;
* validators;
* reports;
* GUI;
* configuration.

Those will be introduced in future specifications.

---

# Open Questions

* Which objects should eventually become immutable?
* Should Asset become a base class for AudioAsset, EbookAsset and VideoAsset?
* Should ValidationRule become an abstract base class?
* Is Edition always required, or should a Book be allowed to contain Assets directly?

These questions remain intentionally open until functional requirements emerge.

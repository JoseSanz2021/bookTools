# ADR-0001: Build Local-First

## Status

Accepted

## Context

Book Tools is intended for authors and producers working with media files such as ebooks, audiobooks, and videobooks. These files can be large, private, unpublished, or contractually restricted.

A cloud-first design would make the earliest workflows depend on accounts, uploads, service availability, hosting cost, and privacy decisions that are not necessary for local validation and production tasks.

## Decision

Book Tools will be built as a local-first application. Core workflows should run on the user's machine and operate on local files without requiring a cloud service.

External tools such as FFmpeg may be used later, but they will be treated as local executables invoked by the application.

## Consequences

- Users can run core workflows without uploading private production files.
- The project can remain useful without a hosted backend.
- Installation and local dependency management become important parts of the user experience.
- Future cloud or collaboration features must be optional additions, not requirements for the core tools.

# Vision

Book Tools is a local-first toolbox for authors, narrators, producers, and publishers who work with ebooks, audiobooks, and videobooks.

## Purpose

The project exists to provide practical local tools for production workflows. It should help users inspect, validate, convert, and report on book-related media without forcing them to upload private work files to a remote service.

The first planned tool is an INaudio audiobook validator. The architecture is intentionally broader than that first feature so future ebook and videobook tools can be added without reshaping the project.

## Philosophy

Book Tools favors clear, boring, maintainable Python over clever abstractions.

Core principles:

- Process files locally by default.
- Keep tools modular and independently understandable.
- Separate CLI, application, domain, and infrastructure concerns.
- Treat FFmpeg and similar dependencies as explicit local executables.
- Make reports and diagnostics useful for real production decisions.

## Target Audience

Book Tools is intended for:

- Independent authors preparing digital editions.
- Audiobook producers checking deliverables.
- Publishers managing local production assets.
- Technical editors and production assistants who need repeatable checks.
- Developers extending local book production workflows.

## Non-Goals

Book Tools is not intended to be:

- A cloud-first media processing service.
- A hosted asset management platform.
- A GUI application at this stage.
- A replacement for professional editing or mastering tools.
- A hidden uploader of unpublished files.
- A monolithic application where every tool shares one large workflow.

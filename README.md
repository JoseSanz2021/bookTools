# Book Tools

Book Tools is a local-first Python project for authors and producers working with ebooks, audiobooks, and videobooks.

The project is starting with a small foundation: packaging, a command-line entry point, tests, and documentation. The first planned tool is an INaudio audiobook validator, but audio analysis is intentionally out of scope for this bootstrap.

## Project Status

Current version: `v0.1.0` foundation.

Implemented now:

- Standard Python `src` layout.
- Minimal `book-tools` command.
- Documentation structure for roadmap, architecture, specs, and decisions.
- Basic CLI test coverage.

Not implemented yet:

- INaudio validation.
- Audio metadata parsing.
- FFmpeg integration.
- GUI code.
- Cloud services.

## Development Setup

Create a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install the project in editable mode with development dependencies:

```powershell
python -m pip install -e ".[dev]"
```

Run the CLI:

```powershell
book-tools --help
```

Run tests:

```powershell
python -m pytest
```

## Documentation

Documentation starts in [docs/README.md](docs/README.md).

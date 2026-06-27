# Roadmap

## v0.1 - Project Foundation

- Create the Python package structure.
- Add a minimal CLI entry point.
- Establish documentation folders for roadmap, architecture, specs, and ADRs.
- Add initial test coverage for the CLI.

## v0.2 - INaudio Validator Planning

- Document the INaudio validation scope.
- Define input formats and expected reports.
- Identify required metadata, audio properties, and FFmpeg command needs.
- Add fixture strategy for future tests.

## v0.3 - FFmpeg Integration Layer

- Add a small wrapper for invoking FFmpeg and FFprobe as external executables.
- Keep executable discovery local and explicit.
- Add tests around command construction and error handling.

## v0.4 - Audiobook Metadata Inspection

- Extract audiobook file metadata through FFprobe.
- Normalize metadata into internal Python models.
- Report missing or inconsistent metadata without performing full validation.

## v0.5 - Initial INaudio Validation

- Implement the first useful set of INaudio checks.
- Produce human-readable terminal output.
- Return predictable exit codes for pass, fail, and tool errors.

## v0.6 - Structured Reports

- Add machine-readable report output.
- Support saving validation reports locally.
- Document report fields and compatibility expectations.

## v0.7 - Batch Workflows

- Validate multiple audiobook files or folders.
- Summarize batch results.
- Keep individual report details accessible.

## v0.8 - Ebook and Videobook Tool Planning

- Document candidate ebook and videobook workflows.
- Define module boundaries so new tools do not complicate the audiobook validator.

## v0.9 - Release Hardening

- Improve diagnostics and error messages.
- Expand tests with realistic fixtures.
- Document installation, troubleshooting, and supported platforms.

## v1.0 - Stable Local Toolset

- Provide a stable CLI for the first production-ready workflows.
- Maintain local-first operation with no required cloud dependency.
- Publish complete user and developer documentation.

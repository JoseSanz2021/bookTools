# Domain Model

**Status:** Draft

**Author:** José Sanz + ChatGPT

**Version:** 0.1

---

# Purpose

This document defines the core concepts used throughout Book Tools.

The objective is to establish a common language before implementing functionality.

Technology does not define the project.

The domain does.

---

# Core Principles

* Every concept should have one clear meaning.
* Similar concepts should not overlap.
* The same word should never mean different things.
* Code should reflect this vocabulary.

---

# Core Entities

## Project

A Project represents a complete publishing work.

Examples:

* A novel
* An audiobook
* A videobook

A project contains one or more books.

---

## Book

A Book is the logical work being produced.

Examples:

* El Arca de Ben – Volume I
* El Arca de Ben – Volume II

A book may have several published formats.

---

## Edition

An Edition represents one published format of a book.

Examples:

* EPUB
* PDF
* Paperback
* Hardcover
* Audiobook
* Videobook

Each edition has its own production assets.

---

## Asset

An Asset is any physical file belonging to a project.

Examples:

* WAV
* FLAC
* MP3
* EPUB
* PDF
* JPG
* PNG
* MP4

Assets are files.

They are not business concepts.

---

## Chapter

A Chapter is a logical division of a book.

A chapter may correspond to one or several files.

Examples:

* One FLAC file
* Several WAV recordings
* One video segment

---

## Metadata

Metadata describes an asset.

Examples:

* sample rate
* duration
* author
* title
* language
* bitrate

Metadata never contains business rules.

---

## Validation Rule

A Validation Rule defines one measurable requirement.

Examples:

* RMS range
* True Peak
* Noise Floor
* Sample Rate
* Silence duration

Rules should be independent.

---

## Validation Result

Represents the outcome of evaluating one rule.

Possible states:

* PASS
* WARNING
* FAIL

A result should always explain why it exists.

---

## Validation Report

A Validation Report groups multiple validation results.

It answers one question:

"Can this asset be delivered?"

---

## Tool

A Tool performs one specific task.

Examples:

* Validator
* Converter
* Metadata Inspector
* Chapter Splitter
* Report Generator

Tools should remain independent whenever possible.

---

# Relationships

Project

→ contains Books

Book

→ contains Chapters

Book

→ contains Editions

Edition

→ contains Assets

Assets

→ have Metadata

Assets

→ are evaluated by Validation Rules

Validation Rules

→ produce Validation Results

Validation Results

→ compose a Validation Report

---

# Future Extensions

The domain should support future modules without changing these concepts.

Possible future tools include:

* EPUB validation
* KDP validation
* INaudio validation
* Audible validation
* VideoBook validation
* Metadata extraction
* Batch processing

---

# Notes

This document intentionally avoids implementation details.

It defines vocabulary, not code.

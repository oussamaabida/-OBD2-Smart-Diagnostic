# Contributing to OBD2 Smart Diagnostic

Thank you for your interest in contributing!

We welcome developers, automotive technicians, and students who want to improve this open-source project.

## How to Contribute

1. Fork this repository.
2. Clone your fork.
3. Create a new branch for your changes.
4. Make your improvements.
5. Run the tests before submitting.
6. Submit a Pull Request with a clear description.

## Development Setup

Requirements:
- Python 3.11 or newer
- Git

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Running Tests

Run all tests using:

```bash
python -m unittest discover -s tests -v
```

## Code Guidelines

- Write clean and readable Python code.
- Use meaningful function and variable names.
- Add comments where necessary.
- Include tests for new features.
- Do not submit untested code.

## Bug Reports

When reporting a bug, include:
- A clear description.
- Steps to reproduce the issue.
- Expected behavior.
- Actual behavior.
- Error messages if available.

## Feature Requests

We welcome suggestions related to:
- OBD-II diagnostics.
- Diagnostic Trouble Codes (DTC).
- Live vehicle data.
- Vehicle simulation.
- Software reliability.

## Pull Request Guidelines

- Explain what your changes do.
- Reference related issues.
- Make sure automated tests pass.
- Keep pull requests focused and easy to review.

## Safety Notice

This project is intended for educational and diagnostic software development purposes.

Simulated data must not be treated as real vehicle measurements.

Always verify diagnostic results using appropriate automotive testing procedures.

Thank you for helping improve OBD2 Smart Diagnostic!

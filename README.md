# Hello World Library

A simple Python greeting library with customizable messages.

## Features

- Simple greeting function with default "Hello, World!" message
- Customizable greetings with any name
- Command-line interface for quick testing
- Zero external dependencies (uses only Python standard library)
- Full Unicode support

## Installation

```bash
pip install .
```

Or for development:

```bash
pip install -e ".[dev]"
```

## Usage

### As a Library

```python
from hello_world import greet

# Default greeting
print(greet())  # Output: Hello, World!

# Custom greeting
print(greet("Alice"))  # Output: Hello, Alice!
```

### Command-Line Interface

```bash
# Default greeting
python -m hello_world
# Output: Hello, World!

# Custom greeting
python -m hello_world --name Alice
# Output: Hello, Alice!

# Show help
python -m hello_world --help
```

## Requirements

- Python 3.11 or higher
- No external runtime dependencies

## Development

### Running Tests

```bash
pytest
```

### Project Structure

```
hello_world/
├── __init__.py          # Package initialization
├── core.py              # Core greeting functionality
└── __main__.py          # CLI entry point

tests/
├── contract/            # Function signature tests
├── integration/         # CLI integration tests
└── unit/                # Unit tests
```

## License

MIT License

## Contributing

This is a demonstration project for Specification-Driven Development (SDD).


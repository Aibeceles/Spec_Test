# API Contracts: Python Hello World Library

**Feature**: 001-hello-world-library  
**Date**: November 17, 2024  
**Version**: 1.0.0

## Overview

This document defines the public API contracts for the Python Hello World Library. All interfaces documented here are considered stable and must maintain backward compatibility within major versions.

---

## Library API Contract

### Function: `greet()`

**Purpose**: Generate a personalized greeting message.

**Signature**:
```python
def greet(name: str | None = None) -> str
```

**Parameters**:

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| `name` | `str \| None` | No | `None` | The name of the person/entity to greet. If `None` or empty, defaults to "World". |

**Returns**:

| Type | Description | Format |
|------|-------------|--------|
| `str` | Formatted greeting string | `"Hello, {name}!"` |

**Examples**:

```python
# Default behavior (no arguments)
>>> from hello_world import greet
>>> greet()
'Hello, World!'

# Custom name
>>> greet("Alice")
'Hello, Alice!'

# Explicit None (same as default)
>>> greet(None)
'Hello, World!'

# Empty string (fallback to default)
>>> greet("")
'Hello, World!'

# Whitespace handling
>>> greet("  Bob  ")
'Hello, Bob!'

# Unicode support
>>> greet("José")
'Hello, José!'
```

**Contract Guarantees**:

1. ✅ **Always returns a string**: Never returns `None` or raises exceptions for valid input
2. ✅ **Deterministic**: Same input always produces same output
3. ✅ **Pure function**: No side effects, no state mutation
4. ✅ **Thread-safe**: Safe for concurrent calls
5. ✅ **Fast**: Completes in <10ms on standard hardware

**Edge Case Handling**:

| Input | Behavior | Output | Rationale |
|-------|----------|--------|-----------|
| `None` | Use default | `"Hello, World!"` | Explicit null handling |
| `""` | Use default | `"Hello, World!"` | Empty string is invalid |
| `"   "` | Strip → empty → default | `"Hello, World!"` | Whitespace-only is invalid |
| `"x" * 150` | Truncate to 100 chars | `"Hello, {x*100}!"` | Prevent abuse/DOS |
| `"Hi\nThere"` | Filter control chars | `"Hello, HiThere!"` | Prevent output corruption |

**Compatibility**:

- **Python Version**: Requires Python 3.11+
- **Breaking Changes**: None planned
- **Deprecated Features**: None

---

## CLI API Contract

### Command: `python -m hello_world`

**Purpose**: Provide command-line access to greeting functionality.

**Usage**:
```bash
python -m hello_world [OPTIONS]
```

**Options**:

| Option | Type | Required | Default | Description |
|--------|------|----------|---------|-------------|
| `--name NAME` | string | No | `"World"` | Name to use in the greeting |
| `--help`, `-h` | flag | No | - | Show help message and exit |

**Exit Codes**:

| Code | Meaning | When |
|------|---------|------|
| `0` | Success | Normal operation |
| `1` | Error | Invalid arguments (handled by argparse) |
| `2` | Error | argparse usage error |

**Output Format**:

| Stream | Content | Format |
|--------|---------|--------|
| `stdout` | Greeting message | Plain text, UTF-8 |
| `stderr` | Error messages (if any) | Plain text, UTF-8 |

**Examples**:

```bash
# Default greeting
$ python -m hello_world
Hello, World!

# Custom name
$ python -m hello_world --name Alice
Hello, Alice!

# Help display
$ python -m hello_world --help
usage: python -m hello_world [-h] [--name NAME]

Generate a greeting message.

options:
  -h, --help   show this help message and exit
  --name NAME  Name to greet (default: World)

# Empty name (uses default)
$ python -m hello_world --name ""
Hello, World!

# Unicode support
$ python -m hello_world --name "Café"
Hello, Café!
```

**Contract Guarantees**:

1. ✅ **Always prints to stdout**: Greeting always goes to stdout, never stderr
2. ✅ **Exit code 0 on success**: Normal operation always returns 0
3. ✅ **UTF-8 encoding**: Supports international characters
4. ✅ **No interactive prompts**: Fully scriptable, no user input required
5. ✅ **Fast response**: Completes in <100ms

**Error Handling**:

```bash
# Invalid option
$ python -m hello_world --invalid
usage: python -m hello_world [-h] [--name NAME]
python -m hello_world: error: unrecognized arguments: --invalid
# Exit code: 2

# Too many arguments
$ python -m hello_world extra argument
usage: python -m hello_world [-h] [--name NAME]
python -m hello_world: error: unrecognized arguments: extra argument
# Exit code: 2
```

---

## Package API Contract

### Module: `hello_world`

**Public Exports** (via `__init__.py`):

```python
from hello_world import greet

# Only 'greet' is publicly exported
__all__ = ['greet']
```

**Import Methods**:

```python
# Method 1: Direct import
from hello_world import greet
greet("Alice")

# Method 2: Module import
import hello_world
hello_world.greet("Alice")

# Method 3: Aliased import
from hello_world import greet as say_hello
say_hello("Alice")
```

**Private Internals** (not part of public API):

```python
# These are implementation details and may change
hello_world.core._sanitize_name()  # ❌ Not guaranteed stable
hello_world.__main__.main()         # ❌ Internal CLI entry point
```

---

## Contract Testing

### Test Cases (Contract Verification)

**Required test coverage for contract compliance**:

```python
import pytest
from hello_world import greet

class TestGreetContract:
    """Verify greet() function contract compliance."""
    
    def test_default_behavior(self):
        """Contract: greet() returns 'Hello, World!' by default."""
        assert greet() == "Hello, World!"
    
    def test_custom_name(self):
        """Contract: greet(name) returns 'Hello, {name}!'."""
        assert greet("Alice") == "Hello, Alice!"
    
    def test_none_handling(self):
        """Contract: greet(None) uses default."""
        assert greet(None) == "Hello, World!"
    
    def test_empty_string_handling(self):
        """Contract: greet("") uses default."""
        assert greet("") == "Hello, World!"
    
    def test_return_type(self):
        """Contract: Always returns string."""
        assert isinstance(greet(), str)
        assert isinstance(greet("Alice"), str)
    
    def test_no_exceptions(self):
        """Contract: Never raises exceptions for valid input."""
        try:
            greet()
            greet("Alice")
            greet(None)
            greet("")
        except Exception as e:
            pytest.fail(f"Contract violation: raised {e}")
    
    def test_deterministic(self):
        """Contract: Same input produces same output."""
        assert greet("Bob") == greet("Bob")
        assert greet() == greet()
    
    def test_unicode_support(self):
        """Contract: Supports Unicode characters."""
        result = greet("José")
        assert "José" in result
        assert result == "Hello, José!"
```

**CLI Contract Tests**:

```python
import subprocess
import pytest

class TestCLIContract:
    """Verify CLI contract compliance."""
    
    def test_default_output(self):
        """Contract: CLI prints to stdout."""
        result = subprocess.run(
            ["python", "-m", "hello_world"],
            capture_output=True,
            text=True
        )
        assert result.returncode == 0
        assert result.stdout.strip() == "Hello, World!"
    
    def test_custom_name_output(self):
        """Contract: CLI accepts --name argument."""
        result = subprocess.run(
            ["python", "-m", "hello_world", "--name", "Alice"],
            capture_output=True,
            text=True
        )
        assert result.returncode == 0
        assert result.stdout.strip() == "Hello, Alice!"
    
    def test_help_display(self):
        """Contract: --help displays usage information."""
        result = subprocess.run(
            ["python", "-m", "hello_world", "--help"],
            capture_output=True,
            text=True
        )
        assert result.returncode == 0
        assert "usage:" in result.stdout
        assert "--name" in result.stdout
```

---

## Version Compatibility

### Semantic Versioning

This library follows [Semantic Versioning 2.0.0](https://semver.org/):

- **MAJOR** version: Incompatible API changes
- **MINOR** version: Backward-compatible new features  
- **PATCH** version: Backward-compatible bug fixes

**Current Version**: `1.0.0`

### Backward Compatibility Promise

**Guaranteed Stable** (will not change without major version bump):
- Function signature: `greet(name: str | None = None) -> str`
- Default behavior: `greet()` returns `"Hello, World!"`
- CLI interface: `python -m hello_world [--name NAME]`
- Output format: `"Hello, {name}!"`

**May Change** (minor/patch versions):
- Internal implementation details
- Performance optimizations
- Edge case handling improvements (as long as documented behavior unchanged)
- Error messages wording

**Breaking Changes** (would require 2.0.0):
- Changing function signature (e.g., removing `name` parameter)
- Changing output format (e.g., "Hi, {name}" instead of "Hello, {name}")
- Requiring additional dependencies
- Dropping Python 3.11 support

---

## Integration Guidelines

### For Library Users

**Recommended Import**:
```python
from hello_world import greet

# Use the function
message = greet("Alice")
print(message)
```

**Type Hints**:
```python
from hello_world import greet

def my_function(name: str) -> None:
    greeting: str = greet(name)
    print(greeting)
```

### For CLI Users

**Shell Scripts**:
```bash
#!/bin/bash
# Generate greeting and use in script
NAME="Alice"
GREETING=$(python -m hello_world --name "$NAME")
echo "$GREETING"
```

**CI/CD Integration**:
```yaml
# Example GitHub Actions usage
- name: Test greeting
  run: |
    python -m hello_world --name "CI Bot"
    python -m hello_world --name "CI Bot" > greeting.txt
```

### For Package Maintainers

**Dependency Specification**:
```toml
# pyproject.toml
[project]
dependencies = [
    "hello-world-library>=1.0.0,<2.0.0"  # Accept any 1.x version
]
```

```requirements.txt
# requirements.txt
hello-world-library~=1.0.0  # Equivalent to >=1.0.0,<2.0.0
```

---

## Contract Validation Checklist

Before releasing any version, verify:

- [ ] All contract test cases pass
- [ ] Function signature unchanged (or major version bumped)
- [ ] CLI interface unchanged (or major version bumped)
- [ ] Output format consistent with specification
- [ ] Edge cases handled as documented
- [ ] Unicode support verified
- [ ] Performance within stated bounds (<10ms, <100ms)
- [ ] No unintended side effects
- [ ] Thread safety maintained
- [ ] Documentation matches implementation

---

## Change Log

### Version 1.0.0 (2024-11-17)
- Initial release
- Core `greet()` function with optional name parameter
- CLI interface via `python -m hello_world`
- Zero external dependencies
- Python 3.11+ support

---

**Contract Status**: ✅ DEFINED  
**Implementation Status**: Pending  
**Test Coverage**: Required contract tests documented


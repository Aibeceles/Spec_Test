# Quickstart Guide: Python Hello World Library

**Feature**: 001-hello-world-library  
**Date**: November 17, 2024  
**Purpose**: Rapid validation and testing guide

## Overview

This guide provides quick validation scenarios to verify the Python Hello World Library implementation meets all requirements. Use this for:

- **Manual testing** during development
- **Smoke testing** after installation
- **Demo/presentation** scenarios
- **Bug reproduction** when issues are reported

---

## Prerequisites

### Installation

```bash
# Option 1: Install from source
cd /path/to/hello-world-library
pip install .

# Option 2: Development install (editable)
pip install -e .

# Option 3: Install specific version (when published)
pip install hello-world-library==1.0.0
```

### Verify Installation

```bash
# Check package is installed
pip show hello-world-library

# Test import
python -c "from hello_world import greet; print(greet())"
# Expected: Hello, World!
```

---

## Quick Validation Scenarios

### Scenario 1: Default Greeting (P1)

**User Story**: Basic greeting functionality

**Steps**:
```python
# Open Python REPL
python

>>> from hello_world import greet
>>> greet()
```

**Expected Output**:
```python
'Hello, World!'
```

**Validates**:
- ✓ FR-001: Function returns greeting string
- ✓ FR-002: Default "Hello, World!" behavior
- ✓ SC-001: Simple import and usage (2 lines)

---

### Scenario 2: Custom Name Greeting (P2)

**User Story**: Personalized greetings

**Steps**:
```python
>>> from hello_world import greet
>>> greet("Alice")
>>> greet("Bob")
>>> greet("José")  # Unicode test
```

**Expected Output**:
```python
'Hello, Alice!'
'Hello, Bob!'
'Hello, José!'
```

**Validates**:
- ✓ FR-003: Accepts optional name parameter
- ✓ FR-004: Returns "Hello, {name}!" format
- ✓ Unicode support

---

### Scenario 3: Edge Cases (P2)

**User Story**: Robust input handling

**Steps**:
```python
>>> from hello_world import greet

# None handling
>>> greet(None)

# Empty string
>>> greet("")

# Whitespace only
>>> greet("   ")

# Leading/trailing whitespace
>>> greet("  Charlie  ")

# Long name (>100 chars)
>>> greet("x" * 150)
```

**Expected Output**:
```python
'Hello, World!'  # None → default
'Hello, World!'  # Empty → default
'Hello, World!'  # Whitespace → default
'Hello, Charlie!'  # Stripped
'Hello, xxxx...!'  # Truncated to 100 chars
```

**Validates**:
- ✓ FR-005: Defaults to "World" for invalid input
- ✓ FR-008: Input sanitization
- ✓ Edge case handling from spec

---

### Scenario 4: CLI Default (P3)

**User Story**: Command-line interface

**Steps**:
```bash
python -m hello_world
```

**Expected Output**:
```
Hello, World!
```

**Expected Exit Code**: `0`

**Validates**:
- ✓ FR-007: CLI accessible via `python -m`
- ✓ SC-005: Fast CLI response (<100ms)

---

### Scenario 5: CLI Custom Name (P3)

**User Story**: CLI with arguments

**Steps**:
```bash
python -m hello_world --name Alice
python -m hello_world --name "Bob Smith"
python -m hello_world --name José
```

**Expected Output**:
```
Hello, Alice!
Hello, Bob Smith!
Hello, José!
```

**Validates**:
- ✓ FR-007: CLI accepts --name argument
- ✓ Unicode support in CLI

---

### Scenario 6: CLI Help (P3)

**User Story**: Self-documenting CLI

**Steps**:
```bash
python -m hello_world --help
# or
python -m hello_world -h
```

**Expected Output** (approximate):
```
usage: python -m hello_world [-h] [--name NAME]

Generate a greeting message.

options:
  -h, --help   show this help message and exit
  --name NAME  Name to greet (default: World)
```

**Validates**:
- ✓ CLI help display
- ✓ Self-documentation

---

## Performance Validation

### Test 1: Function Performance (SC-002)

**Requirement**: <10ms execution time

**Test Script**:
```python
import time
from hello_world import greet

# Warm-up
for _ in range(100):
    greet("Alice")

# Measurement
start = time.perf_counter()
for _ in range(1000):
    greet("Alice")
end = time.perf_counter()

avg_time = (end - start) / 1000 * 1000  # Convert to ms
print(f"Average execution time: {avg_time:.3f}ms")
```

**Expected Result**: `< 10ms per call` (likely < 0.01ms)

---

### Test 2: CLI Performance (SC-005)

**Requirement**: <100ms CLI response

**Test Script**:
```bash
# Unix/Linux/macOS
time python -m hello_world --name Alice

# Measure with Python
python -m timeit -n 10 -r 5 'import subprocess; subprocess.run(["python", "-m", "hello_world", "--name", "Alice"], capture_output=True)'
```

**Expected Result**: `< 100ms total execution` (likely < 50ms)

---

## Regression Testing

### After Code Changes

Run these quick checks to ensure nothing broke:

```bash
# 1. Import test
python -c "from hello_world import greet; assert greet() == 'Hello, World!'"

# 2. Custom name test
python -c "from hello_world import greet; assert greet('Alice') == 'Hello, Alice!'"

# 3. CLI test
[ "$(python -m hello_world)" = "Hello, World!" ] && echo "CLI OK"

# 4. CLI with argument
[ "$(python -m hello_world --name Bob)" = "Hello, Bob!" ] && echo "CLI args OK"
```

**All should pass without errors.**

---

## Common Issues & Troubleshooting

### Issue 1: Import Error

**Symptom**:
```python
>>> from hello_world import greet
ModuleNotFoundError: No module named 'hello_world'
```

**Solution**:
```bash
# Reinstall the package
pip install -e .

# Or check Python path
python -c "import sys; print(sys.path)"
```

---

### Issue 2: CLI Not Found

**Symptom**:
```bash
$ python -m hello_world
No module named hello_world.__main__
```

**Solution**:
- Verify `__main__.py` exists in `hello_world/` directory
- Ensure package is properly installed

---

### Issue 3: Unicode Display Issues

**Symptom**:
```python
>>> greet("José")
'Hello, Jos√©!'  # Garbled characters
```

**Solution**:
- Set terminal encoding to UTF-8
- On Windows: `chcp 65001`
- Environment variable: `PYTHONIOENCODING=utf-8`

---

## Integration Testing

### As a Library Dependency

**Test in another project**:

```python
# test_integration.py
from hello_world import greet

def test_greeting_integration():
    """Verify hello_world integrates correctly."""
    # Use in your application
    user_name = "Alice"
    greeting = greet(user_name)
    
    # Verify format
    assert greeting.startswith("Hello, ")
    assert greeting.endswith("!")
    assert user_name in greeting
```

---

### In Shell Scripts

**Example bash script**:

```bash
#!/bin/bash
# demo.sh

echo "=== Hello World Library Demo ==="

# Default greeting
echo "1. Default greeting:"
python -m hello_world

# Custom greetings
echo -e "\n2. Custom greetings:"
for name in Alice Bob Charlie; do
    python -m hello_world --name "$name"
done

# Unicode test
echo -e "\n3. Unicode support:"
python -m hello_world --name "José"
python -m hello_world --name "François"
python -m hello_world --name "李明"

echo -e "\n=== Demo Complete ===" 
```

**Run**: `bash demo.sh`

---

## Success Criteria Validation

### Checklist

Use this checklist to validate all success criteria are met:

- [ ] **SC-001**: Import and use in ≤3 lines of code
  ```python
  from hello_world import greet
  print(greet("Alice"))
  ```

- [ ] **SC-002**: Execution time <10ms (measure with timeit)

- [ ] **SC-003**: 95% first-attempt success rate
  - Test with multiple users unfamiliar with library
  - Track success rate using greet() without docs

- [ ] **SC-004**: Zero external dependencies
  ```bash
  pip show hello-world-library | grep "Requires:"
  # Should show: Requires: (empty)
  ```

- [ ] **SC-005**: CLI response <100ms (measure with time command)

- [ ] **SC-006**: All user stories independently testable
  - P1: Test greet() alone → works ✓
  - P2: Test custom names → works ✓  
  - P3: Test CLI → works ✓

---

## Demo Script (For Presentations)

**5-Minute Demo**:

```bash
# 1. Show installation
pip install .

# 2. Demonstrate library usage
python << EOF
from hello_world import greet

# Default
print(greet())

# Custom names
print(greet("Alice"))
print(greet("Bob"))
EOF

# 3. Demonstrate CLI
python -m hello_world
python -m hello_world --name "Demo Audience"
python -m hello_world --help

# 4. Show performance
python -c "
import time
from hello_world import greet

start = time.perf_counter()
for _ in range(10000):
    greet('Alice')
end = time.perf_counter()

print(f'10,000 calls in {end-start:.3f}s')
print(f'Average: {(end-start)/10000*1000:.3f}ms per call')
"

# 5. Show edge cases
python -c "
from hello_world import greet
print(f'None:       {greet(None)}')
print(f'Empty:      {greet(\"\")}')
print(f'Whitespace: {greet(\"   \")}')
print(f'Trimming:   {greet(\"  Alice  \")}')
"
```

---

## Next Steps

After validating with this quickstart:

1. ✅ **All scenarios pass?** → Implementation complete!
2. ❌ **Some scenarios fail?** → Debug and fix, retest
3. 📝 **Need more tests?** → See `contracts/function-api.md` for complete test specification
4. 🚀 **Ready to ship?** → Run full test suite with pytest

---

**Quickstart Status**: ✅ COMPLETE  
**Validation Method**: Manual + automated smoke tests  
**Estimated Time**: 5-10 minutes for full validation


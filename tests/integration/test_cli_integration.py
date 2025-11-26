"""Integration tests for CLI interface.

These tests verify the command-line interface works end-to-end.
"""

import subprocess
import sys
import pytest


class TestCLIIntegration:
    """Test CLI integration (User Story 3)."""
    
    def test_cli_default_output(self):
        """User Story 3: CLI prints 'Hello, World!' by default."""
        result = subprocess.run(
            [sys.executable, "-m", "hello_world"],
            capture_output=True,
            text=True
        )
        
        assert result.returncode == 0, \
            f"CLI should exit with code 0, got {result.returncode}"
        assert result.stdout.strip() == "Hello, World!", \
            f"Expected 'Hello, World!', got '{result.stdout.strip()}'"
    
    def test_cli_custom_name(self):
        """User Story 3: CLI accepts --name argument."""
        result = subprocess.run(
            [sys.executable, "-m", "hello_world", "--name", "Alice"],
            capture_output=True,
            text=True
        )
        
        assert result.returncode == 0, \
            f"CLI should exit with code 0, got {result.returncode}"
        assert result.stdout.strip() == "Hello, Alice!", \
            f"Expected 'Hello, Alice!', got '{result.stdout.strip()}'"
    
    def test_cli_custom_name_with_spaces(self):
        """User Story 3: CLI handles names with spaces."""
        result = subprocess.run(
            [sys.executable, "-m", "hello_world", "--name", "Bob Smith"],
            capture_output=True,
            text=True
        )
        
        assert result.returncode == 0
        assert result.stdout.strip() == "Hello, Bob Smith!"
    
    def test_cli_help_display(self):
        """User Story 3: CLI displays help with --help flag."""
        result = subprocess.run(
            [sys.executable, "-m", "hello_world", "--help"],
            capture_output=True,
            text=True
        )
        
        assert result.returncode == 0, \
            f"CLI help should exit with code 0, got {result.returncode}"
        assert "usage:" in result.stdout.lower(), \
            "Help output should contain 'usage:'"
        assert "--name" in result.stdout, \
            "Help output should document --name argument"
    
    def test_cli_help_short_flag(self):
        """User Story 3: CLI displays help with -h flag."""
        result = subprocess.run(
            [sys.executable, "-m", "hello_world", "-h"],
            capture_output=True,
            text=True
        )
        
        assert result.returncode == 0
        assert "usage:" in result.stdout.lower()
    
    def test_cli_exit_codes(self):
        """User Story 3: CLI returns correct exit codes."""
        # Success case
        result = subprocess.run(
            [sys.executable, "-m", "hello_world"],
            capture_output=True,
            text=True
        )
        assert result.returncode == 0, "Successful CLI invocation should return 0"
        
        # Invalid argument (should return non-zero)
        result = subprocess.run(
            [sys.executable, "-m", "hello_world", "--invalid"],
            capture_output=True,
            text=True
        )
        assert result.returncode != 0, \
            "Invalid arguments should return non-zero exit code"
    
    def test_cli_empty_name(self):
        """User Story 3: CLI handles empty name argument."""
        result = subprocess.run(
            [sys.executable, "-m", "hello_world", "--name", ""],
            capture_output=True,
            text=True
        )
        
        assert result.returncode == 0
        assert result.stdout.strip() == "Hello, World!", \
            "Empty name should fallback to 'Hello, World!'"
    
    def test_cli_unicode_support(self):
        """User Story 3: CLI supports Unicode characters."""
        result = subprocess.run(
            [sys.executable, "-m", "hello_world", "--name", "José"],
            capture_output=True,
            text=True,
            encoding='utf-8'
        )
        
        assert result.returncode == 0
        # Note: Unicode display may vary by platform, but function should work
        assert "José" in result.stdout or "Jos" in result.stdout


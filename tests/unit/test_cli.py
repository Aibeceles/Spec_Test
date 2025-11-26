"""Unit tests for CLI argument parsing.

These tests verify the CLI argument parsing logic.
"""

import pytest
import sys
from unittest.mock import patch
from io import StringIO


class TestCLIArgumentParsing:
    """Test CLI argument parsing (User Story 3)."""
    
    def test_parse_no_arguments(self):
        """CLI with no arguments should use default name."""
        # We'll test this by importing and running main
        # This test will be more meaningful once __main__.py exists
        pass  # Will be implemented after __main__.py exists
    
    def test_parse_name_argument(self):
        """CLI should parse --name argument."""
        pass  # Will be implemented after __main__.py exists
    
    def test_parse_help_argument(self):
        """CLI should handle --help and -h."""
        pass  # Will be implemented after __main__.py exists


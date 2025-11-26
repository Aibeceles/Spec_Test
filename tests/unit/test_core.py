"""Unit tests for core greeting functionality.

These tests verify the behavior of the greet() function and its helpers.
"""

import pytest
from hello_world.core import greet


class TestGreetDefaultBehavior:
    """Test greet() default behavior (User Story 1)."""
    
    def test_default_greeting(self):
        """User Story 1: greet() returns 'Hello, World!' by default."""
        result = greet()
        assert result == "Hello, World!", \
            f"Expected 'Hello, World!', got '{result}'"
    
    def test_default_greeting_consistency(self):
        """User Story 1: Multiple calls return consistent results."""
        result1 = greet()
        result2 = greet()
        result3 = greet()
        
        assert result1 == result2 == result3 == "Hello, World!", \
            "greet() must return consistent results across multiple calls"
    
    def test_none_handling(self):
        """User Story 1: greet(None) returns 'Hello, World!' (default)."""
        result = greet(None)
        assert result == "Hello, World!", \
            f"greet(None) should return 'Hello, World!', got '{result}'"


class TestGreetCustomName:
    """Test greet() with custom names (User Story 2 - will be implemented later)."""
    
    def test_custom_name_alice(self):
        """User Story 2: greet('Alice') returns 'Hello, Alice!'"""
        result = greet("Alice")
        assert result == "Hello, Alice!", \
            f"Expected 'Hello, Alice!', got '{result}'"
    
    def test_custom_name_bob(self):
        """User Story 2: greet('Bob') returns 'Hello, Bob!'"""
        result = greet("Bob")
        assert result == "Hello, Bob!", \
            f"Expected 'Hello, Bob!', got '{result}'"
    
    def test_empty_string_fallback(self):
        """User Story 2: greet('') returns 'Hello, World!' (fallback)."""
        result = greet("")
        assert result == "Hello, World!", \
            f"greet('') should fallback to 'Hello, World!', got '{result}'"
    
    def test_whitespace_stripping(self):
        """User Story 2: greet('  Bob  ') strips whitespace."""
        result = greet("  Bob  ")
        assert result == "Hello, Bob!", \
            f"Expected whitespace to be stripped, got '{result}'"
    
    def test_whitespace_only_fallback(self):
        """User Story 2: greet('   ') returns 'Hello, World!' (whitespace-only)."""
        result = greet("   ")
        assert result == "Hello, World!", \
            f"greet() with whitespace-only should fallback, got '{result}'"
    
    def test_unicode_support(self):
        """User Story 2: greet() supports Unicode characters."""
        result = greet("José")
        assert result == "Hello, José!", \
            f"Unicode names should be preserved, got '{result}'"
        
        result = greet("François")
        assert result == "Hello, François!", \
            f"Unicode names should be preserved, got '{result}'"
    
    def test_control_character_filtering(self):
        """User Story 2: greet() filters control characters."""
        result = greet("Hello\nWorld")
        assert "\n" not in result, "Control characters should be filtered"
        assert result == "Hello, HelloWorld!", \
            f"Expected filtered name, got '{result}'"
    
    def test_length_limiting(self):
        """User Story 2: greet() limits name length to 100 characters."""
        long_name = "x" * 150
        result = greet(long_name)
        
        # Extract name from result (remove "Hello, " and "!")
        extracted_name = result.replace("Hello, ", "").replace("!", "")
        assert len(extracted_name) <= 100, \
            f"Name should be truncated to 100 chars, got {len(extracted_name)}"


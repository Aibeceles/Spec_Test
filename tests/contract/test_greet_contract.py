"""Contract tests for greet() function signature.

These tests verify that the greet() function adheres to its public API contract.
"""

import pytest
from hello_world.core import greet


class TestGreetContract:
    """Verify greet() function contract compliance."""
    
    def test_function_exists(self):
        """Contract: greet() function must exist and be callable."""
        assert callable(greet), "greet() must be a callable function"
    
    def test_accepts_no_arguments(self):
        """Contract: greet() must be callable with no arguments."""
        try:
            result = greet()
            assert result is not None, "greet() must return a value"
        except TypeError as e:
            pytest.fail(f"greet() must accept no arguments, but raised: {e}")
    
    def test_accepts_string_argument(self):
        """Contract: greet() must accept a string argument."""
        try:
            result = greet("Alice")
            assert result is not None, "greet(name) must return a value"
        except TypeError as e:
            pytest.fail(f"greet(name) must accept string argument, but raised: {e}")
    
    def test_accepts_none_argument(self):
        """Contract: greet() must accept None as an argument."""
        try:
            result = greet(None)
            assert result is not None, "greet(None) must return a value"
        except TypeError as e:
            pytest.fail(f"greet(None) must accept None, but raised: {e}")
    
    def test_returns_string(self):
        """Contract: greet() must return a string."""
        result = greet()
        assert isinstance(result, str), f"greet() must return str, got {type(result)}"
        
        result = greet("Alice")
        assert isinstance(result, str), f"greet(name) must return str, got {type(result)}"
    
    def test_signature_matches_spec(self):
        """Contract: Function signature must match specification."""
        import inspect
        sig = inspect.signature(greet)
        
        # Should have exactly one parameter
        params = list(sig.parameters.values())
        assert len(params) == 1, f"greet() should have 1 parameter, has {len(params)}"
        
        # Parameter should have default value (None)
        param = params[0]
        assert param.default is not inspect.Parameter.empty, \
            "greet() parameter must have default value"
        
        # Return annotation should be str
        assert sig.return_annotation == str, \
            f"greet() should return str, annotation is {sig.return_annotation}"


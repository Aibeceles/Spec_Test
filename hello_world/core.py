"""Core greeting functionality for Hello World Library."""

from typing import Optional


def greet(name: Optional[str] = None) -> str:
    """Generate a greeting message.
    
    Args:
        name: Target name for greeting. Defaults to "World" if None or empty.
        
    Returns:
        Formatted greeting string: "Hello, {name}!"
        
    Examples:
        >>> greet()
        'Hello, World!'
        >>> greet("Alice")
        'Hello, Alice!'
        >>> greet(None)
        'Hello, World!'
    """
    # Handle None or empty input - default to "World"
    if name is None:
        target_name = "World"
    else:
        # Use sanitization for non-None values (will be implemented in Phase 4)
        target_name = _sanitize_name(name)
    
    return f"Hello, {target_name}!"


def _sanitize_name(name: Optional[str]) -> str:
    """Sanitize and validate greeting name input.
    
    Args:
        name: Raw name input (may be None, empty, or contain invalid chars)
        
    Returns:
        Cleaned name string, or "World" as fallback
        
    Validation:
        - None → "World"
        - Empty/whitespace-only → "World"
        - Length > 100 → truncated to 100
        - Control characters → removed
    """
    # Handle None
    if name is None:
        return "World"
    
    # Strip whitespace
    cleaned = name.strip()
    
    # Handle empty or whitespace-only strings
    if not cleaned:
        return "World"
    
    # Limit length to 100 characters
    if len(cleaned) > 100:
        cleaned = cleaned[:100]
    
    # Filter control characters (keep only printable characters)
    cleaned = ''.join(char for char in cleaned if char.isprintable())
    
    # Final check: if filtering removed everything, fallback to "World"
    return cleaned if cleaned else "World"


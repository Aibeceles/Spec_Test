"""Command-line interface for Hello World Library.

This module provides the CLI entry point for the hello_world package.
"""

import argparse
import sys
from hello_world.core import greet


def main() -> None:
    """CLI entry point for hello_world module.
    
    Parses command-line arguments and prints greeting to stdout.
    
    Exit codes:
        0: Success
        1: Invalid arguments (handled by argparse)
        2: argparse usage error
    """
    # Create argument parser
    parser = argparse.ArgumentParser(
        prog="python -m hello_world",
        description="Generate a greeting message.",
        epilog="Example: python -m hello_world --name Alice"
    )
    
    # Add --name argument
    parser.add_argument(
        "--name",
        type=str,
        default=None,
        help="Name to greet (default: World)"
    )
    
    # Parse arguments
    args = parser.parse_args()
    
    # Generate and print greeting
    greeting = greet(args.name)
    print(greeting)


# Entry point when running as a module
if __name__ == "__main__":
    main()


"""
File Sorter Package.

Provides functionality for recursively traversing directories and sorting files
by their file extensions.
"""

from .cli import parse_argv
from .copier import recursive_copy

__all__ = ["parse_argv", "recursive_copy"]

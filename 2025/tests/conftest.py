"""Pytest configuration for year folder."""

import re
import sys
from pathlib import Path

import pytest

from src.aoc_cli import read_example

# Add year solutions to path so imports work
year_dir = Path(__file__).parent.parent
sys.path.insert(0, str(year_dir))


@pytest.fixture
def example(request):
    """
    Load example input automatically from data/examples/{day}.txt.

    Extracts the day number from the test file name (e.g., test_day01.py -> 01)
    and loads the corresponding example file from the year-specific data dir.
    """
    test_file = Path(request.fspath).name  # e.g., "test_day01.py"
    match = re.search(r"day(\d+)", test_file)
    if not match:
        raise ValueError(f"Could not extract day number from {test_file}")

    day = int(match.group(1))
    year_dir_obj = Path(__file__).parent.parent
    return read_example(day, int(year_dir_obj.name))

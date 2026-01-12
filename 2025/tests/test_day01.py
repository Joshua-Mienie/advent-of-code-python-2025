"""Tests for Day 01."""

import sys
from pathlib import Path

import pytest

# Add year solutions to path so imports work
sys.path.insert(0, str(Path(__file__).parent.parent))

from solutions.day01 import parse_input, part_one, part_two


def test_parse_input(example):
    """Test input parsing."""
    data = parse_input(example)
    assert data is not None


def test_01_part_one(example):
    """Test part one with example data."""
    data = parse_input(example)
    result = part_one(data)
    assert result == 0  # Update with expected value


def test_day01_part_two(example):
    """Test part two with example data."""
    data = parse_input(example)
    result = part_two(data)
    assert result == 0  # Update with expected value


@pytest.mark.benchmark
def test_benchmark_day01_part_one(benchmark):
    """Benchmark part one."""
    from src.aoc_cli import read_input

    try:
        input_text = read_input(1, 2025)
        data = parse_input(input_text)
        benchmark(part_one, data)
    except FileNotFoundError:
        pytest.skip("Input file not found")


@pytest.mark.benchmark
def test_benchmark_day01_part_two(benchmark):
    """Benchmark part two."""
    from src.aoc_cli import read_input

    try:
        input_text = read_input(1, 2025)
        data = parse_input(input_text)
        benchmark(part_two, data)
    except FileNotFoundError:
        pytest.skip("Input file not found")

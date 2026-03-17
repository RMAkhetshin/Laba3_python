from math import factorial as builtin_factorial

import pytest

from domain.algo.factorial import factor, factor_recursive


@pytest.mark.parametrize(
    'n, expected',
    [
        (0, 1),
        (1, 1),
        (2, 2),
        (3, 6),
        (4, 24),
        (5, 120),
        (6, 720),
    ],
)
def test_factor_iterative(n: int, expected: int) -> None:
    assert factor(n) == expected


@pytest.mark.parametrize('n', [0, 1, 2, 3, 4, 5, 6, 10])
def test_factor_recursive_matches_iterative(n: int) -> None:
    assert factor_recursive(n) == factor(n) == builtin_factorial(n)


@pytest.mark.parametrize('n', [-1, -5])
def test_factor_negative_raises(n: int) -> None:
    with pytest.raises(ValueError):
        factor(n)
    with pytest.raises(ValueError):
        factor_recursive(n)

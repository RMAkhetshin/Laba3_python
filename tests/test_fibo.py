import pytest

from domain.algo.fib import fibonacci, fibonacci_recursive


@pytest.mark.parametrize(
    'n, expected',
    [
        (0, 0),
        (1, 1),
        (2, 1),
        (3, 2),
        (4, 3),
        (5, 5),
        (6, 8),
        (7, 13),
        (8, 21),
        (9, 34),
        (10, 55),
    ],
)
def test_fibonacci_iterative(n: int, expected: int) -> None:
    assert fibonacci(n) == expected


@pytest.mark.parametrize('n', [0, 1, 2, 3, 4, 5, 6, 10])
def test_fibonacci_recursive_matches_iterative(n: int) -> None:
    assert fibonacci_recursive(n) == fibonacci(n)


@pytest.mark.parametrize('n', [-1, -3])
def test_fibonacci_negative_raises(n: int) -> None:
    with pytest.raises(ValueError):
        fibonacci(n)
    with pytest.raises(ValueError):
        fibonacci_recursive(n)

import pytest

from domain.algo.fib import fibonacci, fibonacci_recursive 



@pytest.mark.benchmark(group='fibonacci-iter-vs-rec')
@pytest.mark.parametrize('n', [5, 10, 20, 30])
@pytest.mark.parametrize(
    'fn',
    [
        fibonacci,
        fibonacci_recursive,
    ],
)
def test_fibonacci_benchmark(benchmark, fn, n):
    benchmark(fn, n)

import pytest

from domain.algo.factorial import (
    factor,
    factor_recursive,
)


@pytest.mark.benchmark(group='factor-iter-vs-rec')
@pytest.mark.parametrize('n', [5, 10, 50, 100, 500])
@pytest.mark.parametrize(
    'fn',
    [
        factor,
        factor_recursive,
    ],
)
def test_factor_benchmark(benchmark, fn, n):
    benchmark(fn, n)

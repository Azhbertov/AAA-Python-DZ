from itertools import islice
from collections.abc import Iterable, Callable
from typing import Generic, TypeVar

T = TypeVar('T')
U = TypeVar('U')


def check():
    visited_is_even = []
    visited_ex_print = []

    def is_even(n):
        visited_is_even.append(n)
        return n % 2 == 0

    def ex_print(n):
        visited_ex_print.append(n)
        return f'n = {n}'

    source = [1, 2, 3, 4, 5, 6, 7, 8]
    sequence = Seq(source).filter(is_even).map(ex_print)
    assert visited_is_even == []
    assert visited_ex_print == []
    result = sequence.take(2)
    assert result == ['n = 2', 'n = 4']
    assert visited_is_even == [1, 2, 3, 4]
    assert visited_ex_print == [2, 4]


class Seq(Generic[T]):
    def __init__(self, sequence: Iterable[T]) -> None:
        self.sequ = sequence

    def take(self, n: int) -> list[T]:
        return list(islice(self.sequ, n))

    def filter(self, func: Callable[[T], bool]) -> 'Seq[T]':
        return Seq(filter(func, self.sequ))

    def map(self, func: Callable[[T], U]) -> 'Seq[U]':
        return Seq(map(func, self.sequ))


if __name__ == '__main__':
    check()

def factorial(n: int) -> int:
    """
    Recursively calculates the factorial of a non-negative integer n.

    Base case:
    - factorial(0) == 1

    Recursive case:
    - n * factorial(n - 1)
    """
    pass


def fibonacci(n: int) -> int:
    """
    Recursively computes the nth Fibonacci number.

    Base cases:
    - fibonacci(0) == 0
    - fibonacci(1) == 1

    Recursive case:
    - fibonacci(n-1) + fibonacci(n-2)
    """
    pass


def sum_list(numbers: list[int]) -> int:
    """
    Recursively computes the sum of a list of integers.

    Base case:
    - empty list returns 0

    Recursive case:
    - first element + sum of the rest
    """
    pass


def reverse_string(text: str) -> str:
    """
    Recursively reverses a string.

    Base case:
    - empty string or single character

    Recursive case:
    - last character + reverse of remaining string
    """
    pass


def flatten_list(items: list) -> list:
    """
    Recursively flattens a nested list of arbitrary depth.

    Base case:
    - empty list

    Recursive case:
    - if element is a list, flatten it
    - otherwise, include the element
    """
    pass

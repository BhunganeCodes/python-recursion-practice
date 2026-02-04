def factorial(n: int) -> int:
    """
    Recursively calculates the factorial of a non-negative integer n.

    Base case:
    - factorial(0) == 1

    Recursive case:
    - n * factorial(n - 1)
    """
    if n == 0:
        return 1
    else:
        return n * factorial(n - 1)


def fibonacci(n: int) -> int:
    """
    Recursively computes the nth Fibonacci number.

    Base cases:
    - fibonacci(0) == 0
    - fibonacci(1) == 1

    Recursive case:
    - fibonacci(n-1) + fibonacci(n-2)
    """
    if n == 0 or n == 1:
        return n
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)


def sum_list(numbers: list[int]) -> int:
    """
    Recursively computes the sum of a list of integers.

    Base case:
    - empty list returns 0

    Recursive case:
    - first element + sum of the rest
    """
    if not numbers:
        return 0
    else:
        return numbers[0] + sum_list(numbers[1:])


def reverse_string(text: str) -> str:
    """
    Recursively reverses a string.

    Base case:
    - empty string or single character

    Recursive case:
    - last character + reverse of remaining string
    """
    if not text:
        return ""
    if len(text) == 1:
        return text
    else:
        return text[-1] + reverse_string(text[:-1])


def flatten_list(items: list) -> list:
    """
    Recursively flattens a nested list of arbitrary depth.

    Base case:
    - empty list

    Recursive case:
    - if element is a list, flatten it
    - otherwise, include the element
    """
    res = []
    if not items:
        return []
    else:
        for item in items:
            if isinstance(item, list):
                res.extend(flatten_list(item))
            else:
                res.append(item)
        return res

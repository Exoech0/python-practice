"""Математичні функції для консольного меню."""


def gcd(a, b):
    """Знаходить невід’ємний НСД за алгоритмом Евкліда."""
    a, b = abs(a), abs(b)
    while b != 0:
        a, b = b, a % b
    return a


def lcm(a, b):
    """Знаходить НСК через НСД, враховуючи нуль."""
    if a == 0 or b == 0:
        return 0
    return abs(a // gcd(a, b) * b)


def is_prime(n):
    """Перевіряє простоту цілого числа."""
    if n < 2:
        return False
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            return False
    return True


def factorial(n):
    """Обчислює факторіал невід’ємного цілого числа циклом."""
    if n < 0:
        return None
    result = 1
    for k in range(2, n + 1):
        result *= k
    return result


def divide(a, b):
    """Повертає частку або None, якщо дільник дорівнює нулю."""
    if b == 0:
        return None
    return a / b


def power(x, n=2):
    """Підносить число до цілого степеня, за замовчуванням до квадрата."""
    if x == 0 and n < 0:
        return None
    return x ** n

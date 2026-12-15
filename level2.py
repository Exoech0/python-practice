"""П3. Рекурсія, алгоритм Евкліда та цифри числа."""


def factorial_iter(n):
    """Обчислює факторіал невід’ємного цілого числа циклом."""
    if n < 0:
        return None
    result = 1
    for k in range(2, n + 1):
        result *= k
    return result


def factorial_rec(n):
    """Обчислює факторіал рекурсивно."""
    if n < 0:
        return None
    if n <= 1:
        return 1
    return n * factorial_rec(n - 1)


def fib_iter(n):
    """Повертає число Фібоначчі з індексом n від нуля."""
    if n < 0:
        return None
    a, b = 0, 1
    for i in range(n):
        a, b = b, a + b
    return a


def fib_rec(n):
    """Знаходить число Фібоначчі через два попередні числа."""
    if n < 0:
        return None
    if n < 2:
        return n
    return fib_rec(n - 1) + fib_rec(n - 2)


# Кожен небазовий виклик породжує два нові, які повторно обчислюють ті самі значення.
# У циклі попередня пара зберігається, тому для індексу n достатньо n кроків.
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


def is_coprime(a, b):
    """Перевіряє, чи числа взаємно прості."""
    return gcd(a, b) == 1


def reduce_fraction(num, den):
    """Скорочує дріб і переносить знак у чисельник."""
    if den == 0:
        return None
    g = gcd(num, den)
    if den < 0:
        g = -g
    return num // g, den // g


def digit_sum_rec(n):
    """Рекурсивно додає цифри цілого числа."""
    n = abs(n)
    if n < 10:
        return n
    return n % 10 + digit_sum_rec(n // 10)


def reverse_number(n):
    """Розвертає цифри, зберігаючи знак числа."""
    sign = 1
    if n < 0:
        sign = -1
        n = -n
    r = 0
    while n > 0:
        r = r * 10 + n % 10
        n //= 10
    return sign * r


def is_palindrome_number(n):
    """Перевіряє, чи є запис невід’ємного числа паліндромом."""
    return n >= 0 and n == reverse_number(n)


if __name__ == "__main__":
    print("6. n, факторіал, число Фібоначчі")
    for n in range(11):
        assert factorial_iter(n) == factorial_rec(n)
        assert fib_iter(n) == fib_rec(n)
        print(n, factorial_iter(n), fib_iter(n))
    print("F(20) =", fib_iter(20))
    print("7. НСД і НСК:", gcd(12, 18), lcm(12, 18))
    print("НСК(4, 6) =", lcm(4, 6))
    for a, b in ((7, 13), (8, 9), (12, 18), (8, 12), (10, 25)):
        print(a, b, "Взаємно прості:", is_coprime(a, b), "Дріб:", reduce_fraction(a, b))
    print("8. Число, сума цифр, зворотний запис, паліндром")
    for n in (7, 10, 50525, 999, 1230, 5072, 12321, 1221, 1234):
        print(n, digit_sum_rec(n), reverse_number(n), is_palindrome_number(n))

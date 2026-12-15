"""П3. Функції та процедури, задачі 1–5."""


def c_to_f(c):
    """Переводить градуси Цельсія у градуси Фаренгейта."""
    return c * 9 / 5 + 32


def f_to_c(f):
    """Переводить градуси Фаренгейта у градуси Цельсія."""
    return (f - 32) * 5 / 9


def triangle_area(a, h):
    """Обчислює площу трикутника за основою та висотою."""
    return a * h / 2


def rectangle_area(a, b):
    """Обчислює площу прямокутника."""
    return a * b


def min_max(a, b, c):
    """Повертає найменше й найбільше з трьох чисел."""
    lo = hi = a
    if b < lo:
        lo = b
    if b > hi:
        hi = b
    if c < lo:
        lo = c
    if c > hi:
        hi = c
    return lo, hi


def is_prime(n):
    """Перевіряє простоту цілого числа."""
    if n < 2:
        return False
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            return False
    return True


def primes_up_to(n):
    """Друкує прості числа до n включно в одному рядку."""
    for k in range(2, n + 1):
        if is_prime(k):
            if k > 2:
                print(" ", end="")
            print(k, end="")
    print()


def count_primes(n):
    """Рахує прості числа від 2 до n."""
    count = 0
    for k in range(2, n + 1):
        if is_prime(k):
            count += 1
    return count


def print_box(width, symbol="*", height=3):
    """Друкує рамку із заданих символів."""
    if width <= 0 or height <= 0:
        return
    for row in range(height):
        if row == 0 or row == height - 1 or width == 1:
            print(symbol * width)
        else:
            print(symbol + " " * (width - 2) + symbol)


if __name__ == "__main__":
    print("1. Температура")
    for c in (100, -40, 0, 37):
        print(c, "°C =", c_to_f(c), "°F")
    print("Зворотне перетворення:", f_to_c(c_to_f(25)))
    print("2. Площі трикутників")
    print(triangle_area(6, 4), triangle_area(10, 3), triangle_area(7, 2))
    print("Площа прямокутника:", rectangle_area(3, 5))
    print("3. Мінімум і максимум")
    lo, hi = min_max(4, 9, 2)
    print(lo, hi)
    print(min_max(-5, -2, -9), min_max(3, 3, 3))
    print("4. Прості числа")
    for n in (0, 1, 2, 9, 15, 17, 29):
        print(n, is_prime(n))
    primes_up_to(30)
    print("Кількість до 20:", count_primes(20))
    print("5. Рамки")
    print_box(4)
    print_box(3, "#")
    print_box(6)
    print_box(5, "#", 4)

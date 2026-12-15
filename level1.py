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

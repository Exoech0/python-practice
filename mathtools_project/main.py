from mathtools import gcd, lcm, is_prime, factorial, divide, power

MENU = """
1. НСД і НСК
2. Чи просте число?
3. Факторіал
4. Ділення
5. Піднесення до степеня
0. Вихід"""


def main():
    """Повторює меню до вибору пункту 0."""
    while True:
        print(MENU)
        choice = input("Ваш вибір: ")
        if choice == "0":
            break
        elif choice == "1":
            a = int(input("a = "))
            b = int(input("b = "))
            print("НСД =", gcd(a, b), "НСК =", lcm(a, b))
        elif choice == "2":
            n = int(input("n = "))
            if n < 2:
                print("ані просте, ані складене")
            elif is_prime(n):
                print("просте")
            else:
                print("складене")
        elif choice == "3":
            n = int(input("n = "))
            if n < 0:
                print("Введіть невід’ємне число")
            else:
                print(factorial(n))
        elif choice == "4":
            a = float(input("Ділене: "))
            b = float(input("Дільник: "))
            result = divide(a, b)
            if result is None:
                print("ділити на нуль не можна")
            else:
                print(result)
        elif choice == "5":
            x = float(input("Основа: "))
            exponent = input("Цілий показник (Enter для квадрата): ")
            if exponent == "":
                result = power(x)
            else:
                result = power(x, int(exponent))
            if result is None:
                print("Нуль не можна піднести до від’ємного степеня")
            else:
                print(result)
        else:
            print("невідомий пункт меню")


if __name__ == "__main__":
    main()

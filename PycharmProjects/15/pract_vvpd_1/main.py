from formula_1 import calculate_sh
from formula_2 import calculate_arctan
from formula_3 import calculate_1minusx_to_m
import utils

def main():
    """
    Основная функция программы, реализующая меню пользователя и вычисления.

    Подробное описание:
    Эта функция предоставляет пользователю интерактивное меню для выбора функций,
    ввода значений и получения результатов. Она также обрабатывает ошибки ввода
    и выводит соответствующие сообщения.

    Аргументы:
        Нет

    Возвращаемое значение:
        Нет

    Исключения:
        Нет

    Примеры:
        >>> main()
        (Запускается меню, пользователь взаимодействует)
    """
    while True:
        print("\nМеню:")
        print("1. Вычислить sh(x)")
        print("2. Вычислить arctg(x)")
        print("3. Вычислить (1-x)^m")
        print("0. Выйти")

        choice = utils.get_int_input("Выберите пункт меню: ")

        if choice == 0:
            print("Программа завершена.")
            break
        elif choice == 1:
            x = utils.get_float_input("Введите значение x: ")
            try:
                result = calculate_sh(x)
                print(f"sh({x}) ≈ {result}")
            except ValueError as e:
                print(f"Ошибка: {e}")
            except TypeError as e:
                 print(f"Ошибка: {e}")
        elif choice == 2:
             x = utils.get_float_input("Введите значение x: ")
             try:
                result = calculate_arctan(x)
                print(f"arctg({x}) ≈ {result}")
             except ValueError as e:
                print(f"Ошибка: {e}")
             except TypeError as e:
                print(f"Ошибка: {e}")
        elif choice == 3:
            x = utils.get_float_input("Введите значение x: ")
            m = utils.get_float_input("Введите значение m: ")
            try:
                result = calculate_1minusx_to_m(x,m)
                print(f"(1-{x})^{m} ≈ {result}")
            except ValueError as e:
                print(f"Ошибка: {e}")
            except TypeError as e:
                print(f"Ошибка: {e}")
        else:
            print("Некорректный выбор. Попробуйте еще раз.")

if __name__ == "__main__":
    main()
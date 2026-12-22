
"""Работа с массивом."""

import numpy as np


def show_menu():
    """Показывает главное меню."""
    print('\n---- МЕНЮ ----')
    print('1. Ввод размера массива')
    print('2. Создание массива')
    print('3. Просмотр массива')
    print('4. Выполнение встроенных функций')
    print('5. Выход')


def show_menu_create_array():
    """Показывает способы создания массива."""
    print('\n---- СПОСОБЫ СОЗДАНИЯ ----')
    print('1. Вручную')
    print('2. Автоматически')
    print('3. НАЗАД')


def show_menu_functions():
    """Показывает меню операций с массивом."""
    print('\n---- ФУНКЦИИ ----')
    print('a. Деление всех элементов на максимальный элемент')
    print('b. Сортировка по возрастанию')
    print('c. Поменять местами первую и последнюю строку')
    print('d. Поиск столбца с наибольшей суммой элементов')
    print('e. Поиск строки и столбца максимального элемента')
    print('q. НАЗАД')


def read_int(prompt):
    """Считывает целое число с проверкой."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print('Ошибка. Введите целое число.')


def size_input():
    """Создаёт размер массива."""
    print('\n---- РАЗМЕР ----')

    while True:
        values = input(
            'Введите размер массива (через пробел): '
        ).split()

        if len(values) != 2:
            print('Ошибка. Введите два целых числа.')
            continue

        try:
            rows = int(values[0])
            columns = int(values[1])
        except ValueError:
            print('Ошибка. Введите два целых числа.')
            continue

        if rows < 1 or columns < 1:
            print('Ошибка. Число должно быть больше 0.')
            continue

        print('Размер массива задан.')
        return rows, columns


def array_creation(rows, columns):
    """Создаёт массив вручную или автоматически."""
    new_array = np.zeros((rows, columns), dtype=int)

    while True:
        show_menu_create_array()
        choice = read_int('Ваш вариант: ')

        if choice == 1:
            for i in range(rows):
                for j in range(columns):
                    new_array[i, j] = read_int(
                        f'Введите элемент [{i}][{j}]: '
                    )

            print('Массив создан.')
            return new_array

        if choice == 2:
            rng = np.random.default_rng()
            new_array = rng.integers(
                1, 101, size=(rows, columns)
            )
            print('Массив создан.')
            return new_array

        if choice == 3:
            return new_array

        print('Нет такой операции.')


def view_array(array):
    """Показывает массив."""
    print('\n---- МАССИВ ----')

    for row in array:
        print(*row)


def array_functions(array):
    """Выполняет выбранные операции с массивом."""
    while True:
        show_menu_functions()
        choice = input('\nВаш выбор: ').lower().strip()

        if choice == 'a':
            array = division_maximum(array)

        elif choice == 'b':
            array = sorted_array(array)

        elif choice == 'c':
            array = string_replacement(array)

        elif choice == 'd':
            find_maximum_sum(array)

        elif choice == 'e':
            find_maximum_element(array)

        elif choice == 'q':
            return array

        else:
            print('Такой операции нет.')


def division_maximum(array):
    """Делит все элементы массива на максимальный элемент."""
    maximum = np.max(array)

    if maximum == 0:
        print('Ошибка. Нельзя делить на ноль.')
        return array

    array = np.round(array / maximum, 3)

    print('\n---- РЕЗУЛЬТАТ ----')
    for row in array:
        print(*row)

    return array


def sorted_array(array):
    """Сортирует элементы массива по возрастанию."""
    array = np.sort(array, axis=None).reshape(array.shape)

    print('\n---- РЕЗУЛЬТАТ ----')
    for row in array:
        print(*row)

    return array


def string_replacement(array):
    """Меняет местами первую и последнюю строки."""
    array = array.copy()
    array[[0, -1]] = array[[-1, 0]]

    print('\n---- РЕЗУЛЬТАТ ----')
    for row in array:
        print(*row)

    return array


def find_maximum_sum(array):
    """Находит столбец с наибольшей суммой элементов."""
    col_sums = array.sum(axis=0)
    max_col_index = int(np.argmax(col_sums))

    print('\n---- РЕЗУЛЬТАТ ----')
    print(f'Индекс столбца (нумерация с 0): {max_col_index}')
    print(f'Максимальная сумма: {col_sums[max_col_index]}')

def find_maximum_element(array):
    """Находит максимальный элемент и его индексы."""
    indices = np.unravel_index(
        np.argmax(array), array.shape
    )

    row_idx = int(indices[0])
    col_idx = int(indices[1])

    print('\n---- РЕЗУЛЬТАТ ----')
    print('Максимальное значение:', array[row_idx, col_idx])
    print('Индекс строки (нумерация с 0):', row_idx)
    print('Индекс столбца (нумерация с 0):', col_idx)

def main():
    """Запускает главную программу."""
    rows, columns = 1, 1
    array = np.zeros((rows, columns), dtype=int)

    while True:
        show_menu()
        choice = read_int('\nВаш выбор: ')

        if choice == 1:
            rows, columns = size_input()
            array = np.zeros((rows, columns), dtype=int)

        elif choice == 2:
            array = array_creation(rows, columns)

        elif choice == 3:
            view_array(array)

        elif choice == 4:
            array = array_functions(array)

        elif choice == 5:
            break

        else:
            print('Нет такой операции.')


if __name__ == '__main__':
    main()
    print('Работа завершена.')

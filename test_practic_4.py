
"""Тесты для функций работы с массивом."""

import numpy as np
import pytest

from practic_4 import (
    division_maximum,
    sorted_array,
    string_replacement,
    find_maximum_sum,
    find_maximum_element,
)


def test_division_maximum():
    """Проверяет деление элементов на максимум."""
    array = np.array([[2, 4], [6, 8]])
    result = division_maximum(array)

    expected = np.array([[0.25, 0.5], [0.75, 1.0]])
    np.testing.assert_array_equal(result, expected)


def test_division_maximum_zero():
    """Проверяет массив с максимальным значением 0."""
    array = np.array([[0, 0], [0, 0]])
    result = division_maximum(array)

    np.testing.assert_array_equal(result, array)


def test_sorted_array():
    """Проверяет сортировку элементов."""
    array = np.array([[4, 1], [3, 2]])
    result = sorted_array(array)

    expected = np.array([[1, 2], [3, 4]])
    np.testing.assert_array_equal(result, expected)


def test_string_replacement():
    """Проверяет обмен первой и последней строк."""
    array = np.array([[1, 2], [3, 4], [5, 6]])
    result = string_replacement(array)

    expected = np.array([[5, 6], [3, 4], [1, 2]])
    np.testing.assert_array_equal(result, expected)


def test_find_maximum_sum(capsys):
    """Проверяет поиск столбца с максимальной суммой."""
    array = np.array([[1, 5], [3, 2]])
    find_maximum_sum(array)

    output = capsys.readouterr().out
    assert 'Индекс столбца (нумерация с 0): 1' in output
    assert 'Максимальная сумма: 7'


def test_find_maximum_element(capsys):
    """Проверяет поиск максимального элемента."""
    array = np.array([[1, 5], [3, 2]])
    find_maximum_element(array)

    output = capsys.readouterr().out
    assert 'Максимальное значение: 5' in output
    assert 'Индекс строки (нумерация с 0): 0' in output
    assert 'Индекс столбца (нумерация с 0): 1' in output

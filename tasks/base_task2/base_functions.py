from typing import List
from copy import deepcopy


def get_part_of_array(X: List[List[float]]) -> List[List[float]]:
    """
    X - двумерный массив вещественных чисел размера n x m. Гарантируется что m >= 500
    Вернуть: двумерный массив, состоящий из каждого 4го элемента по оси размерности n 
    и c 120 по 500 c шагом 5 по оси размерности m
    """
    n = len(X)
    result = [[X[j][i] for i in range(120, 500, 5)] for j in range(0, n, 4)]
    return result


def sum_non_neg_diag(X: List[List[int]]) -> int:
    """
    Вернуть  сумму неотрицательных элементов на диагонали прямоугольной матрицы X. 
    Если неотрицательных элементов на диагонали нет, то вернуть -1
    """
    result = -1

    for i in range(min(len(X), len(X[0]))):
        if X[i][i] >= 0:
            if result == -1:
                result = X[i][i]
            else:
                result += X[i][i]    
    return result


def replace_values(X: List[List[float]]) -> List[List[float]]:
    """
    X - двумерный массив вещественных чисел размера n x m.
    По каждому столбцу нужно почитать среднее значение M.
    В каждом столбце отдельно заменить: значения, которые < 0.25M или > 1.5M на -1
    Вернуть: двумерный массив, копию от X, с измененными значениями по правилу выше
    """
    n = len(X)
    m = len(X[0])
    X_copy = X.copy()

    mean_colunm = [sum([X[j][i] for j in range(n)])/n for i in range(m)]
    X_copy = [[X_copy[i][j] if X_copy[i][j] >= 0.25*mean_colunm[j] and X_copy[i][j] <= 1.5*mean_colunm[j] 
                else -1 for j in range(m)] for i in range(n)]

    return X_copy



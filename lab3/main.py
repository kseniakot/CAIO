from copy import deepcopy as dc
import numpy as np


def get_OPT(p, Q, A) -> tuple:
    B = [dc(A[0])]
    C = [[i for i in range(Q+1)]]
    for k in range(1, p):
        B.append([])
        C.append([])
        for q in range(Q+1):
            cur_max, cur_x = - np.inf, None
            for xk in range(0, q+1):
                new_value = B[k-1][q-xk] + A[k][xk]
                if cur_max < new_value:
                    cur_max = new_value
                    cur_x = xk
            B[-1].append(cur_max)
            C[-1].append(cur_x)
    return B, C


def print_opt(B, C) -> None:
    print('B(k, q):')
    print(str(np.array(B)) + "\n")
    print("C:")
    print(str(np.array(C)))


def get_x_values(p, Q, C) -> list:
    answer, x_sum = [C[-1][-1]], C[-1][-1]
    for k in range(p-2, -1, -1):
        answer.append(C[k][Q-x_sum])
        x_sum += answer[-1]
    return answer


def print_answer(C, profit) -> None:
    print("\n" + "Максимальная прибыль =\t" + str(profit))
    print("Оптимальный план C =\t" + str(C[::-1]))


if __name__ == '__main__':
    A = np.array([ # прибыль i-го предприятия если ему выделить j ресурсов
        [0, 1, 2, 3],
        [0, 0, 1, 2],
        [0, 2, 2, 3],
    ], dtype=float)
    p, Q  = len(A), len(A[0]) - 1 # p - строки - количество предприятий, Q - столбцы - количество ресурсов, которые можно выделить
    B, C = get_OPT(p, Q, A) # B - матрица прибыли, C - матрица оптимальных планов
    print_opt(B, C)
    answer = get_x_values(p, Q, C)
    print_answer(answer, B[-1][-1])
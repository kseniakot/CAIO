import numpy as np
import math
from copy import deepcopy


MATRIX_A_INITIAL = np.array([
    [5, 9],
    [9, 5]
])
VECTOR_C = np.array([1, 1])
VECTOR_B = np.array([63, 63])
VECTOR_D_MINUS = np.array([1, 1])
VECTOR_D_PLUS = np.array([6, 6])


def get_solution_with_branch_and_bound_method(
        matrix_a: np.array, # constraints matrix
        vector_c: np.array, # target coefficients function
        vector_b: np.array, # right part of the constraints
        vector_d_minus: np.array, # lower bounds of the constraints
        vector_d_plus: np.array # upper bounds of the constraints
):
    c = deepcopy(vector_c)

    a = deepcopy(matrix_a)
    b = deepcopy(vector_b)
    d_minus = deepcopy(vector_d_minus)
    d_plus = deepcopy(vector_d_plus)
    n = len(c)
    m = len(a[0])

    for index in range(0, n, 1):
        if c[index] > 0:
            c[index] *= -1

            for row in range(0, n, 1):
                a[row][index] *= -1

            d_plus[index] *= -1
            d_minus[index] *= -1

            (d_plus[index], d_minus[index]) = (d_minus[index], d_plus[index])

    #  Приведение к канонической форме
    matrix_from_below = np.identity(n)
    matrix_from_right = np.identity(m + n)

    a = np.concatenate((a, matrix_from_below))
    a = np.concatenate((a, matrix_from_right), axis=1)

    b = np.concatenate((b, d_plus))
    d_minus = np.concatenate((d_minus, np.array([0] * (n + m))))
    c = np.concatenate((c, np.array([0] * (n + m))))

    alpha = 0 

    S = [] # stack

    x_star = [] # best optimal solution
    r = -np.inf # best optimal value

    S.append((c, a, b, d_minus, d_minus, alpha)) # add initial task to the stack

    iterations_count = 0

    while S:
        iterations_count += 1
        current_c, current_a, current_b, current_d_minus, current_delta, current_alpha = S.pop()

        print(f"\n--- Итерация {iterations_count} ---")
        print(f"c: {current_c}")
        print(f"b: {current_b}")
        print(f"d_minus: {current_d_minus}")
        print(f"delta: {current_delta}")
        print(f"alpha: {current_alpha}")

        alpha_new = current_alpha + np.dot(current_c, current_d_minus)
        b = current_b - np.dot(current_a, current_d_minus)

        B = [n + i for i in range(n + m)]

        x_wave = dual_simplex_method(current_c, current_a, b, B)

        if x_wave is None:
            print("Нет решения")
            continue
        else:
            print(f"x ̃: {x_wave}")

        is_integer = all(list(map(lambda x: x == int(x), x_wave)))

        if is_integer:
            x_lid = np.array(x_wave) + current_delta
            r_current = np.dot(current_c, x_lid) + alpha_new

            if len(x_star) == 0 or r < r_current:
                x_star = deepcopy(x_lid)
                r = r_current
            print(f"Целочисленный план: x ̂ = {x_lid}, r = {r_current}")
        else:
            first_float = -1

            for index in range(0, len(x_wave), 1):
                if int(x_wave[index]) != x_wave[index]:
                    first_float = index
                    break

            r_current = math.floor(np.dot(current_c, x_wave) + alpha_new)

            if len(x_star) == 0 or r < r_current:
                b_new_new = np.copy(b)
                b_new_new[m + first_float] = math.floor(x_wave[first_float])
                d_minus_new = np.zeros(2 * n + m)
                d_minus_new[first_float] = math.ceil(x_wave[first_float])
                new_delta = current_delta + d_minus_new

                S.append((current_c, current_a, b_new_new, np.zeros(2 * n + m), current_delta, alpha_new))
                S.append((current_c, current_a, b, d_minus_new, new_delta, alpha_new))

    if len(x_star) == 0:
        print('Задача несовместна')
        return None

    for i in range(n):
        if vector_c[i] >= 0:
            x_star[i] *= -1
    print('Результат: ')
    return x_star[:n]


def dual_simplex_method(c, A, b, B):
    while True:
        len_b = len(B)
        A_b = np.zeros((len_b, len_b))
        for i in range(len_b):
            A_b[:, i] = A[:, B[i]]

        A_b_inv = np.linalg.inv(A_b)

        c_b = [c[i] for i in B]

        y = np.dot(c_b, A_b_inv)
        k = np.zeros(len(c))
        A_b_inv_b = np.dot(A_b_inv, b)
        for i in range(len(B)):
            k[B[i]] = A_b_inv_b[i]
        jk = -1
        is_optimal_plan = True

        for el in k:
            if el < 0:
                jk = el
                is_optimal_plan = False
                break

        if is_optimal_plan:
            return k

        k0 = list(k).index(jk)
        delta_y = A_b[B.index(k0)]

        not_B = list(set(range(len(c))) - set(B))
        mu = np.zeros(len(not_B))
        for j in range(len(mu)):
            mu[j] = np.dot(delta_y, A[:, not_B[j]])

        neg_mu = list()
        for elem in mu:
            if elem < 0:
                neg_mu.append(not_B[list(mu).index(elem)])
        if not neg_mu:
            return None

        sigmas = np.zeros(len(neg_mu))
        for j in range(len(sigmas)):
            i = neg_mu[j]
            sigmas[j] = (c[i] - np.dot(A[:, i], y)) / mu[j]

        sigma0 = min(sigmas)
        j0 = list(sigmas).index(sigma0)

        B[B.index(k0)] = not_B[j0]


def main():
    solution = get_solution_with_branch_and_bound_method(
        MATRIX_A_INITIAL,
        VECTOR_C,
        VECTOR_B,
        VECTOR_D_MINUS,
        VECTOR_D_PLUS
    )

    print(solution)


if __name__ == '__main__':
    main()
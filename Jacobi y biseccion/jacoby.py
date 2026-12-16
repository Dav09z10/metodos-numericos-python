import numpy as np

A = np.array([[0.7,  0.1, -8.2],
              [25.0, -0.9, -0.3],
              [3.7, -7.3, -0.1]])
b = np.array([-56.4, 20.2, -18.9])

A_mod = A.copy()
b_mod = b.copy()

if abs(A_mod[1][0]) > abs(A_mod[0][0]) and abs(A_mod[1][0]) > abs(A_mod[2][0]):
    A_mod[[0, 1]] = A_mod[[1, 0]]
    b_mod[[0, 1]] = b_mod[[1, 0]]
elif abs(A_mod[2][0]) > abs(A_mod[0][0]) and abs(A_mod[2][0]) > abs(A_mod[1][0]):
    A_mod[[0, 2]] = A_mod[[2, 0]]
    b_mod[[0, 2]] = b_mod[[2, 0]]

if abs(A_mod[2][1]) > abs(A_mod[1][1]):
    A_mod[[1, 2]] = A_mod[[2, 1]]
    b_mod[[1, 2]] = b_mod[[2, 1]]


x1, x2, x3 = 0.0, 0.0, 0.0
Er1 = 1.0
Er2 = 1.0
Er3 = 1.0


def jacobi(A, b):
    global x1, x2, x3, Er1, Er2, Er3
    while Er1 >= 0.01 or Er2 >= 0.01 or Er3 >= 0.01:
        x1_ant, x2_ant, x3_ant = x1, x2, x3
        
        x1 = (b[0] - A[0][1]*x2_ant - A[0][2]*x3_ant) / A[0][0]
        x2 = (b[1] - A[1][0]*x1_ant - A[1][2]*x3_ant) / A[1][1]
        x3 = (b[2] - A[2][0]*x1_ant - A[2][1]*x2_ant) / A[2][2]
        
        Er1 = abs(1 - x1_ant / x1)
        Er2 = abs(1 - x2_ant / x2)
        Er3 = abs(1 - x3_ant / x3)

jacobi(A_mod, b_mod)

print("\nSolución aproximada:")
print(f"x1 = {x1:.3f}")
print(f"x2 = {x2:.3f}")
print(f"x3 = {x3:.3f}")
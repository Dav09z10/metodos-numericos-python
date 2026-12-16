import numpy as np
def Gauss_J(C):
    C[0] = C[0] / C[0][0]
    C[1] = C[1] - C[1][0] * C[0]
    C[2] = C[2] - C[2][0] * C[0]
    C[1] = C[1] / C[1][1]
    C[0] = C[0] - C[0][1] * C[1]
    C[2] = C[2] - C[2][1] * C[1]
    C[2] = C[2] / C[2][2]
    C[0] = C[0] - C[0][2] * C[2]
    C[1] = C[1] - C[1][2] * C[2]
    print(C)
D = np.array([[31.5, 9.0, 5.0, 2.0],
              [1.0, -1.0, 2.0, 1.0],
              [3.0, 0.0, -1.0, 3.0]])


Gauss_J(D)
x = D[:, 3]
print("\nSolución del sistema:")
print(f"x = {x[0]:.3f}")
print(f"y = {x[1]:.3f}")
print(f"z = {x[2]:.3f}")



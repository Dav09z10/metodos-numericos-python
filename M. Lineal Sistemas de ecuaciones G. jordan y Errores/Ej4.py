import numpy as np

def Gauss_J(C):
    C[0] = C[0] / C[0][0]
    C[1] = C[1] - C[1][0] * C[0]
    C[1] = C[1] / C[1][1]
    C[0] = C[0] - C[0][1] * C[1]
    print(C)

D = np.array([[3.0, 2.0, 7.0],
              [2.0, -1.0, 1.0]])

Gauss_J(D)
x = D[:, 2]
print("Solucion del sistema:")
print(f"x = {x[0]:.3f}")
print(f"y = {x[1]:.3f}")


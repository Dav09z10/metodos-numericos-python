import numpy as np

def factorizacion_LU_3x3(A):
    A = np.array(A, dtype=float)
    U = A.copy()
    
    L = np.zeros((3, 3))
    L[0, 0] = 1.0
    L[1, 1] = 1.0
    L[2, 2] = 1.0
    
    m21 = U[1, 0] / U[0, 0]
    U[1] = U[1] - m21 * U[0]
    L[1, 0] = m21

    m31 = U[2, 0] / U[0, 0]
    U[2] = U[2] - m31 * U[0]
    L[2, 0] = m31

    m32 = U[2, 1] / U[1, 1]
    U[2] = U[2] - m32 * U[1]
    L[2, 1] = m32

    return L, U


A = [[-2,  4, 1],
     [ 2,  4, 0],
     [ 2, -1, 6]]  # ← asegúrate que el -1 está con el signo negativo

L, U = factorizacion_LU_3x3(A)

print("Matriz L (triangular inferior con unos en diagonal):")
print(L)

print("\nMatriz U (triangular superior):")
np.set_printoptions(formatter={'float': lambda x: f"{x:.3f}"})
print(U)
np.set_printoptions()

print("\nVerificación: L @ U debe ser igual a A:")
print(L @ U)
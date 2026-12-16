import numpy as np

# Matriz aumentada del sistema
B = np.array([[0.0, 2.0, 6.0],
               [4.0, 2.0, 1.0]])
print("B", B)
def Gauss_J(A):

    if A[0, 0] == 0:
        A[[0, 1]] = A[[1, 0]]
        print("Se intercambiaron F1<-->F2")

    # Paso 1: hacer 1 el pivote de la primera fila
    A[0] = A[0] / A[0, 0]

    # Paso 2: eliminar el elemento debajo del pivote
    A[1] = A[1] - A[1, 0] * A[0]

    # Paso 3: hacer 1 el pivote de la segunda fila
    A[1] = A[1] / A[1, 1]

    # Paso 4: eliminar el elemento encima del segundo pivote
    A[0] = A[0] - A[0, 1] * A[1]
    print(A)


Gauss_J(B)
print("\n Solucion del sistema con B[0,0]=0:")
x = B[:, 2]
print(f"x = {x[0]:.3f}")
print(f"y = {x[1]:.3f}")

C = np.array([[2.0, 1.0, 5.0],
               [1.0, -1.0, 1.0]])
print("\nC",C)
print("\nSolucion del sistema Con C[0,0] ≠ 0:")
Gauss_J(C)
z = C[:, 2]
print(f"x = {z[0]:.3f}")
print(f"y = {z[1]:.3f}")


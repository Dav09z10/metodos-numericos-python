import numpy as np

A = np.array([[2,  -1, 7],
              [5, 1,  -3],
              [1, -8,  2]])

b = np.array([3, 3, -1])

def gauss_seidel(A, b):
    x, y, z = 0.0, 0.0, 0.0

    Er1 = 1.0
    Er2 = 1.0
    Er3 = 1.0

    nivelT = 0.01
    i = 0

    print("Método de Gauss-Seidel")
    print("5x + y - 3z = 3")
    print("x - 8y + 2z = -1")
    print("2x - y + 7z = 3")
    print(f"Tolerancia = {nivelT}\n")

    while Er1 >= nivelT or Er2 >= nivelT or Er3 >= nivelT:
        x_ant, y_ant, z_ant = x, y, z

        # Gauss-Seidel: usar los valores más recientes
        x = (b[0] - A[0][1]*y_ant - A[0][2]*z_ant) / A[0][0]  
        y = (b[1] - A[1][0]*x - A[1][2]*z_ant) / A[1][1]       
        z = (b[2] - A[2][0]*x - A[2][1]*y) / A[2][2]         

        if x != 0:
            Er1 = abs(1 - x_ant / x)
        else:
            Er1 = abs(x - x_ant)

        if y != 0:
            Er2 = abs(1 - y_ant / y)
        else:
            Er2 = abs(y - y_ant)

        if z != 0:
            Er3 = abs(1 - z_ant / z)
        else:
            Er3 = abs(z - z_ant)

        i += 1

    print("\nSolución aproximada final:")
    print(f"x = {x:.3f}")
    print(f"y = {y:.3f}")
    print(f"z = {z:.3f}")
    print(f"Convergió en {i} iteraciones.")

    return x, y, z

gauss_seidel(A, b)
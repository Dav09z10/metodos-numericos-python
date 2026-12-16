def Gauss_J(C):
    C[0] = C[0]/C[0][0]
    C[1] = C[1] - C[1][0]*C[0]
    C[1] = C[1]/C[1][1]
    C[0] = C[0] - C[0 ,1]*C[1]

    print(C)

import numpy as np

D = np.array([[31.5,9.0,86.25],
              [9.0,3.0,24.8]])

Gauss_J(D)
x = D[:, 2]        

print("Solucion del sistema:")
print(f"x = {x[0]:.3f}")
print(f"y = {x[1]:.3f}")
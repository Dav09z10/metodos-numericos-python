import sympy as sp
import numpy as np

datos = np.array([[1.5, 4.2],
                  [3.0, 8.5],
                  [4.5, 12.1]])

n = datos.shape[0]  

a1, a0 = sp.symbols('a1 a0')
S = 0
for i in range(n):
    xi = datos[i, 0]
    yi = datos[i, 1]
    S += (a1 * xi + a0 - yi)**2

print("Suma de cuadrados (S):")
print(S)
print()

dSda1 = sp.diff(S, a1)
dSda0 = sp.diff(S, a0)

dSda1_simp = dSda1 / 2
dSda0_simp = dSda0 / 2

print("Derivadas parciales igualadas a cero:")
print(f"∂S/∂a1 simplificada = {dSda1_simp} = 0")
print(f"∂S/∂a0 simplificada = {dSda0_simp} = 0")
print()

co01 = float(dSda1_simp.coeff(a1))          
co02 = float(dSda1_simp.coeff(a0))          
co03 = float(dSda1_simp.subs({a1:0, a0:0})) 
b1 = -co03

coef10 = float(dSda0_simp.coeff(a1))
coef11 = float(dSda0_simp.coeff(a0))
co13 = float(dSda0_simp.subs({a1:0, a0:0}))
b2 = -co13

print("Sistema normal (después de igualar a cero y simplificar):")
print(f"  {co01} a1 + {co02} a0 = {b1}")
print(f"  {coef10} a1 + {coef11} a0 = {b2}")
print()

C = np.array([[co01, co02, b1],
              [coef10, coef11, b2]], dtype=float)

print("Matriz aumentada inicial:")
print(C)
print()

def Gauss_J(C):
    C[0] = C[0] / C[0][0]
    C[1] = C[1] - C[1][0] * C[0]
    C[1] = C[1] / C[1][1]
    C[0] = C[0] - C[0][1] * C[1]
    print("Matriz después de Gauss-Jordan:")
    print(C)

Gauss_J(C)

ra1 = C[0][2]
ra0 = C[1][2]
print(f"\nModelo: F = {ra1:.3f} * m + {ra0:.3f}")

y = datos[:, 1]
yest = ra1 * datos[:, 0] + ra0
ymedia = np.mean(y)

num = np.sum((yest - ymedia)**2)
den = np.sum((y - ymedia)**2)
R2 = num/den

print(f"\nR² = {R2:.3f} = {round(R2, 3) * 100:.2f}%")

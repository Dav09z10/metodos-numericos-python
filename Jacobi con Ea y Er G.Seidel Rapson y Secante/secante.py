import math

def f(x):
     return math.exp(-x)-x
x0 = 2.0
x1 = 3.0
tol = 0.01
error = 1.0
i = 0

print("Método de la Secante")
print(f"g(x) = e^(-x) - x")
print(f"x0 = {x0}, x1 = {x1}")
print(f"Tolerancia = {tol}")

while error >= tol:
    fx0 = f(x0)
    fx1 = f(x1)
    
    x_nuevo = x1 - fx1 * (x1 - x0)/(fx1 - fx0)
    
    if x_nuevo != 0:
        error = abs(1 - x1 / x_nuevo)  
    else:
        error = abs(x_nuevo - x1)
    
    i += 1  
    x0, x1 = x1, x_nuevo

print(f"Raíz aproximada: x = {x_nuevo:.3f}")
print(f"Se llego a la raiz en {i} iteraciones.")
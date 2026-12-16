import math
def f(x):
      return x**3 + x**4 - 3*x + 1
a = 0.0
b = 0.5
if f(a)*f(b) >= 0:
    print("Error: f(a) y f(b) no tienen signos opuestos.")
    exit()

error = 1.0
p_anterior = 0.0 

while error >= 0.000001:
    p = (a*f(b) - b*f(a))/(f(b) - f(a))
    error = abs(p - p_anterior)  
    
    if f(p) * f(b) < 0:
        a = p
    else:
        b = p
    
    p_anterior = p

print("\nSolución aproximada:")
print(f"x = {p:.6f}")
print(f"Error final = {error:.6f}")
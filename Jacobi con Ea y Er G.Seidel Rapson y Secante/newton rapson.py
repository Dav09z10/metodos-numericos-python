import sympy as sp

x = sp.Symbol('x')
f = sp.exp(-x) - x         
tolerancia = 0.01

def newton_raphson(f, x0):
    df = sp.diff(f, x)
    
    xi = x0
    error = 1.0
    i = 0
    
    print(f"\nMétodo de Newton-Raphson")
    print(f"f(x) = {f}")
    print(f"Valor inicial x0 = {x0}")
    print(f"Tolerancia = {tolerancia}")

    while error >= tolerancia:            #c)criterio para que elalgoritmo pare
        fx = f.subs(x, xi).evalf()
        dfx = df.subs(x, xi).evalf()
        
        if abs(fx) < 0.000000000001: 
            print("Raíz encontrada exactamente.")
            return xi
        
        if abs(dfx) < 0.000000000001:
            print("Error: derivada iguala 0. No se puede continuar.")
            return None
        
        x_nuevo = xi-fx/dfx
        
        if x_nuevo != 0:
            error = abs(1 - xi/x_nuevo)
        else:
            error = abs(x_nuevo- xi)
        
        i += 1   
        xi = x_nuevo
    
    print(f"Raíz aproximada: x = {xi:.3f}")
    print(f"Se llego a la raiz en {i} iteraciones.")

newton_raphson(f, x0=2.0)
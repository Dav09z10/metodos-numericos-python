import numpy as np

def LU(A):
    
    #Paso 1: U ← A 
    U = A.copy()
    
    #Paso 2: L ← matriz identidad 3×3 
    L = np.zeros((3, 3))
    L[0, 0] = 1.0
    L[1, 1] = 1.0
    L[2, 2] = 1.0
    
    #Eliminar elemento (2,1)
    # Paso 3: m21 ← U[2,1] / U[1,1]  
    m21 = U[1, 0] / U[0, 0]
    
    # Paso 4: F2 ← F2 - m21 * F1
    U[1] = U[1] - m21 * U[0]      
    
    # Paso 5: Guardar multiplicador L[2,1] ← m21
    L[1, 0] = m21               
    
    #Eliminar elemento (3,1)
    # Paso 6: m31 ← U[3,1] / U[1,1]
    m31 = U[2, 0] / U[0, 0]
    
    # Paso 7: F3 ← F3 - m31 * F1
    U[2] = U[2] - m31 * U[0]
    
    # Paso 8: Guardar multiplicador L[3,1] ← m31
    L[2, 0] = m31                 
    
    #Eliminar elemento (3,2)
    # Paso 9: m32 ← U[3,2] / U[2,2] 
    m32 = U[2, 1] / U[1, 1]
    
    # Paso 10: F3 ← F3 - m32 * F2
    U[2] = U[2] - m32 * U[1]      
    
    # Paso 11: Guardar multiplicador L[3,2] ← m32
    L[2, 1] = m32             
    
    # Paso 12: U es triangular superior
    # Paso 13: Retornar L, U
    return L, U

A = np.array([[2.0, -3.0, 5.0, 2.0],
              [1.0, -1.0, 2.0, 1.0],
              [3.0, 0.0, -1.0, 3.0]])

L, U = LU(A)

print("Matriz L:")
print(L)
print("\nMatriz U:")
print(U)
print("\nL*U= A:")
print(L@U)
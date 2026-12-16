import math


eA = [2.29, 2.30, 2.31, 2.30, 2.29]
eB = [2.50, 2.49, 2.51, 2.50, 2.50]
eC = [2.10, 2.40, 2.20, 2.35, 2.45]
vr = 2.300

# Promedios
sumA = 0
for x in eA: sumA += x
promA = sumA / 5

sumB = 0
for x in eB: sumB += x
promB = sumB / 5

sumC = 0
for x in eC: sumC += x
promC = sumC / 5

# Errores absolutos
errA = vr - promA
if errA < 0: errA = -errA
errB = vr - promB
if errB < 0: errB = -errB
errC = vr - promC
if errC < 0: errC = -errC

# Desviaciones estándar)
sumCuadA = 0
for x in eA:
    dif = x - promA
    sumCuadA += dif * dif
desvA = math.sqrt(sumCuadA / 4)

sumCuadB = 0
for x in eB:
    dif = x - promB
    sumCuadB += dif * dif
desvB = math.sqrt(sumCuadB / 4)

sumCuadC = 0
for x in eC:
    dif = x - promC
    sumCuadC += dif * dif
desvC = math.sqrt(sumCuadC / 4)

# Resultados
print("RESULTADOS")
print(f"A:  Promedio={promA:.3f} Error Rerlativo={errA:.3f} Desviacion Estandar ={desvA:.3f}")
print(f"B:  Promedio={promB:.3f} Error Relativo={errB:.3f}  Desviacion Estandar={desvB:.3f}")
print(f"C: Ppromedio={promC:.3f} Error Relativo={errC:.3f}  Desviacion Estandar={desvC:.3f}")

# Comparaciones
if errA <= errB and errA <= errC: exacto = "A"
elif errB <= errA and errB <= errC: exacto = "B"
else: exacto = "C"

if desvA <= desvB and desvA <= desvC: preciso = "A"
elif desvB <= desvA and desvB <= desvC:  preciso = "B"
else:  preciso = "C"

print(f"\nEstudiante que obtuvo la medición más exacta: {exacto} (error mínimo)")
print(f"Estudiante que obtuvo la medición más precisa: {preciso} (desviación mínima)")


# Métodos numéricos en Python

Colección académica de programas en Python para practicar métodos numéricos. El repositorio incluye algoritmos de solución de sistemas lineales, búsqueda de raíces, regresión lineal y análisis de errores, además de documentos de apoyo para algunos temas.

> **Importante:** los programas son ejercicios independientes con datos de ejemplo escritos dentro de cada archivo. No forman una biblioteca común ni todos ofrecen una interfaz para introducir datos. La documentación describe lo que hace cada implementación y señala sus limitaciones; no sustituye la verificación matemática de los resultados.

## Contenido

- [Requisitos y ejecución](#requisitos-y-ejecución)
- [Mapa de programas](#mapa-de-programas)
- [Métodos implementados](#métodos-implementados)
- [Cómo se calcula el error](#cómo-se-calcula-el-error)
- [Limitaciones y precauciones](#limitaciones-y-precauciones)
- [Material complementario](#material-complementario)
- [Wiki y documentación ampliada](#wiki-y-documentación-ampliada)

## Requisitos y ejecución

Se necesita Python 3. Los programas que importan bibliotecas externas requieren NumPy y/o SymPy:

```bash
python -m pip install numpy sympy
```

Cada script se ejecuta por separado desde la carpeta raíz. Por ejemplo:

```bash
python "Jacobi y biseccion/Biseccion.py"
python "Regresion lineal/modelo.py"
```

Las comillas son necesarias porque varios nombres de carpetas y archivos contienen espacios. Los programas imprimen los resultados en la terminal. Para probar otro problema, edita los valores iniciales, matrices o tolerancias que aparecen al comienzo o al final del script.

## Mapa de programas

| Archivo | Método o tema | Qué hace |
|---|---|---|
| `Gauss Jordan 3 y LU/gausjordan3.py` | Gauss-Jordan, sistema 3×3 | Reduce una matriz aumentada a la forma escalonada reducida y muestra las tres incógnitas. |
| `Gauss Jordan 3 y LU/ej5.py` | Factorización LU, matriz 3×3 | Calcula `A = L·U` sin pivoteo y comprueba el producto. |
| `M. Lineal Sistemas de ecuaciones G. jordan y Errores/Gaus jordan.py` | Gauss-Jordan, sistema 2×2 | Resuelve el sistema almacenado en una matriz aumentada. |
| `M. Lineal Sistemas de ecuaciones G. jordan y Errores/Ej4.py` | Gauss-Jordan, sistema 2×2 | Segunda versión del mismo procedimiento, con otro ejemplo. |
| `Parcial 1/G. Jordan validado 0.0 p2.py` | Gauss-Jordan con intercambio de filas | Intercambia las filas si el primer pivote es cero y resuelve dos ejemplos. |
| `Parcial 1/LU p1.py` | Eliminación LU, matriz aumentada 3×4 | Aplica eliminación por filas y guarda los multiplicadores en `L`; la última columna también se transforma. |
| `Jacobi con Ea y Er G.Seidel Rapson y Secante/JACOBI_P.py` | Jacobi, sistema 3×3 | Actualiza simultáneamente las incógnitas usando los valores de la iteración anterior. |
| `Jacobi con Ea y Er G.Seidel Rapson y Secante/seidel.py` | Gauss-Seidel, sistema 3×3 | Actualiza las incógnitas en secuencia, reutilizando de inmediato los valores nuevos. |
| `Jacobi y biseccion/jacoby.py` | Jacobi con reordenamiento de filas | Reordena ecuaciones según el tamaño de ciertos coeficientes diagonales y luego itera. |
| `Jacobi con Ea y Er G.Seidel Rapson y Secante/newton rapson.py` | Newton-Raphson | Deriva simbólicamente la función y aplica la iteración de Newton desde `x0`. |
| `Jacobi con Ea y Er G.Seidel Rapson y Secante/secante.py` | Secante | Aproxima una raíz usando dos estimaciones previas, sin calcular derivadas. |
| `Jacobi y biseccion/Biseccion.py` | Falsa posición (regula falsi) | Interpola entre los extremos de un intervalo y conserva el subintervalo con cambio de signo. **No implementa bisección clásica.** |
| `Regresion lineal/modelo.py` | Regresión lineal por mínimos cuadrados | Construye las ecuaciones normales, las resuelve con Gauss-Jordan y calcula `R²`. |
| `Parcial 1/Desviacion y Er p3.py` | Exactitud y precisión | Calcula promedios, error absoluto respecto al valor de referencia y desviación estándar muestral. |

## Métodos implementados

### Eliminación de Gauss-Jordan

Se trabaja sobre una matriz aumentada `[A | b]`. El algoritmo normaliza una fila para que el pivote valga 1 y usa esa fila para hacer ceros en la misma columna de las demás filas. Al terminar, si el sistema tiene una solución única, la parte izquierda queda como la identidad y la última columna contiene la solución.

Los archivos de la tabla son ejemplos codificados para sistemas de dos o tres incógnitas. La implementación de `Parcial 1/G. Jordan validado 0.0 p2.py` incluye un intercambio de filas cuando el primer pivote es cero; las demás versiones no comprueban todos los pivotes antes de dividir.

### Factorización LU

La eliminación gaussiana transforma `A` en una matriz triangular superior `U`. Cada multiplicador usado para eliminar un elemento bajo la diagonal se guarda en la posición correspondiente de la matriz triangular inferior `L`; su diagonal contiene unos. Así se busca cumplir `A = L·U`.

`Gauss Jordan 3 y LU/ej5.py` recibe una matriz cuadrada 3×3. `Parcial 1/LU p1.py`, en cambio, usa una matriz aumentada 3×4: la eliminación transforma también la columna independiente, por lo que su `U` incluye esa columna y `L @ U` reproduce la matriz aumentada inicial. Estas versiones no implementan pivoteo parcial y presuponen pivotes no nulos.

### Jacobi y Gauss-Seidel

Ambos métodos despejan cada incógnita de su ecuación y repiten esos despejes hasta que los cambios relativos estimados bajan de la tolerancia `0.01`.

- **Jacobi:** calcula todas las incógnitas nuevas usando únicamente los valores de la iteración anterior.
- **Gauss-Seidel:** calcula en secuencia; cada incógnita nueva se usa inmediatamente para calcular las siguientes.
- **Reordenamiento de filas:** `Jacobi y biseccion/jacoby.py` intenta colocar coeficientes grandes en la diagonal antes de ejecutar Jacobi. Reordenar filas no garantiza por sí solo convergencia.

La convergencia depende del sistema y del orden de sus ecuaciones. Los scripts de ejemplo tienen tolerancia fija y no establecen un máximo de iteraciones.

### Métodos para raíces de una función

- **Newton-Raphson:** calcula `x_(n+1) = x_n - f(x_n)/f'(x_n)`. El script usa SymPy para derivar `f(x) = exp(-x) - x` y comienza en `x0 = 2`.
- **Secante:** usa la recta que pasa por los dos últimos puntos, con `x_(n+1) = x_n - f(x_n)(x_n - x_(n-1))/(f(x_n) - f(x_(n-1)))`. Usa la misma función del ejemplo de Newton, pero empieza en `2` y `3`.
- **Falsa posición:** en `Biseccion.py` el nuevo punto es la intersección con el eje x de la recta entre los extremos. Se mantiene el intervalo cuyo producto de valores conserva el cambio de signo. La fórmula y el nombre del archivo difieren: no es bisección clásica, que calcularía el punto medio `(a+b)/2`.

### Regresión lineal

`Regresion lineal/modelo.py` ajusta el modelo `y = a1·x + a0`. Forma la suma de cuadrados de los residuos, deriva respecto a `a1` y `a0`, y al igualar las derivadas a cero obtiene las ecuaciones normales. Resuelve ese sistema 2×2 con Gauss-Jordan y calcula un coeficiente `R²` para los datos de ejemplo.

### Análisis de mediciones

`Parcial 1/Desviacion y Er p3.py` procesa tres listas de mediciones (`eA`, `eB` y `eC`) y un valor de referencia (`vr`). Para cada lista obtiene:

- el promedio aritmético;
- el error absoluto `|vr - promedio|` (aunque algunas etiquetas de salida lo llaman “error relativo”);
- la desviación estándar **muestral**, dividiendo la suma de cuadrados por `n - 1`.

Luego identifica por separado la medición más exacta (menor error absoluto) y la más precisa (menor desviación estándar).

## Cómo se calcula el error

Los métodos iterativos comparan iteraciones consecutivas usando una variante del error relativo aproximado:

`|1 - valor_anterior / valor_nuevo|`

Cuando el valor nuevo es cero, algunos scripts recurren a la diferencia absoluta para evitar la división por cero. En `Jacobi y biseccion/jacoby.py` no existe esa protección. Además, este criterio mide el cambio entre iteraciones, no demuestra por sí solo que la solución satisfaga el sistema o que el método haya convergido.

## Limitaciones y precauciones

- Los datos y las tolerancias están fijados en los propios scripts; cambia esos valores para resolver otro ejercicio.
- Los algoritmos de eliminación pueden dividir por cero si aparece un pivote nulo. Solo el ejemplo de Gauss-Jordan del parcial maneja el caso de un primer pivote nulo, mediante intercambio de filas.
- Los ejemplos LU no realizan pivoteo; una matriz puede requerir intercambio de filas incluso si es invertible.
- Jacobi y Gauss-Seidel pueden divergir. Los ciclos iterativos no tienen un límite de iteraciones, por lo que un ejemplo no convergente podría tardar indefinidamente.
- La falsa posición y la secante pueden dividir por cero si sus denominadores se anulan. Newton-Raphson detecta una derivada prácticamente nula.
- Conviene comprobar las soluciones sustituyéndolas en las ecuaciones originales y, para métodos iterativos, revisar el residuo `A·x - b`.

## Material complementario

El repositorio también contiene documentos de Word, PDF y texto asociados con los talleres, sistemas lineales, integración numérica y el método de Euler. No son programas Python ejecutables. En particular, el árbol actual incluye material de apoyo sobre integración (`Integracion Numerica/Depsek/Invstigacion.txt`) y EDO/Euler (`EDO y Metodo de Euler/`), pero no un script Python para esos temas.

## Wiki y documentación ampliada

La [wiki de documentación del repositorio](docs/wiki/Home.md) incluye el recorrido conceptual, las fórmulas principales y cómo se relacionan los scripts con cada método. Está versionada junto con el código para que sus páginas sean fáciles de encontrar y mantener.

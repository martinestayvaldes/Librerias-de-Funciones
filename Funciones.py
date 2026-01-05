import math

# Promedio
"""
Calcula la media aritmética de una lista de valores. Considerando que no hay listas vacias o valores iguales a 0.
x : Lista de valores numéricos.
Retorna: Promedio de los elementos de la lista.
"""
def promedio(x):
    return sum(x) / len(x)


# Mediana
"""
Calcula la mediana de un conjunto de datos.
Ordena los datos y retorna el valor central. Si la cantidad
de elementos es par, retorna el promedio de los dos valores centrales.
x : Lista de valores numéricos.
Retorna: Mediana del conjunto de datos.
"""
def mediana(x):
    y = sorted(x)
    n = len(y)
    m = n // 2
    return y[m] if n % 2 else (y[m - 1] + y[m]) / 2


# Moda
"""
Calcula la moda de un conjunto de datos.
Determina el o los valores que aparecen con mayor frecuencia
en la lista.
x : Lista de valores (numéricos o comparables).
Retorna: Lista con el o los valores más frecuentes.
"""
def moda(x):
    valores = []
    frecuencias = []

    for v in x:
        if v in valores:
            frecuencias[valores.index(v)] += 1
        else:
            valores.append(v)
            frecuencias.append(1)

    max_f = max(frecuencias)
    return [valores[i] for i in range(len(valores)) if frecuencias[i] == max_f]


# Cuartiles
"""
Calcula los cuartiles de un conjunto de datos.
Q1 corresponde al percentil 25,
Q2 a la mediana (percentil 50),
Q3 al percentil 75.
x : Lista de valores numéricos.
Retorna: (Q1, Q2, Q3)
"""
def cuartiles(x):
    y = sorted(x)
    n = len(y)

    q2 = mediana(y)
    mitad = n // 2

    inferior = y[:mitad]
    superior = y[mitad:] if n % 2 == 0 else y[mitad + 1:]

    q1 = mediana(inferior)
    q3 = mediana(superior)

    return q1, q2, q3


# Percentil
"""
Calcula el percentil p de un conjunto de datos usando
interpolación lineal.
x : Lista de valores numéricos.
p : Percentil a calcular (0 <= p <= 100).
Retorna: Valor correspondiente al percentil p.
"""
def percentil(x, p):
    y = sorted(x)
    k = (len(y) - 1) * p / 100
    f = math.floor(k)
    c = math.ceil(k)

    if f == c:
        return y[int(k)]

    return y[f] + (k - f) * (y[c] - y[f])


# Desviación estándar
"""
Calcula la desviación estándar poblacional de un conjunto de datos.
Mide la dispersión de los valores respecto al promedio.
x : Lista de valores numéricos.
Retorna: Desviación estándar poblacional.
"""
def desviacion_estandar(x):
    mu = promedio(x) #Aqui se hace el llamado a la primera funcion definida (promedio)
    return math.sqrt(sum((xi - mu) ** 2 for xi in x) / len(x))


# Desviación absoluta de la mediana (MAD)
"""
Calcula la desviación absoluta de la mediana (MAD).
Es una medida robusta de dispersión, menos sensible a valores extremos.
x : Lista de valores numéricos.
Retorna: Desviación absoluta de la mediana.
"""
def mad(x):
    m = mediana(x)
    return mediana([abs(xi - m) for xi in x])


# Covarianza
"""
Calcula la covarianza poblacional entre dos variables.
Indica cómo varían conjuntamente dos conjuntos de datos.
x : Primera lista de valores numéricos.
y : Segunda lista de valores numéricos (mismo tamaño que x).
Retorna: Covarianza entre x e y.
"""
def covarianza(x, y):
    mx = promedio(x)
    my = promedio(y)
    return sum((x[i] - mx) * (y[i] - my) for i in range(len(x))) / len(x)


# Correlación de Pearson
"""
Calcula el coeficiente de correlación de Pearson entre dos variables.
Mide la intensidad y dirección de la relación lineal entre dos conjuntos
de datos.
x : Primera lista de valores numéricos.
y : Segunda lista de valores numéricos (mismo tamaño que x).
Retorna: Coeficiente de correlación de Pearson (-1 <= r <= 1).
"""
def correlacion(x, y):
    return covarianza(x, y) / (desviacion_estandar(x) * desviacion_estandar(y))

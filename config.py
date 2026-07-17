"""
Configuracion global del simulador BioBot.

Aqui viven TODAS las constantes del proyecto. La idea es que un estudiante pueda
abrir este archivo, cambiar un numero y ver como afecta la simulacion, sin tener
que bucear en el resto del codigo.
"""

# ---------------------------------------------------------------------------
# El jardin (la grilla)
# ---------------------------------------------------------------------------

# Tamano de la grilla: el jardin es un cuadrado de GRID_SIZE x GRID_SIZE celdas.
#
# Recomendado: 5. Es lo bastante chico como para poder seguir la Iteracion de
# Valor "a mano" (Mision 3) y para que rime con el vial de 5x5x5 = 125 de la
# Mision 2. Se puede subir hasta ~10 para experimentar (ver como crece el costo
# de la Iteracion de Valor), pero mas alla de eso la GUI se vuelve ilegible.
GRID_SIZE = 5

# ---------------------------------------------------------------------------
# Mision 1 - Girasol (Fibonacci + espiral de Vogel)
# ---------------------------------------------------------------------------

# El angulo aureo: 137.5 grados. Es 360 / phi^2, donde phi es la razon aurea
# (el limite de F(n+1)/F(n) de la sucesion de Fibonacci). Este angulo es lo que
# hace que las semillas del girasol no se solapen y llenen el disco de forma
# pareja.
ANGULO_AUREO = 137.5

# Factor de escala del radio de la espiral. Solo afecta el "tamano" del dibujo.
ESCALA_ESPIRAL = 1.0

# ---------------------------------------------------------------------------
# Mision 2 - Mochila (Knapsack 0/1)
# ---------------------------------------------------------------------------

# Capacidad del vial: 5 x 5 x 5 = 125 unidades de volumen. Es fija.
CAPACIDAD_VIAL = 125

# ---------------------------------------------------------------------------
# Mision 3 - Navegacion (MDP + Iteracion de Valor)
# ---------------------------------------------------------------------------

# El mundo es ESTOCASTICO: cuando BioBot decide moverse en una direccion, a
# veces "resbala". Con esta probabilidad el movimiento sale como se planeo; el
# resto se reparte entre resbalar a los lados.
PROB_EXITO_MOVIMIENTO = 0.8

# Costo de dar un paso. Como queremos MINIMIZAR el tiempo esperado de entrega,
# cada paso "cuesta" tiempo. Llegar al investigador no cuesta nada (es la meta).
COSTO_PASO = 1.0

# Factor de descuento de la ecuacion de Bellman (entre 0 y 1). Con 1.0 el MDP
# minimiza el numero esperado de pasos de forma directa.
GAMMA = 1.0

# Umbral de convergencia: la Iteracion de Valor se detiene cuando los valores
# ya casi no cambian entre una iteracion y la siguiente (delta < EPSILON).
EPSILON = 1e-4

# ---------------------------------------------------------------------------
# Reproducibilidad
# ---------------------------------------------------------------------------

# Semilla del generador aleatorio. Fijarla hace que la simulacion de siempre el
# mismo resultado, lo cual es comodo para explicar en clase. Cambiala (o ponla
# en None) para obtener jardines distintos.
SEED = 42

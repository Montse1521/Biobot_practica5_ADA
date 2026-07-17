# BioBot — simulador educativo de Programación Dinámica

BioBot es un robot que recorre un jardín botánico cumpliendo tres misiones. La
gracia del proyecto es que **las tres misiones son, en el fondo, el mismo patrón
de Programación Dinámica (DP)**: "llenar una tabla usando una relación de
recurrencia". Lo único que cambia entre una misión y otra es *qué significa cada
casilla de la tabla* (el **estado**).

| Misión | Tabla DP | Recurrencia | Concepto |
|--------|----------|-------------|----------|
| 1. Girasol | `memo[n]` | `F(n) = F(n-1) + F(n-2)` | Fibonacci con memoización |
| 2. Mochila | `tabla[i][c]` | incluir vs. excluir muestra `i` | Knapsack 0/1 |
| 3. Navegación | `V[celda]` | Bellman: `V(s) = mín_a [ costo + γ·Σ P(s'|s,a)·V(s') ]` | MDP + Iteración de Valor |

![Misión 3: persecución con Iteración de Valor](docs/img/captura_mision3.png)

El código está escrito para **estudiantes que recién aprenden estos conceptos**:
las recurrencias se llenan con bucles explícitos (nada de trucos vectorizados que
las escondan), los nombres están en español, los comentarios conectan el código
con la matemática, y la semilla aleatoria está fija para que los resultados sean
reproducibles en clase.

## Las tres misiones

### Misión 1 — Girasol (Fibonacci + memoización)
Compara Fibonacci **ingenuo** (recursión doble, costo exponencial) contra la
versión **memoizada** (costo lineal), midiendo las variables del experimento:
**tiempo, número de cálculos y memoria**. Para `n = 30` el ingenuo hace ~2.7
millones de llamadas y el memoizado solo 59, dando el mismo resultado. Las
semillas se dibujan en espiral con el **ángulo áureo (137.5°)** usando el modelo
de Vogel (`r = c·√i`), que es lo que hace que un girasol llene su disco de forma
pareja.

### Misión 2 — Mochila (Knapsack 0/1)
El vial tiene capacidad fija de **125** unidades (5×5×5). Cada muestra ocupa un
volumen y aporta un valor científico; no se puede partir (se toma entera o se
deja). El algoritmo llena la tabla DP y **reconstruye** qué muestras maximizan el
valor total sin pasarse de la capacidad.

### Misión 3 — Navegación (MDP + Iteración de Valor)
BioBot debe llegar al investigador, que **se mueve**, esquivando obstáculos
(rocas y árboles) en un mundo **estocástico** (cada movimiento puede "resbalar").
La **Iteración de Valor** aplica la ecuación de Bellman hasta converger y produce
la **política óptima** π(celda) → acción que minimiza el tiempo esperado de
entrega. Cuando el investigador se mueve, se vuelve a planear.

## Cómo correr

Instalar dependencias:

```bash
pip install -r requirements.txt
# En Linux, para la GUI también: sudo apt install python3-tk
```

**Demo por consola** (no necesita interfaz gráfica; ideal para ver las tablas):

```bash
python demo_consola.py
```

**Interfaz gráfica** (jardín animado + una pestaña por misión):

```bash
python -m ui.app      # o tambien:  python ui/app.py
```

La ventana tiene el jardín a la izquierda (compartido por las misiones 2 y 3)
y un cuaderno con tres pestañas a la derecha:

- **Misión 1 — Girasol**: el número de semillas `n` (la *variable
  independiente* del experimento) se configura con un spinbox. "Animar espiral"
  dibuja las semillas una por una con el ángulo áureo; "Comparar rendimiento"
  mide las variables dependientes (tiempo, número de cálculos y memoria) del
  Fibonacci ingenuo vs. el memoizado. Para `n > 30` el ingenuo se omite (costo
  ~2^n) y se mide solo el memoizado.
- **Misión 2 — Mochila**: el Knapsack elige las muestras de mayor valor que
  caben en el vial (quedan marcadas con un anillo dorado; las descartadas se
  atenúan) y BioBot **recorre el jardín de forma animada** recogiéndolas, con
  el inventario y la barra del vial actualizándose en vivo.
- **Misión 3 — Navegación**: "Iniciar persecución" arranca la simulación: el
  **investigador se mueve solo** por el jardín y BioBot lo persigue,
  replaneando con Iteración de Valor en cada paso (se pueden mostrar las
  flechas de la política y los valores V sobre la grilla).

La barra superior permite cambiar el tamaño de la grilla, generar un jardín
nuevo (semilla aleatoria), repartir muestras y regular la velocidad de las
animaciones.

> **Nota:** la GUI necesita **Tkinter** y una **pantalla (display)**. En un
> GitHub Codespace o servidor sin escritorio no hay display, así que la ventana
> no puede abrirse (verás un error de `$DISPLAY` o `No module named 'tkinter'`).
> En esos entornos usá `python demo_consola.py`, que muestra las tres misiones
> por texto sin necesidad de interfaz gráfica. Para ver la GUI, ejecutá el
> proyecto en tu computadora local (con `python3-tk` instalado).

Al completar las tres misiones se desbloquea la pestaña **"En común (PD)"**,
que resume el patrón compartido (Estado / Decisión / Tabla / Bellman):

| Misión 2 en acción | Resumen final |
|---|---|
| ![Misión 2](docs/img/captura_mision2.png) | ![En común](docs/img/captura_resumen.png) |

## Estructura del proyecto

```
biobot/
├── config.py                     # todas las constantes (GRID_SIZE, CAPACIDAD_VIAL, ...)
├── core/
│   ├── jardin.py                 # la grilla NxN, obstáculos, muestras, actores
│   └── rutas.py                  # BFS + orden de recolección (Misión 2)
├── misiones/
│   ├── mision1_girasol.py        # Fibonacci (ingenuo vs. memo) + espiral
│   ├── mision2_mochila.py        # Knapsack 0/1 con tabla DP
│   └── mision3_navegacion.py     # MDP + Iteración de Valor (Bellman)
├── ui/app.py                     # GUI Tkinter que integra las tres misiones
├── demo_consola.py               # corre las tres misiones por consola
└── docs/
    ├── documentacion_tecnica.md  # arquitectura, algoritmos y decisiones técnicas
    └── img/                      # diagrama de arquitectura y capturas
```

## Documentación

En [`docs/documentacion_tecnica.md`](docs/documentacion_tecnica.md) está la
documentación técnica: **diagrama de arquitectura**, las tablas DP y
recurrencias de cada misión con sus complejidades, el diseño de la GUI
(motor de animación con `after`, progresión de misiones) y las decisiones
técnicas relevantes.

## Experimentos sugeridos para estudiantes

- Cambiar `GRID_SIZE` en `config.py` (4–10) y ver cómo crece el número de
  iteraciones de la Iteración de Valor: el tamaño de la grilla es la *variable
  independiente* del MDP, igual que `n` lo es del girasol.
- Bajar `PROB_EXITO_MOVIMIENTO` (mundo más resbaladizo) y observar cómo sube el
  tiempo esperado de entrega y cambia la política.
- Modificar los volúmenes/valores del `CATALOGO` en `core/jardin.py` y ver cómo
  el Knapsack cambia su selección.

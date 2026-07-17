"""
Demostracion por consola del simulador BioBot.

Corre las tres misiones e imprime los resultados en texto. No necesita interfaz
grafica ni pantalla, asi que sirve para:
  - verificar que todo funciona, y
  - estudiar los algoritmos viendo sus "tablas DP" directamente.

Uso:
    python demo_consola.py
"""

import config
from core.jardin import Jardin, NOMBRE_ACCION, NORTE, SUR, ESTE, OESTE
from misiones import mision1_girasol as m1
from misiones import mision2_mochila as m2
from misiones import mision3_navegacion as m3


def separador(titulo):
    print("\n" + "=" * 70)
    print(titulo)
    print("=" * 70)


def demo_mision1():
    separador("MISION 1  -  Girasol: Fibonacci con y sin memoizacion")
    print("Comparamos las dos versiones para el mismo n. Fijate en la columna")
    print("'calculos': la memoizacion la convierte de exponencial en lineal.\n")

    print(f"{'n':>3} | {'calc. ingenuo':>14} | {'calc. memo':>11} | {'mismo F(n)?':>11}")
    print("-" * 50)
    for n in (10, 20, 30):
        r = m1.comparar_rendimiento(n)
        igual = "si" if r["ingenuo"]["valor"] == r["memoizado"]["valor"] else "NO"
        print(f"{n:>3} | {r['ingenuo']['calculos']:>14,} | "
              f"{r['memoizado']['calculos']:>11,} | {igual:>11}")

    # Detalle de tiempo y memoria para un n concreto.
    r = m1.comparar_rendimiento(30)
    print(f"\nDetalle para n=30 (F(30) = {r['memoizado']['valor']:,}):")
    for nombre in ("ingenuo", "memoizado"):
        d = r[nombre]
        print(f"  {nombre:>10}: tiempo={d['segundos']*1000:8.3f} ms | "
              f"calculos={d['calculos']:>10,} | memoria_pico={d['memoria_bytes']:>7,} bytes")

    print(f"\nLa espiral usaria {30} semillas colocadas con angulo aureo "
          f"{config.ANGULO_AUREO} grados.")
    print("(En la GUI se ve la animacion; aca solo mostramos las primeras 5 posiciones)")
    for i, (x, y) in enumerate(m1.posiciones_semillas(5)):
        print(f"  semilla {i}: ({x:6.2f}, {y:6.2f})")


def demo_mision2(jardin):
    separador("MISION 2  -  Mochila: que muestras caben en el vial (Knapsack 0/1)")

    # Generamos varias muestras a proposito, para que NO entren todas juntas y
    # el algoritmo tenga que elegir (que es la gracia del problema).
    muestras = jardin.generar_muestras(cantidad=12)
    print(f"Capacidad del vial: {config.CAPACIDAD_VIAL} unidades de volumen.")
    print("Muestras encontradas en el jardin:")
    volumen_total = 0
    for m in muestras:
        volumen_total += m.volumen
        print(f"  - {m.nombre:8} volumen={m.volumen:>3}  valor={m.valor:>3}")
    print(f"Volumen total si se llevara TODO: {volumen_total} "
          f"({'entra' if volumen_total <= config.CAPACIDAD_VIAL else 'NO entra'} en el vial)\n")

    valor, seleccion, tabla = m2.knapsack_01(muestras, config.CAPACIDAD_VIAL)
    print(f"Mejor valor cientifico alcanzable: {valor}")
    print("Muestras elegidas por el algoritmo:")
    volumen_usado = 0
    for m in seleccion:
        volumen_usado += m.volumen
        print(f"  + {m.nombre:8} volumen={m.volumen:>3}  valor={m.valor:>3}")
    print(f"Volumen usado: {volumen_usado} / {config.CAPACIDAD_VIAL}")
    assert volumen_usado <= config.CAPACIDAD_VIAL, "La seleccion excede la capacidad!"


def demo_mision3(jardin):
    separador("MISION 3  -  Navegacion: MDP + Iteracion de Valor")

    meta = jardin.pos_investigador
    V, politica, iteraciones = m3.value_iteration(jardin, meta)

    print(f"BioBot arranca en {jardin.pos_biobot}, el investigador esta en {meta}.")
    print(f"Mundo estocastico: cada movimiento sale bien con probabilidad "
          f"{config.PROB_EXITO_MOVIMIENTO}.")
    print(f"Iteracion de Valor convergio en {iteraciones} pasadas.\n")

    print(f"Tiempo esperado de entrega desde el inicio: "
          f"{V[jardin.pos_biobot]:.2f} pasos.\n")

    flechas = {NORTE: " ^ ", SUR: " v ", ESTE: " > ", OESTE: " < "}
    print("Politica optima (^v<> = a donde ir; I = investigador; # = obstaculo):")
    for f in range(jardin.n):
        fila = ""
        for c in range(jardin.n):
            if (f, c) == meta:
                fila += " I "
            elif jardin.es_obstaculo(f, c):
                fila += " # "
            else:
                fila += flechas[politica[(f, c)]]
        print("   " + fila)

    print("\nTabla de valores V (tiempo esperado hasta el investigador por celda):")
    for f in range(jardin.n):
        fila = ""
        for c in range(jardin.n):
            if jardin.es_obstaculo(f, c):
                fila += "   ##"
            else:
                fila += f"{V[(f, c)]:5.1f}"
        print("   " + fila)


def main():
    print("SIMULADOR BioBot  -  demostracion por consola")
    print(f"(grilla {config.GRID_SIZE}x{config.GRID_SIZE}, semilla {config.SEED})")

    jardin = Jardin()

    demo_mision1()
    demo_mision2(jardin)
    demo_mision3(jardin)

    separador("Fin de la demostracion")
    print("Las tres misiones son la MISMA idea de Programacion Dinamica:")
    print("  Mision 1: tabla memo[n]      -> Fibonacci")
    print("  Mision 2: tabla tabla[i][c]  -> Knapsack")
    print("  Mision 3: tabla V[celda]     -> Bellman / Iteracion de Valor")


if __name__ == "__main__":
    main()

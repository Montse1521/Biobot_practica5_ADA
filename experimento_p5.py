"""
=============================================================================
EXPERIMENTO - PRACTICA 5 - Pregunta 1
"Como escala la memoizacion conforme aumenta el numero de semillas?"
=============================================================================

QUE HACE ESTE ARCHIVO
---------------------
Corre el experimento completo y deja tres cosas listas para el articulo:
  1. figures/*.png        -> las 5 figuras
  2. tabla_latex.txt      -> la Tabla 1 ya escrita, para copiar y pegar
  3. datos_equipo.txt     -> los datos de tu computadora, para la Metodologia
  (ademas de resultados.json con las mediciones crudas)

COMO CORRERLO
-------------
  1. Copia este archivo DENTRO de la carpeta "biobot", junto a demo_consola.py.
  2. Abre una terminal en esa carpeta.
  3. Instala lo necesario (una sola vez):
         pip install matplotlib numpy
  4. Corre:
         python experimento_p5.py

Tarda alrededor de 1 minuto. La mayor parte de ese tiempo es la version SIN
memoizacion, que es justamente lo que el experimento quiere demostrar.
=============================================================================
"""

import json
import os
import platform
import statistics as st
import sys
import time
import tracemalloc

# Permite correr el script tanto desde la carpeta biobot como desde afuera.
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
sys.setrecursionlimit(10000)

try:
    from misiones import mision1_girasol as m1
except ImportError:
    print("ERROR: no encuentro el modulo 'misiones'.")
    print("Coloca este archivo DENTRO de la carpeta 'biobot',")
    print("junto a demo_consola.py, y vuelve a correrlo.")
    sys.exit(1)

# --- Valores de n a medir -----------------------------------------------
# La version ingenua solo hasta 32: en n=40 tardaria como un minuto ELLA SOLA.
N_INGENUO = [5, 10, 15, 20, 25, 30, 32]
N_MEMO = [5, 10, 15, 20, 25, 30, 32, 40, 50, 60, 70, 80, 90]


def medir(funcion, n, repeticiones):
    """Corre `funcion(n)` varias veces y mide tiempo, calculos y memoria."""
    tiempos, memoria = [], []
    calculos = 0
    for _ in range(repeticiones):
        contador = [0]
        tracemalloc.start()
        inicio = time.perf_counter()
        valor = funcion(n, contador=contador)
        segundos = time.perf_counter() - inicio
        _, pico = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        tiempos.append(segundos * 1000)   # a milisegundos
        memoria.append(pico)
        calculos = contador[0]            # es determinista: siempre igual
    return {
        "n": n,
        "valor": valor,
        "t_media": st.mean(tiempos),
        "t_desv": st.stdev(tiempos) if repeticiones > 1 else 0.0,
        "calculos": calculos,
        "memoria": max(memoria),
    }


def correr_experimento():
    datos = {"ingenuo": [], "memoizado": []}

    print("\n--- Version SIN memoizacion (la lenta; ten paciencia) ---")
    for n in N_INGENUO:
        reps = 5 if n <= 25 else 3
        r = medir(m1.fibonacci_ingenuo, n, reps)
        datos["ingenuo"].append(r)
        print(f"  n={n:>2}  {r['calculos']:>10,} calculos  {r['t_media']:>10.3f} ms")

    print("\n--- Version CON memoizacion ---")
    for n in N_MEMO:
        r = medir(m1.fibonacci_memo, n, 20)
        datos["memoizado"].append(r)
        print(f"  n={n:>2}  {r['calculos']:>10,} calculos  {r['t_media']:>10.3f} ms")

    return datos


def escribir_tabla_latex(datos, ruta):
    """Genera las filas de la Tabla 1 del articulo, listas para pegar."""
    ing = {r["n"]: r for r in datos["ingenuo"]}
    lineas = []
    for r in datos["memoizado"]:
        n = r["n"]
        if n in ing:
            i = ing[n]
            c_i = f"{i['calculos']:,}".replace(",", "\\,")
            t_i = f"{i['t_media']:,.3f}".replace(",", "\\,").replace(".", "{,}")
        else:
            c_i, t_i = "---", "---"
        t_m = f"{r['t_media']:.3f}".replace(".", "{,}")
        lineas.append(f"{n:>2} & {c_i} & {t_i} & {r['calculos']} & {t_m} \\\\")

    with open(ruta, "w") as f:
        f.write("% Filas para la Tabla 1 del articulo (pegar entre \\midrule y \\bottomrule)\n")
        f.write("\n".join(lineas) + "\n")
    print(f"  -> {ruta}")


def escribir_datos_equipo(ruta):
    """Datos de la computadora, para la seccion de Metodologia."""
    texto = (
        "Datos para la seccion 4.3 (Diseno experimental) del articulo:\n\n"
        f"  Sistema operativo : {platform.system()} {platform.release()}\n"
        f"  Maquina           : {platform.machine()}\n"
        f"  Procesador        : {platform.processor() or '(no reportado; revisalo a mano)'}\n"
        f"  Python            : {platform.python_version()}\n\n"
        "Si el procesador aparece vacio o poco claro, busca el modelo real asi:\n"
        "  Windows : Configuracion > Sistema > Acerca de\n"
        "  macOS   : Menu Apple > Acerca de esta Mac\n"
        "  Linux   : cat /proc/cpuinfo | grep 'model name' | head -1\n"
        "Y agrega la memoria RAM instalada.\n"
    )
    with open(ruta, "w") as f:
        f.write(texto)
    print(f"  -> {ruta}")
    print("\n" + texto)


def hacer_figuras(datos, carpeta):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np

    os.makedirs(carpeta, exist_ok=True)
    plt.rcParams.update({"font.size": 9, "figure.dpi": 200})
    ing, mem = datos["ingenuo"], datos["memoizado"]
    AZ, RO = "#1f4e9c", "#c0392b"

    # Fig 1: tiempo vs n (log)
    fig, ax = plt.subplots(figsize=(4.2, 3.0))
    ax.errorbar([r["n"] for r in ing], [r["t_media"] for r in ing],
                yerr=[r["t_desv"] for r in ing], marker="o", ms=4, color=RO,
                label="Sin memoización (ingenuo)")
    ax.errorbar([r["n"] for r in mem], [r["t_media"] for r in mem],
                yerr=[r["t_desv"] for r in mem], marker="s", ms=4, color=AZ,
                label="Con memoización")
    ax.set_yscale("log")
    ax.set_xlabel("n (número de semillas)")
    ax.set_ylabel("Tiempo (ms, escala log)")
    ax.grid(alpha=.3, which="both", ls=":")
    ax.legend(fontsize=7.5)
    fig.tight_layout(); fig.savefig(carpeta + "/fig1_tiempo.png"); plt.close(fig)

    # Fig 2: calculos vs n (log)
    fig, ax = plt.subplots(figsize=(4.2, 3.0))
    ax.plot([r["n"] for r in ing], [r["calculos"] for r in ing], "o-", ms=4, color=RO,
            label="Sin memoización  $\\approx 2F(n{+}1)-1$")
    ax.plot([r["n"] for r in mem], [r["calculos"] for r in mem], "s-", ms=4, color=AZ,
            label="Con memoización  $=2n-1$")
    ax.set_yscale("log")
    ax.set_xlabel("n (número de semillas)")
    ax.set_ylabel("Llamadas a la función (escala log)")
    ax.grid(alpha=.3, which="both", ls=":")
    ax.legend(fontsize=7.5)
    fig.tight_layout(); fig.savefig(carpeta + "/fig2_calculos.png"); plt.close(fig)

    # Fig 3: memo en escala lineal + recta ajustada
    xs = np.array([r["n"] for r in mem], float)
    ys = np.array([r["t_media"] for r in mem], float)
    a, b = np.polyfit(xs, ys, 1)
    r2 = 1 - np.sum((ys - (a * xs + b)) ** 2) / np.sum((ys - ys.mean()) ** 2)
    fig, ax = plt.subplots(figsize=(4.2, 3.0))
    ax.errorbar(xs, ys, yerr=[r["t_desv"] for r in mem], fmt="s", ms=4, color=AZ,
                label="Medición (20 repeticiones)")
    ax.plot(xs, a * xs + b, "--", color="gray", label=f"Recta ajustada ($R^2$={r2:.3f})")
    ax.set_xlabel("n (número de semillas)")
    ax.set_ylabel("Tiempo (ms)")
    ax.grid(alpha=.3, ls=":")
    ax.legend(fontsize=7.5)
    fig.tight_layout(); fig.savefig(carpeta + "/fig3_lineal.png"); plt.close(fig)

    # Fig 4: memoria
    fig, ax = plt.subplots(figsize=(4.2, 3.0))
    ax.plot([r["n"] for r in mem], [r["memoria"] / 1024 for r in mem], "s-", ms=4,
            color=AZ, label="Con memoización (tabla)")
    ax.plot([r["n"] for r in ing], [r["memoria"] / 1024 for r in ing], "o-", ms=4,
            color=RO, label="Sin memoización")
    ax.set_xlabel("n (número de semillas)")
    ax.set_ylabel("Memoria pico (KB)")
    ax.grid(alpha=.3, ls=":")
    ax.legend(fontsize=7.5)
    fig.tight_layout(); fig.savefig(carpeta + "/fig4_memoria.png"); plt.close(fig)

    # Fig 5: los girasoles
    fig, axes = plt.subplots(1, 3, figsize=(6.6, 2.4))
    for ax, n in zip(axes, (34, 144, 610)):
        p = m1.posiciones_semillas(n)
        ax.scatter([q[0] for q in p], [q[1] for q in p], c=range(n), cmap="autumn",
                   s=1200 / max(n, 40), edgecolors="saddlebrown", linewidths=.3)
        ax.set_aspect("equal"); ax.axis("off")
        ax.set_title(f"n = {n}", fontsize=9)
    fig.tight_layout(); fig.savefig(carpeta + "/fig5_girasol.png"); plt.close(fig)

    print(f"  -> {carpeta}/ (5 figuras)")
    return a, b, r2


if __name__ == "__main__":
    print("=" * 62)
    print("EXPERIMENTO PRACTICA 5 - escalamiento de la memoizacion")
    print("=" * 62)

    datos = correr_experimento()

    print("\n--- Generando archivos para el articulo ---")
    with open(os.path.join(AQUI, "resultados.json"), "w") as f:
        json.dump(datos, f, indent=2)
    print(f"  -> {os.path.join(AQUI, 'resultados.json')}")

    escribir_tabla_latex(datos, os.path.join(AQUI, "tabla_latex.txt"))
    escribir_datos_equipo(os.path.join(AQUI, "datos_equipo.txt"))

    try:
        a, b, r2 = hacer_figuras(datos, os.path.join(AQUI, "figures"))
        print("\n--- Numeros que van en el TEXTO del articulo ---")
        print(f"  Recta ajustada (seccion 5.3):  t = {a:.5f} n + {b:.5f}   R2 = {r2:.4f}")
        print(f"  Costo por semilla:             {a*1000:.1f} microsegundos")
        ing32 = [r for r in datos["ingenuo"] if r["n"] == 32][0]
        mem32 = [r for r in datos["memoizado"] if r["n"] == 32][0]
        print(f"  Razon de tiempos en n=32:      {ing32['t_media']/mem32['t_media']:,.0f} veces")
        print(f"  Razon de calculos en n=32:     {ing32['calculos']/mem32['calculos']:,.0f} veces")
        mem5 = [r for r in datos["memoizado"] if r["n"] == 5][0]
        ing5 = [r for r in datos["ingenuo"] if r["n"] == 5][0]
        print(f"  Memoria: {mem5['memoria']} bytes (n=5) -> "
              f"{datos['memoizado'][-1]['memoria']/1024:.1f} KB (n=90)")
        print(f"  n=5: ingenuo {ing5['t_media']:.4f} ms vs memo {mem5['t_media']:.4f} ms "
              f"({'el ingenuo gana' if ing5['t_media'] < mem5['t_media'] else 'gana el memo'})")
    except ImportError:
        print("\n  (Sin figuras: falta matplotlib. Corre:  pip install matplotlib numpy)")

    print("\nListo. Copia la carpeta 'figures' a tu proyecto de Overleaf,")
    print("pega las filas de tabla_latex.txt en la Tabla 1, y usa")
    print("datos_equipo.txt para llenar la seccion de Metodologia.")


import time
import statistics

import huffman
import huffman_cython


# Texto de prueba
texto_base = "ESTE ES UN EJEMPLO DEL ALGORITMO DE HUFFMAN "
texto = texto_base * 2000

REPETICIONES = 7


def medir_tiempo(funcion, repeticiones):
    tiempos = []

    # Calentamiento
    for _ in range(2):
        funcion()

    # Mediciones
    for _ in range(repeticiones):
        inicio = time.perf_counter()
        funcion()
        fin = time.perf_counter()

        tiempos.append(fin - inicio)

    return statistics.median(tiempos)


# Comprobar resultados antes de medir
bits_python, codigos_python = huffman.comprimir(texto)
bits_cython, codigos_cython = huffman_cython.comprimir(texto)

assert huffman.descomprimir(bits_python, codigos_python) == texto
assert huffman_cython.descomprimir(bits_cython, codigos_cython) == texto
assert len(bits_python) == len(bits_cython)

print("Las dos implementaciones producen resultados correctos.")
print("Caracteres procesados:", len(texto))
print("Bits comprimidos:", len(bits_python))


# Medir compresión
tiempo_comp_python = medir_tiempo(
    lambda: huffman.comprimir(texto),
    REPETICIONES
)

tiempo_comp_cython = medir_tiempo(
    lambda: huffman_cython.comprimir(texto),
    REPETICIONES
)


# Medir descompresión
tiempo_descomp_python = medir_tiempo(
    lambda: huffman.descomprimir(bits_python, codigos_python),
    REPETICIONES
)

tiempo_descomp_cython = medir_tiempo(
    lambda: huffman_cython.descomprimir(bits_cython, codigos_cython),
    REPETICIONES
)


# Calcular speedup
speedup_comp = tiempo_comp_python / tiempo_comp_cython
speedup_descomp = tiempo_descomp_python / tiempo_descomp_cython

print("\n========== RESULTADOS ==========")

print("\nCOMPRESION")
print(f"Python: {tiempo_comp_python:.6f} segundos")
print(f"Cython: {tiempo_comp_cython:.6f} segundos")
print(f"Speedup: {speedup_comp:.3f}x")

print("\nDESCOMPRESION")
print(f"Python: {tiempo_descomp_python:.6f} segundos")
print(f"Cython: {tiempo_descomp_cython:.6f} segundos")
print(f"Speedup: {speedup_descomp:.3f}x")

print("\n================================")

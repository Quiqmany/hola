
import ctypes
import random
import time

# ==========================================================
# Cargar biblioteca compartida
# ==========================================================

lib = ctypes.CDLL("./Tarea8.so")

# Declarar argumentos y retorno de la funcion C
lib.producto_punto.argtypes = [
    ctypes.POINTER(ctypes.c_float),
    ctypes.POINTER(ctypes.c_float),
    ctypes.c_int
]

lib.producto_punto.restype = ctypes.c_float


# ==========================================================
# Producto punto en Python puro
# ==========================================================

def producto_punto_python(A, B):
    total = 0.0

    for i in range(len(A)):
        total += A[i] * B[i]

    return total


# ==========================================================
# Generacion de vectores
# ==========================================================

N = 10_000_000

print(f"Generando vectores de {N:,} elementos...")

A = [random.random() for _ in range(N)]
B = [random.random() for _ in range(N)]


# ==========================================================
# Conversion a arreglos float para C
# ==========================================================

ArrayFloat = ctypes.c_float * N

A_c = ArrayFloat(*A)
B_c = ArrayFloat(*B)


# ==========================================================
# Producto punto usando C + AVX2 + FMA
# ==========================================================

print("\nCalculando producto punto con C + AVX2 + FMA...")

inicio = time.perf_counter()

resultado_C = lib.producto_punto(A_c, B_c, N)

tiempo_C = time.perf_counter() - inicio


# ==========================================================
# Producto punto usando Python puro
# ==========================================================

print("\nCalculando producto punto con Python puro...")

inicio = time.perf_counter()

resultado_python = producto_punto_python(A, B)

tiempo_python = time.perf_counter() - inicio


# ==========================================================
# Resultados
# ==========================================================

print("\n================ RESULTADOS ================")

print(f"Resultado C AVX2 + FMA : {resultado_C:.6f}")
print(f"Resultado Python       : {resultado_python:.6f}")

print(f"\nTiempo C AVX2 + FMA   : {tiempo_C:.6f} segundos")
print(f"Tiempo Python puro     : {tiempo_python:.6f} segundos")

if tiempo_C > 0:
    aceleracion = tiempo_python / tiempo_C

    print(f"\nSpeedup               : {aceleracion:.2f}x")

print("\n===========================================")


import ctypes
import random
import time


lib = ctypes.CDLL("./Tarea8.so")

lib.producto_punto.argtypes = [
    ctypes.POINTER(ctypes.c_float),
    ctypes.POINTER(ctypes.c_float),
    ctypes.c_int
]

lib.producto_punto.restype = ctypes.c_float



def producto_punto_python(A, B):
    total = 0.0

    for i in range(len(A)):
        total += A[i] * B[i]

    return total




N = 10_000_000

print(f"Generando vectores de {N:,} elementos...")

A = [random.random() for _ in range(N)]
B = [random.random() for _ in range(N)]




ArrayFloat = ctypes.c_float * N

A_c = ArrayFloat(*A)
B_c = ArrayFloat(*B)



print("\nCalculando producto punto con C + AVX2 + FMA...")

inicio = time.perf_counter()

resultado_C = lib.producto_punto(A_c, B_c, N)

tiempo_C = time.perf_counter() - inicio


print("\nCalculando producto punto con Python puro...")

inicio = time.perf_counter()

resultado_python = producto_punto_python(A, B)

tiempo_python = time.perf_counter() - inicio




print(f"Resultado C AVX2 + FMA : {resultado_C:.6f}")
print(f"Resultado Python       : {resultado_python:.6f}")

print(f"\nTiempo C AVX2 + FMA   : {tiempo_C:.6f} segundos")
print(f"Tiempo Python puro     : {tiempo_python:.6f} segundos")

if tiempo_C > 0:
    aceleracion = tiempo_python / tiempo_C

    print(f"\nSpeedup               : {aceleracion:.2f}x")


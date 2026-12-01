
#include <immintrin.h>
#include <stddef.h>

static float producto_punto(const float* A, const float* B, int N)
{
    __m256 suma = _mm256_setzero_ps();

    int i;

    // Procesar 8 elementos simultaneamente
    for (i = 0; i + 7 < N; i += 8)
    {
        __m256 a = _mm256_loadu_ps(&A[i]);
        __m256 b = _mm256_loadu_ps(&B[i]);

        suma = _mm256_fmadd_ps(a, b, suma);
    }

    // Extraer los 8 acumuladores SIMD
    float resultado[8];

    _mm256_storeu_ps(resultado, suma);

    // Reduccion horizontal
    float total = 0.0f;

    for (int j = 0; j < 8; j++)
    {
        total += resultado[j];
    }

    // Procesar elementos restantes
    for (; i < N; i++)
    {
        total += A[i] * B[i];
    }

    return total;
}

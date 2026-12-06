
import heapq
from collections import Counter


class Nodo:
    def __init__(self, caracter, frecuencia):
        self.caracter = caracter
        self.frecuencia = frecuencia
        self.izquierda = None
        self.derecha = None

    def __lt__(self, otro):
        return self.frecuencia < otro.frecuencia


def construir_arbol(texto):
    frecuencias = Counter(texto)

    if not frecuencias:
        return None

    cola = [
        Nodo(caracter, frecuencia)
        for caracter, frecuencia in frecuencias.items()
    ]

    heapq.heapify(cola)

    while len(cola) > 1:
        izquierda = heapq.heappop(cola)
        derecha = heapq.heappop(cola)

        padre = Nodo(
            None,
            izquierda.frecuencia + derecha.frecuencia
        )

        padre.izquierda = izquierda
        padre.derecha = derecha

        heapq.heappush(cola, padre)

    return cola[0]


def generar_codigos(raiz):
    codigos = {}

    def recorrer(nodo, codigo):
        if nodo is None:
            return

        if nodo.caracter is not None:
            codigos[nodo.caracter] = codigo or "0"
            return

        recorrer(nodo.izquierda, codigo + "0")
        recorrer(nodo.derecha, codigo + "1")

    recorrer(raiz, "")
    return codigos


def comprimir(texto):
    if not texto:
        return "", {}

    raiz = construir_arbol(texto)
    codigos = generar_codigos(raiz)

    bits = "".join(codigos[caracter] for caracter in texto)

    return bits, codigos


def descomprimir(bits, codigos):
    if not bits:
        return ""

    inversos = {codigo: caracter for caracter, codigo in codigos.items()}

    resultado = []
    codigo_actual = ""

    for bit in bits:
        codigo_actual += bit

        if codigo_actual in inversos:
            resultado.append(inversos[codigo_actual])
            codigo_actual = ""

    return "".join(resultado)


if __name__ == "__main__":
    texto = "ESTE ES UN EJEMPLO DEL ALGORITMO DE HUFFMAN"

    bits, codigos = comprimir(texto)
    recuperado = descomprimir(bits, codigos)

    print("Texto original:", texto)
    print("Codigos Huffman:", codigos)
    print("Longitud original:", len(texto) * 8, "bits")
    print("Longitud comprimida:", len(bits), "bits")
    print("Texto recuperado:", recuperado)
    print("¿Compresión correcta?:", texto == recuperado)

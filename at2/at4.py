import random
import time
import sys

sys.setrecursionlimit(100000)


def particionar(arr, low, high):
    pivo = arr[high]
    i = low - 1

    for j in range(low, high):
        if arr[j] <= pivo:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


def quicksort_puro(arr, low, high):
    if low < high:
        pi = particionar(arr, low, high)
        quicksort_puro(arr, low, pi - 1)
        quicksort_puro(arr, pi + 1, high)


def insertion_sort_parcial(arr, low, high):
    for i in range(low + 1, high + 1):
        chave = arr[i]
        j = i - 1

        while j >= low and arr[j] > chave:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = chave


def quicksort_hibrido(arr, low, high):
    if low < high:
        if high - low + 1 <= 10:
            insertion_sort_parcial(arr, low, high)
        else:
            pi = particionar(arr, low, high)
            quicksort_hibrido(arr, low, pi - 1)
            quicksort_hibrido(arr, pi + 1, high)


def medir_tempo(vetor_original, funcao, nome):
    arr = vetor_original.copy()

    inicio = time.perf_counter()
    funcao(arr, 0, len(arr) - 1)
    fim = time.perf_counter()

    print(f"{nome}: {fim - inicio:.6f} segundos")


vetor = [random.randint(1, 100000) for _ in range(50000)]

print("=== Comparação: Quicksort Puro vs Quicksort Híbrido ===\n")

medir_tempo(vetor, quicksort_puro, "Quicksort puro")
medir_tempo(vetor, quicksort_hibrido, "Quicksort híbrido (com Insertion Sort)")
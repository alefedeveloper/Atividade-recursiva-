import random
import time
import sys

sys.setrecursionlimit(20000)



def partition_first(arr, low, high):
    pivot = arr[low]
    arr[low], arr[high] = arr[high], arr[low]

    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


def partition_random(arr, low, high):
    pivot_index = random.randint(low, high)
    arr[pivot_index], arr[high] = arr[high], arr[pivot_index]

    pivot = arr[high]
    i = low - 1

    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


def median_of_three_index(arr, low, high):
    mid = (low + high) // 2

    trio = [
        (arr[low], low),
        (arr[mid], mid),
        (arr[high], high)
    ]

    trio.sort(key=lambda x: x[0])
    return trio[1][1]


def partition_median_three(arr, low, high):
    pivot_index = median_of_three_index(arr, low, high)
    arr[pivot_index], arr[high] = arr[high], arr[pivot_index]

    pivot = arr[high]
    i = low - 1

    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


def quicksort(arr, low, high, partition_func):
    if low < high:
        pi = partition_func(arr, low, high)
        quicksort(arr, low, pi - 1, partition_func)
        quicksort(arr, pi + 1, high, partition_func)


def medir_tempo(vetor_original, partition_func, nome):
    arr = vetor_original.copy()

    inicio = time.perf_counter()
    quicksort(arr, 0, len(arr) - 1, partition_func)
    fim = time.perf_counter()

    print(f"{nome}: {fim - inicio:.6f} segundos")


vetor = list(range(10000, 0, -1))

print("=== Guerra dos Pivôs: Quicksort ===")
print("Vetor de teste: 10.000 números em ordem decrescente\n")

medir_tempo(vetor, partition_first, "1. Pivô = Primeiro elemento")
medir_tempo(vetor, partition_random, "2. Pivô = Elemento aleatório")
medir_tempo(vetor, partition_median_three, "3. Pivô = Mediana de três")
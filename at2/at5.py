import random


def particionar(arr, low, high):
    pivo = arr[high]
    i = low - 1

    for j in range(low, high):
        if arr[j] <= pivo:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


def quicksort_iterativo(arr):
    pilha = []

    pilha.append((0, len(arr) - 1))

    while pilha:
        low, high = pilha.pop()

        if low < high:
            pi = particionar(arr, low, high)

            if pi - 1 > low:
                pilha.append((low, pi - 1))

            if pi + 1 < high:
                pilha.append((pi + 1, high))


vetor = [random.randint(1, 100) for _ in range(20)]

print("Vetor original:")
print(vetor)

quicksort_iterativo(vetor)

print("\nVetor ordenado:")
print(vetor)
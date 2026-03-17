import random

def particionar(vetor, inicio, fim):
    pivo = vetor[fim]
    i = inicio - 1

    for j in range(inicio, fim):
        if vetor[j] <= pivo:
            i += 1
            vetor[i], vetor[j] = vetor[j], vetor[i]

    vetor[i + 1], vetor[fim] = vetor[fim], vetor[i + 1]

    print(f"\nParticionando do índice {inicio} até {fim}")
    print(f"Pivô usado: {pivo}")
    print(f"Posição final do pivô: {i + 1}")
    print(f"Estado atual do vetor: {vetor}")

    return i + 1

def quicksort(vetor, inicio, fim):
    if inicio < fim:
        posicao_pivo = particionar(vetor, inicio, fim)
        quicksort(vetor, inicio, posicao_pivo - 1)
        quicksort(vetor, posicao_pivo + 1, fim)

# Criando vetor aleatório com 10 números inteiros
vetor = [random.randint(1, 100) for _ in range(10)]

print("Vetor inicial:", vetor)

quicksort(vetor, 0, len(vetor) - 1)

print("\nVetor final ordenado:", vetor)
def pesquisa_binaria(lista, alvo, baixo, alto):
    
    if baixo > alto:
        return -1

    meio = (baixo + alto) // 2

    
    if lista[meio] == alvo:
        return meio

  
    elif alvo < lista[meio]:
        return pesquisa_binaria(lista, alvo, baixo, meio - 1)
    else:
        return pesquisa_binaria(lista, alvo, meio + 1, alto) 


numeros = [10, 20, 30, 40, 50, 60]
indice = pesquisa_binaria(numeros, 40, 0, len(numeros) - 1)
print(f"O item 40 está no índice: {indice}") 

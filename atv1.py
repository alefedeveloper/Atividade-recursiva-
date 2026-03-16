def soma_array(vetor):
    if len(vetor) == 0 :
        return 0
    elif len(vetor) ==1 :
        return vetor[0]
    else :
        soma = 0 
        for numero in vetor:
            soma += numero
        return soma


print(soma_array([]))
print(soma_array([5]))
print(soma_array([2,4,6]))
def achar_maximo(lista):

    if len(lista) == 1:
        return lista[0]
    
    
    maior_do_resto = achar_maximo(lista[1:])
    
    return lista[0] if lista[0] > maior_do_resto else maior_do_resto


numeros = [10, 5, 87, 32, 21]
print(f"O maior valor é: {achar_maximo(numeros)}") 

def contar_itens(lista):
    
    if not lista:
        return 0
    
    return 1 + contar_itens(lista[1:])

minha_lista = [10, 20, 30, 40, 50]
print(f"Total de itens: {contar_itens(minha_lista)}") 

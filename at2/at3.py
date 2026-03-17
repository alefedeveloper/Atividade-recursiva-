class Funcionario:
    def __init__(self, nome, salario, idade):
        self.nome = nome
        self.salario = salario
        self.idade = idade

    def __str__(self):
        return f"Nome: {self.nome}, Salário: R${self.salario:.2f}, Idade: {self.idade}"


def comparar_funcionarios(a, b):
    if a.salario > b.salario:
        return -1
    elif a.salario < b.salario:
        return 1
    else:
        if a.nome < b.nome:
            return -1
        elif a.nome > b.nome:
            return 1
        else:
            return 0


def particionar(arr, low, high, comparador):
    pivo = arr[high]
    i = low - 1

    for j in range(low, high):
        if comparador(arr[j], pivo) <= 0:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


def quicksort(arr, low, high, comparador):
    if low < high:
        pi = particionar(arr, low, high, comparador)
        quicksort(arr, low, pi - 1, comparador)
        quicksort(arr, pi + 1, high, comparador)


funcionarios = [
    Funcionario("Carlos", 3500.00, 28),
    Funcionario("Ana", 5000.00, 32),
    Funcionario("Bruno", 4200.00, 25),
    Funcionario("Daniela", 5000.00, 29),
    Funcionario("Eduardo", 2800.00, 40),
    Funcionario("Fernanda", 4200.00, 27),
    Funcionario("Gabriel", 6100.00, 35),
    Funcionario("Helena", 3900.00, 30),
    Funcionario("Igor", 3500.00, 24),
    Funcionario("Juliana", 4700.00, 31),
    Funcionario("Lucas", 6100.00, 26),
    Funcionario("Mariana", 5000.00, 33),
    Funcionario("Nicolas", 2800.00, 22),
    Funcionario("Patricia", 4700.00, 36),
    Funcionario("Rafael", 3900.00, 29)
]

print("Lista original:\n")
for f in funcionarios:
    print(f)

quicksort(funcionarios, 0, len(funcionarios) - 1, comparar_funcionarios)

print("\nLista ordenada:\n")
for f in funcionarios:
    print(f)
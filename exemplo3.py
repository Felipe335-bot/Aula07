lista_numeros = []

for n in range(5):
    num = input('informe o numero: ')
    lista_numeros.append(num)

print(lista_numeros[0])

lista_numeros [0] = 22    # trasforma o indice 0 em 22
lista_numeros.pop()       # Deleta o ultimo digitado
lista_numeros.remove(30)  # deletando pelo valor
del lista_numeros[0]      # deleta o primeiro item


print(lista_numeros)
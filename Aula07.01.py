lista = [1, "Bolo", [1, 2, 3]]
#Pra obter o 1º item da lista 2, dentro da lista total:
print(lista[2][0])
#Extend a Lista 2 na Lista
lista.extend(lista[2])
print(lista)
#Extend a Lista 2 na Lista e Pop no 2º item
lista.extend(lista.pop(2))
print(lista)
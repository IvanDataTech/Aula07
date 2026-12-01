#É possível colocar uma lista, tupla ou qualquer variável composta dentro de uma lista, indicado pelo símbolo [] pra lista, () pra tupla, etc...
#Primeiro, é preciso chamar a posição de variável dentro da Lista e, então, fazer a chamada de posição do item na variável, neste exemplo:
lista = [1, "Bolo", [1, 2, 3]]

#1º chamou a posição da Tupla[2], depois chamou o item na posição 1 dentro dela [1] 
print(lista[2][1])

#O .pop() neste caso vai tirar a Tupla dentro da Lista e colocar cada item nela separadamente de volta à Lista:
lista.extend(lista.pop(2))
print(lista)
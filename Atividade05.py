lista = ["camarão", [25,43,33], "meu cérebro", 10, (55,12,15)]
#Printar o item na posição 2 do item da posição 1 na lista
#Fazer o cálculo do item na posição 0 do item na posição 4 na lista menos "-" o item na posição 1 do item na posição 1 na lista
#Desafio: pegar o item na posição 1 e tranformá-lo numa variável Tupla
lista = ["camarão", [25,43,33], "meu cérebro", 10, (55,12,15)]
#Printar o item na posição 2 do item da posição 1 na lista: lista [posição 1 na lista] e [posição 2 dentro do item]
print(lista[1][2])

#Fazer o cálculo do item na posição 0 do item na posição 4 na lista: lista [posição 4 na lista] e [posição 0 dentro do item]
print(lista[4][0])

#Fazer o cálculo do item na posição 0 do item na posição 4 na lista menos "-" o item na posição 1 do item na posição 1 na lista
print(lista[4][0] - lista[1][1])

#Desafio: pegar o item na posição 1 e tranformá-lo numa variável Tupla
tupla = tuple(lista[1])
print(tupla)
#É possível utilizar o Casting Tuple (valor), pra converter um valor pra uma tupla, 
#e para qualquer outra variável composta, utilizando o nome dela (list para lista, tuple para tupla, etc...)
tupla = tuple(lista[1])
print(type(tupla))
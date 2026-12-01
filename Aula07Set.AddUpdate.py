Set = {1, 2, 3}
#Add(Elemento) adiciona o elemento ao Set, caso ele não exista.
Set.add(4)
print(Set)
#Add, como o valor (Elemento 1) já existe dentro do Set, o .add() NÃO vai adicionar novamente, o código permanece o mesmo.
Set.add(1)
print(Set)
#Update
lista = [8,9,10]
Set.update([5,6,7], lista)
print(Set)
#Update(valores, tupla), pra adicionar todos os valores de uma vez ao set
tupla = (11,12,13)
Set.update([tupla], lista)
print(Set)
#Listas não podem ser adicionadas como uma lista, mas somente seus valores, 
#Enquanto as tuplas podem ser adicionadas como tupla inteira, ao Set
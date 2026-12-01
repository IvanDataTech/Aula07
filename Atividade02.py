lista = ["SENAC", 15, 5.55, 20 - 12]
print(lista[0])
print(lista[2] * lista [1])
resultado = lista[2] * lista [1]
print (resultado - lista [3])
for i in lista [0]:
    print(i)

#Append serve pra adicionar um elemento ao FINAL da lista:
lista.append("Final")
print(lista)

#Insert serve pra inserir
lista.insert(3, 25)
print(lista)

#Extend serve pra extender 
lista2 = ["Novo começo", "Meio", "Fim"]
lista.extend(lista2)
print(lista)
#Métodos de Adição
frutas = ["Maçã", "Banana", "Laranja", 10, 5.5]
print(frutas)

print(frutas[1:5])
#Append(item) adiciona o item ao FINAL da lista
frutas.append("Morango")
print(frutas)
#Insert(posição, item) adiciona o item na POSIÇÃO INDICADA:
frutas.insert(4, 42)
print(frutas)
#Extend(lista) adiciona TODOS OS ITENS de uma lista oa FINAL da outra:
legumes = ["Beterraba", "Cenoura", "Quiabo", 33, 4/3]
frutas.extend(legumes)
print(frutas)

#Métodos de Remoção
#Remove(Valor), busca e remove a 1ª ocorrência do valor exato:
frutas.remove("Laranja")
print(frutas)
#Pop(Posição) remove o item na posição indicada e RETORNA O VALOR, pra reaproveitar:
frutas.pop(1)
print(frutas)
#Del lista(posição) remove o item na posição indicada e NÃO RETORNA nenhum valor
del frutas[0]
print(frutas)
#Clear() exclui TODOS os iens da lista e retorna ela vazia:
frutas.clear()
print(frutas)
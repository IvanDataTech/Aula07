#Conceitos de Listas em Python:
#Indexação Positiva (da esquerda pra direita), iniciando em 0; 
#Indexação Negativa (da direita pra esquerda), iniciando em -1 (útil pra pegar o último item sem saber o tamanho da lista);
#Fatiamento(Slicing), pra extrair subconjuntos da lista
#Exemplo de Lista em Python, pra trabalhar com um item na lista, por meio da posição:
Frutas = ["Maçã", "Banana", "Laranja", 10, 5.5]
print(Frutas[0])
print(Frutas[1])
print(Frutas[2])
print(Frutas[3])
print(Frutas[4])

#Exemplo de Lista com a soma entre itens da listas:
Frutas = ["Maçã", "Banana", "Laranja", 10, 5.5]
#Variável[Posição] + Variável[Posição]
print(Frutas[3] + Frutas[4])

#Exemplo de Lista com um Fatiamento(Slicing):
Frutas = ["Maçã", "Banana", "Laranja", 10, 5.5]
print(Frutas[1:4])
#Ateção, porque este método sempre trará os itens da posição inicial até UM ITEM ANTES da posição final

#Exemplo de Lista com um Fatiamento(Slicing), pra chegar na última posição, soma 1 no último:
Frutas = ["Maçã", "Banana", "Laranja", 10, 5.5]
print(Frutas[1:5])
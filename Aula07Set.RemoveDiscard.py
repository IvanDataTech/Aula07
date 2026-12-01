Set = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, (11, 12, 13)}
#Remove(Elemento) remove o elemento do Set:
Set.remove(2)
print(Set)

#Caso o elemento não exista no Set, ocorrerá o ERRO:
#"Set.remove(20)"

#Discard(Elemento) discarta o elemento do Set:
Set.discard(3)
print(Set)

#Caso o elemento não exista no Set, ele NÃO gera mensagem de erro e continua o código:
Set.discard(20)
print(Set)
#Como remover as duplicatas SEM alterá-la, na lista, via um comando?
cidades = ["Rio de Janeiro", "Niterói", "São Paulo", "Rio de Janeiro", 
           "Niterói", "Belo Horizonte", "São Paulo", "Rio de Janeiro"]

#Lista sem preservar a ordem, usando o SET:
lista_cidades = set(cidades)
print(lista_cidades)
#Neste caso, converte pra SET e remove as duplicatas, depois converte de volta pra Lista
lista_cidades = list(set(cidades))
print(lista_cidades)

#Lista com a ordem preservada, usando o DICT (Dicionário):
lista_cidades = list(dict.fromkeys(cidades))
print(lista_cidades)
#Sem o comando List, o DICT responde as Chaves/Keys com "nenhum" Valor:
lista_cidades = dict.fromkeys(cidades)
print(lista_cidades)
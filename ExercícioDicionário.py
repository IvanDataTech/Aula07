#Crie um Dicionário chamado Produto com as chaves abaixo e depois-
#mostre cada informação acessando pela chave:
#"nome - "Notebook"
#"preço" - 3500.00
#"estoque" - 12
#Então troque:
#"Nome" - "Desktop"
#"preço" - "1000000000.00"
#E adicione a chave:
#"Disponível" - True

produto = {"nome": "notebook", "preço": 3500.00, "estoque": 12}
print(produto["nome"])
print(produto["preço"])
print(produto["estoque"])

produto["nome"] = "Desktop"
produto["preço"] = 100000000.00
produto["disponível"] = True

print(produto["nome"])
print(produto["preço"])
print(produto["estoque"])
print(produto["disponível"])
#O que diferencia o Set de um Dicionário é o tratamento dos valores
#Se o valor vier como (<chave/key>:<valor>) a variável é DICIONÁRIO
#Caso não venha declarada desse modo, então é uma variável SET
Dicionário = {"nome":"Ivan", "idade": 29}
print(Dicionário)

#Para chamar o valor de um Dicionário, temos que chamar a CHAVE/KEY do mesmo:
print(Dicionário["nome"])

#Para chamar o valor de um Dicionário, temos que chamar a VALOR do mesmo:
print(Dicionário["idade"])

#Para adicionar uma CHAVE/KEY nova com um valor, é preciso chamar o Dicionário com
#o nome da chave que queremos criar e declaramos o seu valor:
#Se a chave NÃO EXISTIR, ela é automaticamente criada no Dicionário:
print(Dicionário)
Dicionário["cidade"] = "Rio de Janeiro"
print(Dicionário)

# .keys retornará somente as CHAVES/KEYS do dicionário:
Dicionário = {"nome":"Ivan", "idade": 29}
print(Dicionário.keys())

# .values() retornará somente os VALORES do Dicionário
Dicionário = {"nome":"Ivan", "idade": 29}
print(Dicionário.values())

# .items() retornará ambos Chave/Keys e Valor como PARES:
Dicionário = {"nome":"Ivan", "idade": 29}
print(Dicionário.items())

#Comando .update({<chave>: <valor>, <chave>: <valor>}) é utilizado para adicionar 
#várias chaves e valores de uma vez
Dicionário.update({"Telefone": 21999999999, "Email": "ivan.meyer@aluno.senac.rio"})
print(Dicionário)

#Comando .setdefault("chave/key", valor), retorna a chave específica, caso a chave/key
#não exista, ela será criada automaticamente com o valor indicado:
print(Dicionário.setdefault("nota", 0))

#A variável NovoDicionário, como exemplo, criará com os valores da variável Dicionário
#(o Dicionário em si) e TAMBÉM com a chave extra colocada depois do símbolo "|"
NovoDicionário = Dicionário | {"Time Favorito": "Manchester United"}
print(NovoDicionário)

#Comando .pop(chave/key) remove a CHAVE/KEY e seu VALOR com retorno, pro VALOR reutilizado
print(Dicionário.pop("Email"))
#O comando .pop("chave/key", valor) removerá a chave/key e o seu valor, caso a chave
#NÃO EXISTA, ele retornará o VALOR INDICADO no comando, ao invés de retornar nada:
print(Dicionário.pop("Aprovado", "Não encontrado"))

#O comando .popitem() removerá a ÚLTIMA CHAVE/KEY e o seu VALOR, adicionados do Dicionário, 
#retornando AMBOS a chave/key e o seu valor:
print(Dicionário.popitem())

print(Dicionário)
Dicionário["cidade"] = "Rio de Janeiro"
print(Dicionário)
#O comando del <variárvel Dicionário>[<Chave/Key] removerá a chave/key e o seu valor do
#Dicionário e não retornará nenhum valor
del Dicionário["cidade"]
print(Dicionário)
del Dicionário["idade"]
print(Dicionário)
del Dicionário["nome"]
print(Dicionário)

#O comando .clear() excluirá TUDO do Dicionário e o retornará como VAZIO
Dicionário.clear()
print(Dicionário)
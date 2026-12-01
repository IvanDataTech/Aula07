#O que diferencia o Set de um Dicionário é o tratamento dos valores
#Se o valor vier como (<chave/key>:<valor>) a variável é Dicionário
#Caso não venha declarada desse modo, então é uma variável Set
Dicionário = {"nome":"Ivan", "idade": 29}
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
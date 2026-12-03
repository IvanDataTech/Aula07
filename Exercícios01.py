#Como verificar se cada email, em tentativas, está em cadastrados?
#Se for um email novo, cadastre o mesmo na variável cadastrados:
cadastrados = {"ana@email.com", "joão@email.com", "maria@email.com"}
tentativas = {"joão@email.com", "pedro@email.com", "ana@email.com", "lucas@email.com"}

for i in tentativas:
    if i in cadastrados:
        print(f"O e-mail {i} já está cadastrado")
    else:
        cadastrados.add(i)
        print(f"O e-mail {i} foi cadastrado")

print(cadastrados)
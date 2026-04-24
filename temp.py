while True:
    user = input('Digite o user: ')
    senha = input('Digite a senha: ')
    
    if user == 'admin' and senha == '12345':
        print('Acesso liberado')
        break
    else:
        print('Acesso negado')
########################################################

for i in range(3):
    user = input('Digite o user: ')
    senha = input('Digite a senha: ')
    
    if user == 'admin' and senha == '12345':
        print('Acesso liberado')
        break
    else:
        print('Acesso negado')
        
else:
    print('Numero de tentativas esgotado')
#########################################################
lista_nome = []
lista_carro = []
 
while True:
    nome = input("Digite o seu nome: ")
    carro = input("Digite o modelo do seu carro: ")
    lista_nome.append(nome)
    lista_carro.append(carro)
 
    if nome == 'sair' and carro == 'sair':
        break
    else:
        print(lista_nome)
        print(lista_carro)
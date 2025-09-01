# Crie um programa para gerenciar um estoque de produtos. 
# 1.

# Utilize um dicionário para armazenar produtos. Cada produto será uma chave no dicionário, 
produtos = {}

# Ao selecionar "adicionar produto", o programa deve pedir o nome do produto, a quantidade e o preço.
def adicionarProduto():
    nomeProduto = str(input("Digite o nome do produto: "))
    quantidadeProduto = int(input("Digite a quantidade do produto: "))
    precoProduto = float(input("Digite o preço do produto: "))
    # O valor é outro dicionário contendo duas chaves: "quantidade" (quantos produtos) e "preço" (preço do produto).
    # Adicione o produto ao dicionário com a quantidade e preço informados.
    produtos[nomeProduto] = {
    "Quantidade": quantidadeProduto,
    "Preço": precoProduto
}
# 2.

# Ao selecionar "listar produtos", exiba todos os produtos no formato: Nome do produto: Quantidade disponível - Preço
def listarProduto():
    for i in sorted(produtos.items()):
        print(i)


# 3.

# Para "remover produto", peça o nome do produto a ser removido. Verifique se o produto existe no dicionário antes de removê-lo. 
def removerProduto():
    nomeProduto = str(input("Digite o nome do produto que quer remover: "))
# Caso o produto não exista, exiba uma mensagem de erro.
    if nomeProduto not in produtos:
        print("Esse produto não existe. ")
    else:
        produtos.pop(nomeProduto)
        print(f"{nomeProduto} removido com sucesso!")

# 4.

# Ao selecionar "atualizar quantidade de produto", peça o nome do produto e a nova quantidade.
def atualizarQProduto():
    nomeProduto = str(input("Digite o nome do produto: "))
    quantidadeProduto = int(input("Digite a quantidade do produto para atualizar: "))
    # Se o produto existir, a quantidade deve ser atualizada. Se não, exiba uma mensagem de erro.
    if nomeProduto not in produtos:
        print("Esse produto não existe. ")
    else:
        produtos[nomeProduto]["Quantidade"] = quantidadeProduto
        print(f"Quantidade de {nomeProduto} atualizada para: {quantidadeProduto}. ")
       
def menu():
    # O programa deve rodar em um loop até que o usuário escolha a opção de sair.
    while True:
        print(
            "\n 1. Adicionar produto"
            "\n 2. Listar produtos"
            "\n 3. Remover produto"
            "\n 4. Atualizar quantidade de produto"      
            "\n 5. Sair"
            )
        escolha = input("\nDigite o número para a opção desejada: ")
        if escolha == "1":
            adicionarProduto()
        elif escolha == "2":
            listarProduto()
        elif escolha == "3":
            removerProduto()
        elif escolha == "4":
            atualizarQProduto()
        elif escolha == "5":
            print("Saindo...")
            break
        else:
            print("Inválido. Tente Novamente.")

print("Bem vindo!")
menu()

# Os livros são armazenados em um dicionário onde a chave será o título do livro e o valor será outro dicionário com duas informações:
# a quantidade de exemplares disponíveis e o nome do autor. 
livros = {}

# O histórico de empréstimos deve ser armazenado em uma lista, cada entrada consiste no título do livro e a quantidade de exemplares emprestados. 
emprestimos = []

# Função que exibe o menu conforme solicitado
# O programa deve exibir o seguinte menu:  
# Adicionar livro, listar livros, remover livro, 
# Atualizar quantidade de livros, registrar empréstimo, exibir histórico de empréstimos e sair.
def exibir_menu():
    return (
        "\n1 - Adicionar livro"
        "\n2 - Listar livros"
        "\n3 - Remover livro"
        "\n4 - Atualizar quantidade de livros"
        "\n5 - Registrar empréstimo"
        "\n6 - Exibir histórico de empréstimos"
        "\n7 - Sair"
    )

# Função que adiciona os livros ao dicionário
# Quando o usuário escolher a opção de adicionar um livro, o programa deverá pedir o título do livro, o nome do autor e a quantidade de exemplares. 
def adicionar_livro(titulo, nome_autor, qtd_exemplares):
# Esses dados devem ser armazenados no dicionário.
    livros[titulo] = {
    "Nome do autor": nome_autor,
    "Quantidade de exemplares": qtd_exemplares
}
    return qtd_exemplares

# Função que lista os livros da biblioteca 
# Listar livros, deve exibir todos os livros cadastrados no formato: 
# título do livro - autor - quantidade disponível. Os livros devem ser ordenados alfabeticamente por título.
def listar_livros():
    if not livros:
        print("Nada registrado")
    else:
        for titulo in sorted(livros.keys()):
            autor = livros[titulo]["Nome do autor"]
            quantidade = livros[titulo]["Quantidade de exemplares"]
            print(f"Título do livro - '{titulo}'")
            print(f"Autor - '{autor}'")
            print(f"Quantidade disponível - '{quantidade}'\n")

# Função que remove os livros do dicionário
# Remover um livro deve pedir o título do livro a ser removido e, caso ele exista, o livro será removido do dicionário. 
def remover_livros(titulo):
# Se o livro não existir, o programa exibirá uma mensagem de erro.
    if titulo not in livros:
        print("Esse livro não está na lista.")
    else:
        livros.pop(titulo)
        print(f"Livro '{titulo}' removido com sucesso!")

# Função que atualiza a quantidade de exemplares do livro no dicionário
# Para atualizar a quantidade de livros, o programa pedirá o título do livro e a nova quantidade de exemplares. 
def atualizar_quantidade(titulo, qtd_exemplares):
# Se o livro existir, a quantidade será atualizada. Caso contrário, será exibida uma mensagem de erro.
    if titulo not in livros:
        print("Erro: Livro não encontrado. Certifique-se que escreveu o nome corretamente.")
    else:
        livros[titulo]["Quantidade de exemplares"] = qtd_exemplares
        print(f"Quantidade de {titulo} atualizada para: {qtd_exemplares}. ")
        return qtd_exemplares

# Registrar um empréstimo, o programa pedirá o título do livro e a quantidade de exemplares a ser emprestada.
def registrar_emprestimo(titulo, emprestar_exemplares, qtd_exemplares):
        if qtd_exemplares < emprestar_exemplares:
            # Se não houver exemplares suficientes, o programa exibirá uma mensagem de erro.
            print("Erro: Não há exemplares suficientes.")
        else:
            #  Se houver exemplares suficientes, a quantidade do livro será atualizada e o empréstimo será registrado. 
            livros[titulo]["Quantidade de exemplares" ] -= emprestar_exemplares 
            emprestimos.append({"Título": titulo, "Quantidade de empréstimos": emprestar_exemplares})
            print(f"Empréstimo de {emprestar_exemplares} exemplar(es) do livro '{titulo}' realizado com sucesso!")

def historico_emprestimo():
    # Quando o usuário escolher exibir o histórico de empréstimos, o programa deve mostrar todas as entradas feitas.
    print(emprestimos)

# Função principal que roda indefinidamente esperando a escolha do usuário.
def main():
    while True:
        try:
            print(exibir_menu())
            opcao = int(input("Digite o número que corresponde a opção desejada: "))
        except ValueError:
            print("Por favor, digite o valor válido.") 
            return
        if opcao == 1:
            try:
                titulo = str(input("Por favor, digite o título do livro: "))
                nome_autor = str(input("Por favor, digite o nome do autor: "))
                qtd_exemplares = int(input("Por favor, digite a quantidade de exemplares: "))
            except ValueError:
                print("Por favor, digite o valor válido.")
                return
            adicionar_livro(titulo, nome_autor, qtd_exemplares)
        elif opcao == 2:
            listar_livros()
        elif opcao == 3:
            titulo = str(input("Por favor, digite o título do livro que quer remover: "))
            remover_livros(titulo)
        elif opcao == 4:
            titulo = str(input("Digite o título do livro: "))
            qtd_exemplares = input("Digite a nova quantidade de exemplares: ")
            atualizar_quantidade(titulo, qtd_exemplares)
        elif opcao == 5:
            titulo = str(input("Digite o título do livro: "))
            emprestar_exemplares = int(input("Digite a quantidade de exemplares que quer emprestar: "))
            registrar_emprestimo(titulo, emprestar_exemplares, qtd_exemplares)
        elif opcao == 6:
            historico_emprestimo()
        else:
            print("Saindo...")
            break

if __name__ == '__main__':
    main()

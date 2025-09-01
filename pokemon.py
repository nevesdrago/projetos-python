# Dicionário global que armazena a info dos Pokémons
dicionario_pokemon = {}
# O histórico de capturas deve ser armazenado em uma lista, cada entrada consiste no nome do Pokémon e a quantidade de vezes que foi capturado.
historico = []
# 1:
# Adicionar Pokémon:
def adicionar_pokemon():
# O programa deve pedir o nome do Pokémon, o tipo (como "Fogo", "Água", etc.), e o nível (1 a 100).
    try:
        nome = str(input("Digite o nome do Pokémon que quer adicionar:"))
        tipo = str(input("Digite o tipo do Pokémon que quer adicionar:"))
        nivel = int(input("Digite o nível do Pokémon que quer adicionar(0 a 100):"))
        if nivel > 100 or nivel < 1:
            print("Digite um valor entre 0 e 100.")
            return
    except ValueError:
        print("Valor inválido.")
        return
    # Essas informações devem ser armazenadas no dicionário.
    dicionario_pokemon[nome] = {
        "Tipo": tipo,
        "Nível": nivel,
        "Capturas": 0
    }
    print(f"Pokémon {nome} adicionado com sucesso!")

# 2:
# Listar Pokémon:
def listar_pokemon():
    if not dicionario_pokemon:
        print("Nada registrado.")
        # Os Pokémon devem ser listados em ordem alfabética. (sorted)
    for pokemon in sorted(dicionario_pokemon.keys()):
        tipo = dicionario_pokemon[pokemon]["Tipo"]
        nivel = dicionario_pokemon[pokemon]["Nível"]
        # O programa deve exibir todos os Pokémon cadastrados no formato: nome do Pokémon - tipo - nível.
        print(f"Nome: {pokemon} - Tipo: {tipo} - Nível: {nivel}")

# 3:
# Remover Pokémon:
def remover_pokemon():
    # O programa deve pedir o nome do Pokémon a ser removido.
    nome = str(input("Digite o nome do Pokémon a ser removido: "))
    # Caso o Pokémon exista, ele será removido do dicionário.
    if nome in dicionario_pokemon:
        del dicionario_pokemon[nome]
        print(f"Pokémon {nome} deletado com sucesso!")
    else:
        # Se o Pokémon não existir, o programa exibirá erro.
        print("Pokémon não encontrado.")

     
# 4:
# Atualizar nível do Pokémon:
def atualizar_lvl_pokemon():
    # O programa deve pedir o nome do Pokémon e o novo nível (um número inteiro entre 1 e 100). 
    try:
        nome = str(input("Digite o nome do Pokémon para atualizar seu nível:"))
        nivel = int(input("Digite o novo nível do Pokémon:"))
        if nivel > 100 or nivel < 1:
            print("Digite um valor entre 0 e 100.")
            return
    except ValueError:
        print("Valor inválido.")
        return
    if nome in dicionario_pokemon:
        # Se o Pokémon existir, o nível será atualizado.
        dicionario_pokemon[nome]["Nível"] = nivel
        print(f"Nível do Pokémon atualizado para: {nivel}")
    else:
        # Caso contrário, será exibida uma mensagem de erro.
        print("Pokémon não encontrado.")

# 5:
# Registrar captura de Pokémon:
def registrar_cap_pokemon():
    try:
        # O programa deve pedir o nome do Pokémon e a quantidade de vezes capturadas.
        nome = str(input("Digite o nome do Pokémon que capturou: "))
        capturas = int(input("Digite a quantidade de capturas: "))
    except ValueError:
        print("Valor inválido.")
        return
    if nome in dicionario_pokemon:
        # O valor de capturas será atualizado, aumentando a quantidade de vezes que o Pokémon foi capturado.
        dicionario_pokemon[nome]["Capturas"] += capturas
        historico.append({"Nome": nome, "Capturas": capturas})
    else:
        # Caso o Pokémon não exista, será exibida uma mensagem de erro.
        print("Pokémon não existe.")
 
# 6:
# Exibir histórico de capturas:
def historico_capturas():
    # Quando o usuário escolher exibir o histórico de capturas, o programa deve mostrar todas as entradas feitas.
    if not historico:
        print("Nenhuma captura registrada.")
    for itens in historico:
        print(f"Pokemon: {itens["Nome"]} - Capturas: {itens["Capturas"]}")
 

# 7:
def menu():
    return( 
    "\n1 - Adicionar Pokémon"
    "\n2 - Listar Pokémon"
    "\n3 - Remover Pokémon"
    "\n4 - Atualizar Nível Pokémon"
    "\n5 - Registrar Captura Pokémon"
    "\n6 - Histórico de Capturas"
    "\n7 - Sair"
    )
def main():
    while True:
        print(menu())
        try:
            opcao = int(input("Digite o número da opção que deseja:"))
        except ValueError:
            print("Valor inválido.")
            return
        if opcao == 1:
            adicionar_pokemon()
        elif opcao == 2:
            listar_pokemon()
        elif opcao == 3:
            remover_pokemon()
        elif opcao == 4:
            atualizar_lvl_pokemon()
        elif opcao == 5:
            registrar_cap_pokemon()
        elif opcao == 6:
            historico_capturas()
        elif opcao == 7:
            print("Saindo...")
            break
        else:
            print("Digite um valor válido.")

if __name__ == '__main__':
    main()
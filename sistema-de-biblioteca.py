def obter_dados_livro(titulo, autor, quantidade):
    return f"{titulo} {autor} {quantidade}"

def obter_quantidade_livro(quantidade):
    try:
        livros = int(quantidade)
        if livros < 0:
            return "Erro! Quantidade de livros não pode ser negativa."
        return livros
    except ValueError:
        return "Por favor, insira um número válido para a quantidade."

def validar_livro_existe(biblioteca, titulo):
    if titulo not in biblioteca:
        return f"Erro: O livro '{titulo}' não foi encontrado."
    return True

def adicionar_livro(biblioteca, titulo, autor, quantidade):
    if titulo in biblioteca:
        return f"Erro! O livro '{titulo}' já existe na biblioteca."
    biblioteca[titulo] = {"autor": autor, "quantidade": quantidade} 
    return f"Livro '{titulo}' adicionado com sucesso."

def listar_livros(biblioteca):
    if not biblioteca:
        return "Não há livros cadastrados."
    livros = []
    for chave, valor in sorted(biblioteca.items()):
        livros.append(f"Título: {chave}, Autor: {valor['autor']}, Quantidade: {valor['quantidade']}")
    return "\n".join(livros)

def remover_livro(biblioteca, titulo):
    if titulo in biblioteca:
        del biblioteca[titulo]
        return f"Livro '{titulo}' removido com sucesso!"
    else:
        return f"Erro! Livro '{titulo}' não encontrado na biblioteca."

def atualizar_quantidade(biblioteca, titulo, nova_quantidade):
    if titulo in biblioteca:
        biblioteca[titulo]["quantidade"] = nova_quantidade
        return f"Quantidade de exemplares do livro '{titulo}' atualizada para {nova_quantidade}."
    else:
        return f"Erro! Livro '{titulo}' não encontrado na biblioteca."

def registrar_emprestimo(biblioteca, historico, titulo, quantidade):
    if titulo in biblioteca:
        if biblioteca[titulo].get("quantidade", 0) >= quantidade:
            biblioteca[titulo]["quantidade"] -= quantidade
            historico.append((titulo, quantidade))
            return f"{quantidade} exemplares de '{titulo}' emprestados com sucesso!"
        else:
            return "Erro! Quantidade insuficiente para empréstimo."
    else:
        return f"Erro! Livro '{titulo}' não encontrado na biblioteca."

def obter_quantidade_livro_para_emprestimo(biblioteca, titulo, quantidade):
    try:
        qtd = int(quantidade)
        if qtd <= 0:
            return "Erro! Quantidade deve ser maior que zero."
        elif qtd > biblioteca.get(titulo, {}).get("quantidade", 0):
            return "Erro! Quantidade solicitada maior que a disponível."
        else:
            return qtd
    except ValueError:
        return "Erro! Informe um número inteiro válido."

def exibir_historico_emprestimos(historico):
    if not historico:
        return "Não há histórico de empréstimos."
    return "\n".join([f"Título: {titulo}, Quantidade: {qtd}" for titulo, qtd in historico])

def exibir_menu():
    return (
        "\n--- Biblioteca ---\n"
        "1 - Adicionar livro\n"
        "2 - Listar livros\n"
        "3 - Remover livro\n"
        "4 - Atualizar quantidade\n"
        "5 - Registrar empréstimo\n"
        "6 - Exibir histórico de empréstimos\n"
        "7 - Sair\n"
    )

def main():
    biblioteca = {}
    historico = []

    while True:
        print(exibir_menu())
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            titulo = input("Título: ")
            autor = input("Autor: ")
            quantidade = obter_quantidade_livro(input("Quantidade: "))
            if isinstance(quantidade, int):
                print(adicionar_livro(biblioteca, titulo, autor, quantidade))
            else:
                print(quantidade)

        elif opcao == "2":
            print(listar_livros(biblioteca))

        elif opcao == "3":
            titulo = input("Título do livro a remover: ")
            print(remover_livro(biblioteca, titulo))

        elif opcao == "4":
            titulo = input("Título do livro: ")
            quantidade = obter_quantidade_livro(input("Nova quantidade: "))
            if isinstance(quantidade, int):
                print(atualizar_quantidade(biblioteca, titulo, quantidade))
            else:
                print(quantidade)

        elif opcao == "5":
            titulo = input("Título do livro: ")
            quantidade_emprestada = input("Quantidade a emprestar: ")
            quantidade_valida = obter_quantidade_livro_para_emprestimo(biblioteca, titulo, quantidade_emprestada)
            if isinstance(quantidade_valida, int):
                print(registrar_emprestimo(biblioteca, historico, titulo, quantidade_valida))
            else:
                print(quantidade_valida)

        elif opcao == "6":
            print(exibir_historico_emprestimos(historico))

        elif opcao == "7":
            print("Saindo...")
            break

        else:
            print("Opção inválida! Tente novamente.")

if __name__ == "__main__":
    main()

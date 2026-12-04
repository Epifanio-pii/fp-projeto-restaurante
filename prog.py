# GRUPO: P12N

# Desenvolvam o trabalho neste ficheiro.
# Podem criar outros ficheiros e importá-los aqui.

import sys
import services as s

def show_ui(titulo, opcoes):
    print(f"\n{'-'*30:<15s}{titulo.center(20)}{'-'*30:>15s}  \n")

    for i, opcao in enumerate(opcoes, start=1):
        print(f"  {i} - {opcao}")

    escolha = input(f"\n{'':<30s}Escolhe uma opção: ").strip()

    if escolha.isdigit() and 1 <= int(escolha) <= len(opcoes):
        return int(escolha)

    print("\nOpção inválida! Tenta novamente.")
    return 0

def show_menu(cardapio):
    while True:
        escolha = show_ui("CONSULTAR EMENTA", [
            "Listar toda a ementa",
            "Pesquisar artigo",
            "Voltar"
        ])

        match escolha:
            case 1:
                s.show_all_menu(cardapio)

            case 2:
                artigo = input("\nNome, categoria ou preço máximo: ")
                resultado = s.search_item(cardapio, artigo)

                if not resultado:
                    print(f"\nArtigo '{artigo}' indisponível ou inexistente.")
                else:
                    s.show_items(resultado)

            case 3:
                return

def encomendar(cardapio, carrinho):
    while True:
        escolha = show_ui("ENCOMENDAR", [
            "Adicionar artigo ao carrinho",
            "Remover artigo do carrinho",
            "Consultar pedido atual",
            "Pagar e emitir fatura", 
            "Voltar"
        ])

        match escolha:
            case 1:
                pedido = input("\nCódigo do artigo a encomendar: ")

                if s.has_item(cardapio, pedido):
                    qtd = input("Quantidade: ")

                    if qtd.isdigit() and int(qtd) > 0:
                        # <-- Deixou de usar .extend(); a função altera o dicionário carrinho diretamente
                        if s.add_order(cardapio, carrinho, pedido, int(qtd)):
                            print("\nArtigo adicionado ao carrinho!")
                        else:
                            print("\nStock insuficiente para a quantidade pedida!")
                    else:
                        print("\nQuantidade inválida!")
                else:
                    print("\nEsse artigo não existe no cardápio ou está esgotado.")

            case 2:
                if not carrinho:
                    print("\nO teu carrinho está vazio.")
                else:
                    pedido = input("\nCódigo do artigo a remover: ")
                    qtd = input("Quantidade a remover (Enter para remover tudo): ").strip()

                    if qtd == "":
                        removidos = s.remove_order(cardapio, carrinho, pedido)
                    elif qtd.isdigit() and int(qtd) > 0:
                        removidos = s.remove_order(cardapio, carrinho, pedido, int(qtd))
                    else:
                        print("\nQuantidade inválida!")
                        continue

                    if removidos > 0:
                        print(f"\nForam removidas {removidos} unidade(s) do carrinho!")
                    else:
                        print("\nEsse artigo não está no carrinho ou o código é inválido.")

            case 3:
                if not carrinho:
                    print("\nO teu carrinho está vazio.")
                else:
                    print("\n========== PEDIDO ATUAL ==========")
                    s.show_cart(cardapio, carrinho)  # <-- Agora passa também o cardapio

            case 4:
                if not carrinho:
                    print("\nAdiciona algo ao carrinho antes de pagar!")
                else:
                    print("\nPagamento concluído e fatura emitida!")
                    s.show_cart(cardapio, carrinho)         # <-- Passa cardapio
                    print(s.order_bill(cardapio, carrinho)) # <-- Passa cardapio

                    s.save_receipt(cardapio, carrinho)      # <-- Passa cardapio
                    s.save_file(FICHEIRO_EMENTA, cardapio)
                    
                    carrinho.clear()  # <-- Funciona exatamente igual em dicionários!
                    return

            case 5:
                return

def main():
    carrinho = {} 

    if len(sys.argv) != 2:
        print("Uso: python3 prog.py <ficheiro_ementa>")
        sys.exit(1)

    ficheiro_ementa = sys.argv[1]
    try:
        cardapio = s.load_file(ficheiro_ementa)
    except FileNotFoundError:
        print(f"Erro: O ficheiro '{ficheiro_ementa}' não foi encontrado.")
        sys.exit(1)

    while True:
        escolha = show_ui("1001 SABORES", [
            "Consultar a ementa",
            "Encomendar",
            "Sair"
        ])

        match escolha:
            case 1:
                show_menu(cardapio)

            case 2:
                encomendar(cardapio, carrinho)

            case 3:
                if carrinho:
                    s.clear_cart(cardapio, carrinho)

                print("\nObrigado pela visita!")
                print("Volte sempre ao 1001 Sabores!")
                break

if __name__ == "__main__":
    main()

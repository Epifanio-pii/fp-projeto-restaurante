# Entrada dos dados
def load_file(file):
    """Lê o ficheiro de texto e retorna os dados num dicionário."""
    cardapio = dict()
    with open(file, "r", encoding="utf-8") as ementa:
        campos = next(ementa).strip("\n").split(",")[1:]
        for linha_artigo in ementa:
            linha_artigo = linha_artigo.strip("\n").split(",")
            cardapio[linha_artigo[0]] = dict(zip(campos, linha_artigo[1:]))

    return cardapio

# Visualização e pesquisa dos dados
def show_all_menu(cardapio):
    """Imprime toda a ementa disponível (com doses > 0) a partir do dicionário."""
    print(f"{'_'*75}")
    print(f"{'Código':<10} {'Prato':<38} {'Tipo':<15} {'Preço'}")
    print(f"{'‾'*75}")
    for codigo, dados in cardapio.items():
        if float(dados["doses"]) != 0.0:
            print(f"{codigo:<10} {dados['nome']:<38} {dados['categoria']:<15} {dados['preco']}£")
            print(f"{'-'*75}")


def search_item(cardapio, item_to_search):
    """Filtra pratos disponíveis por nome, categoria ou preço, incluindo o código."""
    produto = []
    for codigo, item in cardapio.items():
        try:
            if float(item.get("doses")) != 0.0:
                if item_to_search == "":
                    produto.append((codigo, item.get("nome"), item.get("categoria"), item.get("preco")))
                elif item_to_search.lower() in item.get("nome").lower():
                    produto.append((codigo, item.get("nome"), item.get("categoria"), item.get("preco")))
                elif item_to_search.lower() in item.get("categoria").lower():
                    produto.append((codigo, item.get("nome"), item.get("categoria"), item.get("preco")))
        except ValueError:
            if float(item_to_search) > float(item.get("preco")):
                produto.append((codigo, item.get("nome"), item.get("categoria"), item.get("preco")))

    return produto

def show_items(lst):
    """Recebe uma lista de tuplos e imprime a tabela (Código, Prato, Tipo e Preço)."""
    if not lst:
        print("Nenhum artigo encontrado.")
        return

    print(f"{'_'*75}")
    print(f"{'Código':<10} {'Prato':<38} {'Tipo':<15} {'Preço'}")
    print(f"{'‾'*75}")
    
    for codigo, nome, categoria, preco in lst:
        print(f"{codigo:<10} {nome:<38} {categoria:<15} {float(preco):.2f}£")
        print(f"{'-'*75}")


def group_items(lst):
    """Recebe uma lista, agrupa os itens repetidos e retorna um dicionário com a quantidade total."""
    resumo = {}
    for nome, categoria, preco in lst:
        if nome not in resumo:
            resumo[nome] = {"categoria": categoria, "preco": float(preco), "quantidade": 1}
        else:
            resumo[nome]["quantidade"] += 1

    return resumo


def show_cart(cardapio, carrinho):
    """Recebe o dicionario (cardapio) e a lista de pedidos
    Imprime a tabela do carrinho usando os dados do cardápio e as quantidades."""

    print(f"{'_'*62}")
    print(f"{'Prato':<38} {'Tipo':<15} {'Preço'}")
    print(f"{'‾'*62}")
    
    for codigo, qtd in carrinho.items():
        dados = cardapio[codigo]
        subtotal_item = float(dados["preco"]) * qtd
        print(f"{qtd}x {dados['nome']:<35} {dados['categoria']:<15} {subtotal_item:.2f}£")
        print(f"{'-'*62}")


# Adicionar pedidos e faturação
def has_item(cardapio, item):
    """Verifica se o código do item existe no cardápio e tem doses disponíveis."""
    item = item.upper()
    return item in cardapio and int(cardapio[item]["doses"]) > 0


def add_order(cardapio, carrinho, pedido, quantidade):
    """Adiciona ou soma a quantidade ao dicionário carrinho e desconta no cardápio."""
    pedido = pedido.upper()

    if pedido in cardapio and (int(cardapio[pedido]["doses"]) - quantidade) >= 0:
        # Se já existe no carrinho soma; se não existe começa em 0 e soma
        carrinho[pedido] = carrinho.get(pedido, 0) + quantidade
        cardapio[pedido]["doses"] = int(cardapio[pedido]["doses"]) - quantidade
        return True
        
    return False

#Funções adicionadas com Inteligência artificial 
def remove_order(cardapio, carrinho, pedido, quantidade=None):
    """Remove uma quantidade ou todo o artigo do dicionário carrinho e devolve doses."""
    pedido = pedido.upper()
    if pedido not in carrinho:
        return 0

    qtd_atual = carrinho[pedido]

    if quantidade is None or quantidade >= qtd_atual:
        removidos = qtd_atual
        del carrinho[pedido]
    else:
        removidos = quantidade
        carrinho[pedido] -= removidos

    cardapio[pedido]["doses"] = int(cardapio[pedido]["doses"]) + removidos
    return removidos

def clear_cart(cardapio, carrinho):
    """Devolve todas as doses do dicionário carrinho ao cardápio e limpa-o."""
    for codigo, qtd in carrinho.items():
        cardapio[codigo]["doses"] = int(cardapio[codigo]["doses"]) + qtd
    carrinho.clear()

# fim das funções adicionadas com IA 


def total_price(cardapio, carrinho):
    """Calcula o preço total do carrinho consultando os preços no cardápio."""
    preco_total = 0.0
    for codigo, qtd in carrinho.items():
        preco_total += float(cardapio[codigo]["preco"]) * qtd
    return preco_total

def check_discount(cardapio, carrinho):
    """Verifica se a entrega grátis é aplicável (compras >= 20£)."""
    delivery_fee = 2.5
    subtotal = total_price(cardapio, carrinho)
    return subtotal if subtotal >= 20 else subtotal + delivery_fee

def order_bill(cardapio, carrinho):
    """Retorna uma string formatada com subtotal, taxa de entrega e total final."""
    if not carrinho:
        return ""

    subtotal = total_price(cardapio, carrinho)
    total_final = check_discount(cardapio, carrinho)
    entrega = total_final - subtotal

    return (
        f"{'SUBTOTAL:':<28} {subtotal:>30.2f}£\n"
        f"{'TAXA ENTREGA:':<28} {entrega:>30.2f}£\n"
        f"{'TOTAL:':<28} {total_final:>30.2f}£"
    )

# Armazenar os dados da fatura
def save_receipt(cardapio, carrinho, ficheiro="fatura.txt"):
    """Grava o resumo do pedido e os totais num ficheiro de texto."""
    with open(ficheiro, "w", encoding="utf-8") as f:
        f.write(f"{"":<15}========== FATURA - 1001 SABORES ==========\n")
        for codigo, qtd in carrinho.items():
            dados = cardapio[codigo]
            subtotal = float(dados["preco"]) * qtd
            f.write(f"{qtd}x {dados['nome']:<25} {subtotal:>28.2f}£\n")
        f.write("-" * 62 + "\n")
        f.write(order_bill(cardapio, carrinho) + "\n")


# Armazenar os dados no ficheiro
def save_file(file, cardapio):
    """Recebe o nome do ficheiro e o dicionario (cardapio), e armazena todas as alterações de quantidade."""
    with open(file, "w", encoding="utf-8") as ementa:
        primeiro_item = next(iter(cardapio.values()))
        campos = list(primeiro_item.keys())
        
        ementa.write("codigo," + ",".join(campos) + "\n")
        
        for codigo, dados in cardapio.items():
            valores = [str(dados[campo]) for campo in campos]
            ementa.write(f"{codigo}," + ",".join(valores) + "\n")

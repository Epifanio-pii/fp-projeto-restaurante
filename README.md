# README - Informações sobre o trabalho

Este ficheiro tem a identificação do grupo e instruções e informações
necessárias para os utilizadores testarem e avaliarem o trabalho.

GRUPO: P12N  (Preenche aqui o nome do grupo (tipo P17X))


## Informações Gerais (NÃO ALTERAR)

O código tem de ser fornecido em ficheiros Python, em codificação UTF-8,
e tem de ser executável num ambiente Unix standard (Linux, WSL ou MacOS).


## Instalação

O programa foi desenvolvido exclusivamente com a biblioteca padrão do Python 3
(ex.: módulo **sys**), não sendo necessária a instalação de pacotes ou módulos
externos.

Para correr o programa sem problemas, garanta que os seguintes ficheiros estão
no mesmo diretório:
- **prog.py** (programa principal / interface)
- **services.py** (módulo com as funções de gestão de dados, pedidos e faturação)
- Ficheiro de texto com a ementa (ex.: **ementa.txt**)


## Executar o programa

Abra o terminal na pasta onde se encontram os ficheiros e execute o comando:

    python3 prog.py <ficheiro_ementa>

Descrição dos argumentos:
- **<ficheiro_ementa>**: caminho ou nome do ficheiro de texto que contém os artigos
  da ementa (código, nome, categoria, preço e doses disponíveis).

Exemplos de linhas de comando:
- Execução normal:
    python3 prog.py ementa.txt
- Execução com ficheiro noutra pasta:
    python3 prog.py ..[nome do diretório]/ementa.txt


## Funcionalidades base

-   Leitura e carregamento da ementa (**load_file**): 
    Implementada completamente.
        Carrega os artigos do ficheiro passado por argumento para um dicionário e trata
        erros de ficheiro inexistente ou argumentos inválidos na linha de comandos.

-   Consulta e pesquisa da ementa (**show_all_menu**, **search_item**, **show_items**):
    Implementada completamente. 
        Permite listar toda a ementa ou filtrar artigos
        por nome, categoria ou preço máximo.

-   Gestão do pedido / carrinho (**add_order**, **has_item**, **show_cart**, **remove_order** e **clear_cart**):
    Implementada completamente. 
        Permite adicionar artigos verificando em tempo real se existem e se há stock disponível
        agrupando quantidades repetidas.

-   Faturação e atualização de stock (**order_bill**, **save_receipt**, **save_file**):
    Implementada completamente.
        Calcula o total a pagar (aplicando eventuais
        descontos), apresenta e guarda o comprovativo da fatura em ficheiro e atualiza
        as doses disponíveis no ficheiro da ementa após o pagamento.


## Funcionalidades extra

-   **Remoção parcial ou total de artigos do carrinho (_remove_order_):**
        Permite ao utilizador remover uma quantidade específica de um artigo já adicionado ao
        carrinho ou pressionar **Enter** para remover todas as unidades desse código

-   **Reposição automática de stock ao sair (_clear_cart_):**
        Caso o utilizador escolha sair do programa com artigos pendentes no carrinho sem efetuar o
        pagamento, as quantidades reservadas são devolvidas ao stock em memória.

-   **Validação robusta de entradas (_show_ui_ e menus):**
        Tratamento de inputs inválidos, espaços em branco acidentais (_.strip()_)
        opções inexistentes e tentativas de pagamento ou remoção com o carrinho vazio.

-   **Arquitetura modular e documentada:**
        Separação clara entre a interface de utilizador (**_prog.py_**) e 
        a lógica de negócio (**_services.py_**), com todas as
        funções de serviço documentadas com **docstrings**.

## Testes de Robustez (Casos Limite e Tratamento de Erros)

6. **Consistência do stock ao abandonar sem pagar (Abandono de Carrinho)**
   - **Ação:** Adicionar 2 unidades de um artigo com stock `5`, voltar ao menu principal (`5`) e sair do programa (`3`) sem pagar. Voltar a executar o programa e consultar a ementa.
   - **Resultado esperado:** O stock no ficheiro mantém-se em `5` (não é descontado indevidamente porque a compra não foi concluída).

7. **Ações sobre o carrinho vazio**
   - **Ação:** Entrar em *Encomendar* (`2`) sem adicionar nada e tentar *Remover artigo* (`2`), *Consultar pedido atual* (`3`) ou *Pagar e emitir fatura* (`4`).
   - **Resultado esperado:** Em todas as opções, o programa bloqueia a ação, informa que o carrinho está vazio e não gera nenhum ficheiro de fatura em branco.

8. **Entradas com espaços acidentais e formatos inválidos**
   - **Ação:** Introduzir `"  1  "` nos menus, `"  E01  "` no código do artigo, ou textos/números inválidos (`"dois"`, `"-5"`, `"0"`, `"99"`) nas quantidades e opções.
   - **Resultado esperado:** O programa limpa os espaços e aceita entradas válidas (`"  1  "`), enquanto rejeita as inválidas com mensagens claras sem lançar exceções (`ValueError` ou `KeyError`).

9. **Esgotar o stock em pedidos sucessivos**
   - **Ação:** Para um artigo com stock `3`, adicionar `2` unidades ao carrinho e, de seguida, tentar adicionar mais `2` unidades do mesmo código.
   - **Resultado esperado:** O programa deteta que restam apenas `1` unidade disponível em memória e bloqueia a segunda adição por stock insuficiente, impedindo venda acima do stock real.

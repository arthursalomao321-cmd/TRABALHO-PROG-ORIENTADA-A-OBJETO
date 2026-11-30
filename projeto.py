
from abc import ABC, abstractmethod


# CLASSE PRODUTO
class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco


# CLASSE ITEM DO PEDIDO
class ItemPedido:
    def __init__(self, produto, quantidade):
        self.produto = produto
        self.quantidade = quantidade

    def subtotal(self):
        return self.produto.preco * self.quantidade


# CLASSE PEDIDO
class Pedido:
    def __init__(self):
        self.itens = []

    def adicionar(self, produto, quantidade):
        if quantidade <= 0:
            print("Quantidade invalida!")
            return

        for item in self.itens:
            if item.produto == produto:
                item.quantidade += quantidade
                print("Quantidade atualizada!")
                return

        self.itens.append(ItemPedido(produto, quantidade))
        print(f"{produto.nome} adicionado ao pedido!")

    def remover(self, indice):
        if 0 <= indice < len(self.itens):
            print(f"{self.itens.pop(indice).produto.nome} removido!")
        else:
            print("Produto nao encontrado!")

    def editar(self, indice, quantidade):
        if 0 <= indice < len(self.itens) and quantidade > 0:
            self.itens[indice].quantidade = quantidade
            print("Quantidade alterada com sucesso!")
        else:
            print("Dados invalidos!")

    def total(self):
        return sum(item.subtotal() for item in self.itens)

    def mostrar(self):
        print("\n========== RESUMO DO PEDIDO ==========")

        if not self.itens:
            print("Nenhum produto adicionado!")
        else:
            for n, item in enumerate(self.itens, 1):
                print(f"\n{n} - {item.produto.nome}")
                print(f"Quantidade: {item.quantidade}")
                print(f"Preco unitario: R$ {item.produto.preco:.2f}")
                print(f"Subtotal: R$ {item.subtotal():.2f}")

        print("--------------------------------------")
        print(f"Total de produtos: {sum(i.quantidade for i in self.itens)}")
        print(f"Valor total: R$ {self.total():.2f}")
        print("======================================")


# DESIGN PATTERN STRATEGY
class Pagamento(ABC):
    @abstractmethod
    def pagar(self, valor):
        pass


# PAGAMENTO PIX
class Pix(Pagamento):
    def pagar(self, valor):
        print(f"\nPagamento de R$ {valor:.2f} realizado via PIX!")
        return True


# PAGAMENTO CARTAO
class Cartao(Pagamento):
    def pagar(self, valor):
        print(f"\nPagamento de R$ {valor:.2f} realizado via CARTAO!")
        return True


# CLASSE PRINCIPAL DA LOJA
class Loja:
    def __init__(self):
        self.produtos = [
            Produto("Teclado", 150.00),
            Produto("Mouse", 80.00),
            Produto("Monitor", 750.00),
            Produto("Headset", 120.00),
            Produto("Mousepad", 40.00)
        ]

        self.pedido = Pedido()

    # MOSTRAR PRODUTOS DISPONIVEIS
    def listar_produtos(self):
        print("\n========== PRODUTOS DISPONIVEIS ==========")

        for n, produto in enumerate(self.produtos, 1):
            print(f"{n} - {produto.nome} | R$ {produto.preco:.2f}")

        print("------------------------------------------")
        print(f"Total de produtos cadastrados: {len(self.produtos)}")
        print("==========================================")

    # ADICIONAR PRODUTO
    def adicionar(self):
        self.listar_produtos()

        try:
            indice = int(input("\nEscolha o produto: ")) - 1
            quantidade = int(input("Digite a quantidade: "))

            if not 0 <= indice < len(self.produtos):
                print("Produto nao encontrado!")
                return

            self.pedido.adicionar(self.produtos[indice], quantidade)

        except ValueError:
            print("Digite apenas numeros inteiros!")

    # REMOVER PRODUTO
    def remover(self):
        if not self.pedido.itens:
            print("Seu pedido esta vazio!")
            return

        self.pedido.mostrar()

        try:
            indice = int(input("Numero do produto para remover: ")) - 1
            self.pedido.remover(indice)
        except ValueError:
            print("Numero invalido!")

    # EDITAR QUANTIDADE
    def editar(self):
        if not self.pedido.itens:
            print("Seu pedido esta vazio!")
            return

        self.pedido.mostrar()

        try:
            indice = int(input("Numero do produto: ")) - 1
            quantidade = int(input("Nova quantidade: "))
            self.pedido.editar(indice, quantidade)
        except ValueError:
            print("Digite apenas numeros inteiros!")

    # FINALIZAR COMPRA
    def finalizar(self):
        if not self.pedido.itens:
            print("Adicione produtos antes de finalizar!")
            return

        self.pedido.mostrar()

        confirmar = input("\nDeseja confirmar a compra? (S/N): ").upper()

        if confirmar != "S":
            print("Compra cancelada! Voce pode continuar editando.")
            return

        print("\nEscolha a forma de pagamento:")
        print("1 - PIX")
        print("2 - CARTAO")

        opcao = input("Escolha: ")

        pagamento = Pix() if opcao == "1" else Cartao() if opcao == "2" else None

        if pagamento:
            if pagamento.pagar(self.pedido.total()):
                print("Compra finalizada com sucesso!")
                self.pedido = Pedido()
        else:
            print("Forma de pagamento invalida!")

    # MENU PRINCIPAL
    def iniciar(self):
        while True:
            print("""
========== SISTEMA DA LOJA ==========
1 - Ver produtos
2 - Adicionar produto
3 - Visualizar pedido
4 - Remover produto
5 - Editar quantidade
6 - Finalizar compra
0 - Sair
=====================================
""")

            opcao = input("Escolha uma opcao: ")

            if opcao == "1":
                self.listar_produtos()

            elif opcao == "2":
                self.adicionar()

            elif opcao == "3":
                self.pedido.mostrar()

            elif opcao == "4":
                self.remover()

            elif opcao == "5":
                self.editar()

            elif opcao == "6":
                self.finalizar()

            elif opcao == "0":
                print("Obrigado por utilizar nosso sistema!")
                break

            else:
                print("Opcao invalida! Tente novamente.")

if __name__ == "__main__":
    loja = Loja()
    loja.iniciar()
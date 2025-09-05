# Observer
class Produto:
    def __init__(self, nome, estoque):
        self.nome = nome
        self.estoque = estoque
        self.observers = []

    def adicionar_observer(self, observer):
        self.observers.append(observer)

    def mudar_estoque(self, quantidade):
        self.estoque = quantidade
        self.notificar()

    def notificar(self):
        for obs in self.observers:
            obs.update(self)

class Compras:
    def update(self, produto):
        print(f"[Compras] Repor {produto.nome} - Estoque atual: {produto.estoque}")
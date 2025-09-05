# Strategy
class FreteNormal:
    def calcular(self, peso): return peso * 5

class FreteExpresso:
    def calcular(self, peso): return peso * 10

class CalculadoraFrete:
    def __init__(self, estrategia):
        self.estrategia = estrategia

    def calcular(self, peso):
        return self.estrategia.calcular(peso)

# Outra classe usando Strategy
class LojaOnline:
    def __init__(self, estrategia_frete):
        self.frete = CalculadoraFrete(estrategia_frete)

    def finalizar_compra(self, peso):
        custo = self.frete.calcular(peso)
        print(f"Compra finalizada! Frete: R$ {custo}")


class FreteInternacional:
    def calcular(self, peso):
        taxa_fixa = 50      # custo fixo pela exportação
        custo_por_kg = 20   # custo por quilo
        return taxa_fixa + (peso * custo_por_kg)
    
# Teste
loja = LojaOnline(FreteExpresso())
loja.finalizar_compra(12)
from Singleton.singleton import Logger
from Factory.factory import SistemaIA
from Strategy.strategy import LojaOnline,FreteNormal, FreteExpresso, FreteInternacional
from Observer.observer import Produto, Compras
from Adapter.adapter import Aplicacao

def main():
    # ======================
    # 1. Singleton → Logger
    # ======================
    logger = Logger()
    logger.log("Iniciando sistema integrado Design Patterns...")

    # ======================
    # 2. Factory → Criar IA
    # ======================
    logger.log("Criando modelo de IA com Factory...")
    sistema_ia = SistemaIA("GPT")
    sistema_ia.executar()

    # ======================
    # 3. Strategy → Calcular frete
    # ======================
    logger.log("Calculando frete com Strategy...")

    loja_normal = LojaOnline(FreteNormal())
    loja_normal.finalizar_compra(10)

    loja_expresso = LojaOnline(FreteExpresso())
    loja_expresso.finalizar_compra(10)

    loja_internacional = LojaOnline(FreteInternacional())
    loja_internacional.finalizar_compra(10)

    # ======================
    # 4. Observer → Monitorar estoque
    # ======================
    logger.log("Testando Observer no estoque...")
    produto = Produto("Notebook", 5)
    compras = Compras()
    produto.adicionar_observer(compras)
    produto.mudar_estoque(2)

    # ======================
    # 5. Adapter → Integrar sistemas diferentes
    # ======================
    logger.log("Rodando integração com Adapter (JSON → XML)...")
    app = Aplicacao()
    app.rodar()

    logger.log("Sistema finalizado com sucesso!")


if __name__ == "__main__":
    main()
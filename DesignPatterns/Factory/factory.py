# Factory
class GPTModel:
    def run(self): print("Rodando GPT")

class BERTModel:
    def run(self): print("Rodando BERT")

class ModelFactory:
    @staticmethod
    def create_model(model_type):
        if model_type == "GPT":
            return GPTModel()
        elif model_type == "BERT":
            return BERTModel()
        else:
            raise ValueError("Modelo desconhecido")

# Outra classe usando a Factory
class SistemaIA:
    def __init__(self, tipo_modelo):
        self.modelo = ModelFactory.create_model(tipo_modelo)

    def executar(self):
        self.modelo.run()

# Teste
app = SistemaIA("GPT")
app.executar()
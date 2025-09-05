# Singleton
class Logger:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def log(self, mensagem):
        print(f"[LOG]: {mensagem}")

# Outra classe usando o Singleton
class ServicoUsuario:
    def criar_usuario(self, nome):
        logger = Logger()
        logger.log(f"Usuário {nome} criado!")

# Teste
servico = ServicoUsuario()
servico.criar_usuario("Maria")

# Mesmo logger usado em outro lugar
logger2 = Logger()
logger2.log("Teste fora do serviço")

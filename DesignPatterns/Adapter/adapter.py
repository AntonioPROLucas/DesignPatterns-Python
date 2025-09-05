# Adapter
class SistemaXML:
    def processar(self, xml_data):
        print(f"Processando XML: {xml_data}")

class APIJSON:
    def get_dados(self):
        return {"nome": "Notebook", "preco": 2500}

class AdapterJSONparaXML:
    def __init__(self, api_json):
        self.api_json = api_json

    def get_dados_em_xml(self):
        dados = self.api_json.get_dados()
        xml = "<produto>"
        for k, v in dados.items():
            xml += f"<{k}>{v}</{k}>"
        xml += "</produto>"
        return xml

# Outra classe chamando o Adapter
class Aplicacao:
    def __init__(self):
        self.sistema = SistemaXML()
        self.api = APIJSON()
        self.adapter = AdapterJSONparaXML(self.api)

    def rodar(self):
        dados_xml = self.adapter.get_dados_em_xml()
        self.sistema.processar(dados_xml)

# Teste
app = Aplicacao()
app.rodar()
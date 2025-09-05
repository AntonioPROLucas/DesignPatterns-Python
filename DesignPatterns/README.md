📘 Design Patterns em Python (Protótipo Didático)

Este projeto é um protótipo didático que demonstra a aplicação de 5 Design Patterns (GoF) em Python, integrados em um sistema simples.

🚀 Padrões Implementados

Singleton → Logger central da aplicação.

Factory → Criação de modelos de IA (ex.: GPT, BERT).

Strategy → Estratégias de cálculo de frete (Normal, Expresso e Internacional).

Observer → Monitoramento de estoque com notificação automática.

Adapter → Integração entre API JSON e sistema que só aceita XML.

📂 Estrutura do Projeto
DesignPatterns/
│
├─ Adapter/
│   └─ adapter.py
├─ Factory/
│   └─ factory.py
├─ Observer/
│   └─ observer.py
├─ Singleton/
│   └─ singleton.py
├─ Strategy/
│   └─ strategy.py
│
└─ main.py   # ponto de entrada que integra todos os patterns

▶️ Como rodar

Clone o repositório:

git clone https://github.com/seu-usuario/DesignPatterns-Python.git
cd DesignPatterns-Python


Execute o projeto a partir da raiz:

python main.py

🖥️ Exemplo de saída
[LOG]: Iniciando sistema integrado Design Patterns...
[LOG]: Criando modelo de IA com Factory...
Rodando GPT
[LOG]: Calculando frete com Strategy...
Compra finalizada! Frete: R$ 50
Compra finalizada! Frete: R$ 100
Compra finalizada! Frete: R$ 250
[LOG]: Testando Observer no estoque...
[Compras] Repor Notebook - Estoque atual: 2
[LOG]: Rodando integração com Adapter (JSON → XML)...
Processando XML: <produto><nome>Notebook</nome><preco>2500</preco></produto>
[LOG]: Sistema finalizado com sucesso!

🎯 Objetivo

Este projeto serve como exemplo prático e educacional para entender como os Design Patterns podem ser aplicados em Python de forma integrada.
Ideal para estudos de Arquitetura de Software + IA.
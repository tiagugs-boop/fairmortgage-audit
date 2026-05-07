# Auditoria de Ética Algorítmica: Detecção de Venda Casada em Financiamentos Imobiliários

Este projeto é uma Prova de Conceito (PoC) desenvolvida para auditar processos de concessão de crédito imobiliário, utilizando Machine Learning para identificar indícios de **venda casada** e exploração de **assimetria de informação**.

O objetivo central é verificar se variáveis socioeconômicas (como escolaridade e profissão) possuem maior peso na contratação de seguros do que critérios técnicos de risco, configurando um possível abuso de vulnerabilidade.

##  Estrutura do Projeto

O projeto está dividido em três etapas fundamentais:

1.  **Geração de Dados (`generate_data.py`):** Simulador que cria um dataset sintético com 1.000 registros, injetando vieses intencionais baseados em perfis de vulnerabilidade e erros de conformidade (compliance).
2.  **Treinamento da IA (`train_audit_ai.py`):** Utiliza o algoritmo **Random Forest** para classificar as contratações e gerar um ranking de "Importância de Variáveis" (Feature Importance), permitindo a explicabilidade do modelo (XAI).
3.  **Relatório de Suspeitos (`find_suspects.py`):** Filtro inteligente que cruza a probabilidade estatística com critérios de vulnerabilidade para gerar uma lista de casos para auditoria humana.

##  Resultados de Auditoria

O modelo demonstrou que variáveis como **Profissão** e **Escolaridade** figuram entre os principais preditores de contratação de seguros, superando variáveis de risco atuarial como a Idade. 

![Importância das Variáveis](importancia_variaveis.png)

*Nota: Em um cenário ético e em conformidade, a escolaridade do cliente não deveria apresentar correlação relevante com a venda de produtos financeiros.*

##  Tecnologias Utilizadas

* **Python 3.12+**
* **Pandas & Numpy:** Manipulação e geração de dados.
* **Scikit-Learn:** Inteligência Artificial e Pré-processamento.
* **Matplotlib & Seaborn:** Visualização de dados.

##  Como Executar

1. **Clone o repositório:**
   ```bash
   git clone [https://github.com/seu-usuario/fairmortgage-audit.git](https://github.com/seu-usuario/fairmortgage-audit.git)
   cd fairmortgage-audit

2. **Crie e ative o ambiente virtual**
    python -m venv venv
    # No Windows:
    .\venv\Scripts\activate

3. **Instale as dependências:**
    pip install -r requirements.txt

4. **Execute o fluxo de trabalho:**
    python generate_data.py    # Gera o dataset
    python train_audit_ai.py   # Treina a IA e gera o gráfico
    python find_suspects.py    # Gera o relatório de suspeitos


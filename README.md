# 📊 Projeto 3 — E-Commerce Executive Analytics & ML Dashboard

<p align="center">

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-5.18+-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-2.0+-150458?style=for-the-badge&logo=pandas&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

</p>

---

## 📖 Sobre o Projeto

O **E-Commerce Executive Analytics & ML Dashboard** é um painel executivo desenvolvido em **Streamlit** que reúne indicadores estratégicos de vendas e análises preditivas de Machine Learning em uma interface moderna e interativa.

O dashboard foi projetado para consumir dados produzidos pelos projetos anteriores da arquitetura:

- 🏗️ **Projeto 1:** Data Lakehouse (Camada Gold)
- 🤖 **Projeto 2:** Pipeline de Machine Learning (Predição de Churn)

Toda a solução segue uma arquitetura **100% desacoplada**, permitindo consumir informações através de:

- 📄 Arquivos CSV
- 🐘 Banco PostgreSQL
- 🧪 Dados sintéticos (fallback)

Isso torna o projeto ideal para demonstrações, estudos e portfólio.

---

# 📑 Índice

- [Arquitetura](#-arquitetura)
- [Fluxo de Dados](#-fluxo-de-dados)
- [Funcionalidades](#-funcionalidades)
- [Estrutura do Projeto](#-estrutura-do-projeto)
- [Tecnologias](#-tecnologias-utilizadas)
- [Instalação](#-instalação)
- [Execução](#-execução)
- [Estratégia de Fallback](#-estratégia-de-fallback-resiliente)
- [Dashboard](#-dashboard)
- [Licença](#-licença)

---

# 🏛️ Arquitetura

```text
                    ┌──────────────────────────┐
                    │      Projeto 1           │
                    │   Data Lakehouse Gold    │
                    │ vendas_gold_dashboard.csv│
                    └─────────────┬────────────┘
                                  │
                                  │
                                  ▼
                    ┌──────────────────────────┐
                    │      Projeto 3           │
                    │   Streamlit Dashboard    │
                    └─────────────▲────────────┘
                                  │
                                  │
                    ┌─────────────┴────────────┐
                    │      Projeto 2           │
                    │   Machine Learning       │
                    │ predicoes_churn.csv      │
                    └──────────────────────────┘
```

---

# 🔄 Fluxo de Dados

```text
Projeto 1 (Lakehouse)
        │
        ├────────────► vendas_gold_dashboard.csv
        │
        ▼

Projeto 2 (Machine Learning)
        │
        ├────────────► predicoes_churn_clientes.csv
        │
        ▼

Projeto 3 (Dashboard Streamlit)
        │
        ▼

Visualização Executiva
KPIs + Machine Learning + Analytics
```

---

# 🚀 Funcionalidades

## 📈 Dashboard Comercial

- Faturamento Total
- Total de Pedidos
- Ticket Médio
- Desconto Médio
- Evolução temporal das vendas
- Receita por categoria
- Receita por segmento

---

## 🌎 Dashboard Geográfico

- Distribuição do faturamento por estado
- Participação percentual por UF

---

## 🤖 Machine Learning

### Predição de Churn

O dashboard apresenta:

- Número de clientes em risco
- Probabilidade de churn
- Histograma de distribuição
- Ranking de clientes prioritários
- Apoio à tomada de decisão do CRM

---

# 📂 Estrutura do Projeto

```text
ecommerce-analytics-dashboard/
│
├── data/
│   ├── vendas_gold_dashboard.csv
│   └── predicoes_churn_clientes.csv
│
├── src/
│   └── app.py
│
├── .env
├── .gitignore
├── README.md
└── requirements.txt
```

---

# 🛠️ Tecnologias Utilizadas

| Tecnologia | Finalidade |
|------------|------------|
| Python | Linguagem principal |
| Streamlit | Dashboard Web |
| Pandas | Manipulação de Dados |
| Plotly | Visualizações |
| PostgreSQL | Banco de Dados |
| SQLAlchemy | ORM |
| Scikit-Learn | Machine Learning |

---

# ⚙️ Instalação

## 1. Clone o repositório

```bash
git clone https://github.com/seu-usuario/ecommerce-analytics-dashboard.git

cd ecommerce-analytics-dashboard
```

---

## 2. Crie o ambiente virtual

### Windows

```powershell
python -m venv .venv

.\.venv\Scripts\Activate.ps1
```

### Linux / macOS

```bash
python3 -m venv .venv

source .venv/bin/activate
```

---

## 3. Instale as dependências

```bash
pip install -r requirements.txt
```

---

# ▶️ Execução

Execute o dashboard:

```bash
streamlit run src/app.py
```

Depois abra:

```
http://localhost:8501
```

---

# 🔄 Estratégia de Fallback Resiliente

A aplicação foi desenvolvida para nunca interromper sua execução.

A sequência de carregamento dos dados é:

```text
CSV Local
     │
     ▼
PostgreSQL
     │
     ▼
Mock Data
```

## Camada 1

Leitura dos arquivos:

- vendas_gold_dashboard.csv
- predicoes_churn_clientes.csv

---

## Camada 2

Caso os CSVs não existam:

- conexão automática com PostgreSQL

---

## Camada 3

Caso o banco esteja indisponível:

- geração automática de dados sintéticos

Assim o dashboard permanece funcional mesmo sem infraestrutura disponível.

---

# 📸 Dashboard

Adicione aqui imagens ou GIFs do projeto.

```markdown
docs/dashboard.png
docs/dashboard.gif
```

Exemplo:

```markdown
<p align="center">
<img src="docs/dashboard.gif" width="100%">
</p>
```

---

# 💡 Principais Diferenciais

✅ Arquitetura desacoplada

✅ Integração com Data Lakehouse

✅ Integração com Machine Learning

✅ Dashboard totalmente interativo

✅ Streamlit

✅ Plotly

✅ PostgreSQL

✅ Fallback Inteligente

✅ Projeto voltado para Portfólio

---

# 👨‍💻 Autor

Desenvolvido como parte de um conjunto de projetos voltados para **Data Engineering**, **Analytics** e **Machine Learning**, demonstrando a integração entre pipelines de dados, modelos preditivos e visualização executiva.

---

# 📄 Licença

Este projeto está licenciado sob a licença **MIT**.

Sinta-se à vontade para utilizar este projeto para fins de estudo, aprendizado e portfólio.

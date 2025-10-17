# 🤖 Projeto RPA Challenge

Automação desenvolvida em **Python + Selenium** para resolver o desafio do site [RPA Challenge](https://rpachallenge.com/).

O objetivo é preencher automaticamente os formulários do site com os dados de uma planilha Excel.  
A dificuldade é que **a posição dos campos muda a cada rodada**, exigindo que o script identifique os campos de forma dinâmica.

---

## 🚀 Funcionalidades

- Leitura da planilha Excel e conversão para JSON (`extracao_planilha.py`);
- Preenchimento automático dos formulários no site (`main.py`);
- Detecção dinâmica dos campos, independente da posição;
- Uso do `WebDriverWait` para melhor desempenho e estabilidade;
- Controle automático do ChromeDriver com `webdriver-manager`.

---

## 🧩 Tecnologias utilizadas

- [Python 3.12+](https://www.python.org/)
- [Selenium](https://pypi.org/project/selenium/)
- [Pandas](https://pypi.org/project/pandas/)
- [Webdriver Manager](https://pypi.org/project/webdriver-manager/)

---

## 📂 Estrutura do Projeto

rpa-challenge/
│
├── challenge.xlsx # Planilha original do desafio
├── clientes.json # Dados convertidos (gerado automaticamente)
├── extracao_planilha.py # Script para extrair e gerar o JSON
├── main.py # Script principal da automação
├── requirements.txt # Dependências do projeto
├── .gitignore # Arquivos ignorados no versionamento
└── README.md # Documentação do projeto

---

## ⚙️ Como executar o projeto

### 1️⃣ Instale as dependências

```bash
pip install -r requirements.txt

Gere o arquivo clientes.json pelo "python extracao_planilha.py" e então execute a automação "python main.py"



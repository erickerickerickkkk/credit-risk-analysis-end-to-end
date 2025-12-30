# Análise de Risco de Crédito (End-to-End)

![Status do Projeto](https://img.shields.io/badge/Status-Concluído-green)
![Python](https://img.shields.io/badge/Python-3.11-blue)
![SQL Server](https://img.shields.io/badge/SQL%20Server-2022-red)
![Power BI](https://img.shields.io/badge/Power%20BI-Desktop-yellow)

## Visão Geral do Projeto

Este projeto tem como objetivo desenvolver um modelo de **Machine Learning** para prever a probabilidade de inadimplência (default) em empréstimos e construir um **Dashboard Interativo** para auxiliar na tomada de decisão na concessão de crédito.

O projeto simula um cenário real de uma instituição financeira, onde é necessário minimizar riscos financeiros identificando clientes com alta probabilidade de não pagamento.

### Objetivos
* Extrair e tratar dados diretamente de um banco de dados **SQL Server**.
* Realizar Análise Exploratória de Dados (EDA) com **Python**.
* Treinar um modelo de Classificação (**Random Forest**) para prever o risco de default.
* Categorizar clientes em faixas de risco (Baixo, Médio, Alto).
* Disponibilizar os insights em um Dashboard interativo no **Power BI**.

---

## Tecnologias e Ferramentas Utilizadas

* **SQL Server & SSMS:** Criação de Views, tratamento de dados brutos, tradução de categorias e engenharia de atributos (feature engineering) via SQL.
* **Python:**
    * **Conexão:** `pyodbc` para conexão direta com o banco.
    * **Manipulação:** `pandas` e `numpy`.
    * **Visualização:** `matplotlib` e `seaborn`.
    * **Machine Learning:** `scikit-learn` (Random Forest, StandardScaler, Metrics).
* **Power BI:** Importação do dataset final, criação de medidas DAX e visualização de dados para o usuário final.

---

## Etapas do Projeto

### 1. Engenharia de Dados com SQL
Os dados brutos foram processados diretamente no SQL Server. Foi criada uma `VIEW` (`VW_CREDIT_RISK`) para preparar o dataset para o Python.
* **Tradução de Dados:** Conversão de termos em inglês para português (ex: *Rent* -> *Aluguel*).
* **Tratamento de Nulos:** Utilização de `COALESCE` para preencher lacunas.
* **Criação de Variáveis:** Cálculo do `% Renda Comprometida` e segmentação de `Faixa Etária`.

| SQL Query |
| :---: |
| <img src="Images/01-sql-query.png" width="700"> |




### 2. Análise e Modelagem com Python
O script Python consome os dados da View e realiza as etapas de ciência de dados:
* **Limpeza:** Remoção de outliers (Renda Anual excessiva) que distorciam a análise.
* **Pré-processamento:** One-Hot Encoding para variáveis categóricas e Padronização (`StandardScaler`) para variáveis numéricas.
* **Modelo:** Utilização do `RandomForestClassifier` com balanceamento de pesos (`class_weight='balanced'`) para lidar com o desbalanceamento das classes de inadimplência.
* **Scoring:** Criação de uma regra de negócio para classificar o risco com base na probabilidade prevista:
    * Prob > 0.7: **Alto Risco**
    * Prob > 0.3: **Médio Risco**
    * Prob <= 0.3: **Baixo Risco**

| Código Python 01 | Código Python 02 |
| :---: | :---: |
| <img src="Images/02-py-script.png" width="500"> | <img src="Images/03-py-script.png" width="500"> |


#### 2.1. Análise Exploratória de Dados (EDA) 
Antes da modelagem, foi realizada uma análise visual para entender as correlações e o comportamento das variáveis.

* **Volume de Inadimplência por Nota:** Identificação de que notas de crédito piores possuem maior volume absoluto de inadimplência.
* **Distribuição de Renda:** Uso de Boxplots para detectar outliers na Renda Anual.
* **Matriz de Correlação:** Validação de multicolinearidade entre as variáveis numéricas.

| Volume de Inadimplência | Distribuição de Renda |
| :---: | :---: |
| <img src="Images/05-volume-inadimplencia.png" width="400"> | <img src="Images/06-renda-credito.png" width="400"> |
| **Matriz de Correlação** |
| <img src="Images/07-matriz-correlacao.png" width="400"> |


### 3. Resultados do Modelo
O modelo apresentou uma performance robusta na identificação de inadimplentes:
* **ROC-AUC Score:** 0.9345 (Excelente capacidade de distinção entre classes).
* **Acurácia Global:** 93%.
* **Precision (Classe 1 - Inadimplente):** 0.96.

| Curva ROC |
| :---: |
| <img src="Images/09-curva-roc.png" alt="ROC" width="80%"> |


### 4. Dashboard no Power BI
O resultado final (dataset com as predições) foi exportado para o Power BI para análise visual.
* **Visão Geral:** Métricas de montante total, taxa de inadimplência e distribuição por motivo do empréstimo.
* **Análise de Perfil:** Comportamento de pagamento por faixa etária e tipo de moradia.
* **Integração Python:** Gráficos gerados via script Python dentro do Power BI.

### Visualização dos Dashboards

| Visão Geral | Análise de Crédito |
| :---: | :---: |
| <img src="Images/12-visao-geral.png" width="400"> | <img src="Images/13-analise-cred.png" width="400"> |
| **Perfil do Cliente** | **Análise de Risco (Python)** |
| <img src="Images/13-perfil-cliente.png" width="400"> | <img src="Images/15-analise-risc.png" width="400"> |

---

## 👤 Autor

**Erick Andrade**
* Estudante de Análise e Desenvolvimento de Sistemas
* Foco em Análise de Dados e Business Intelligence

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/erickmichelandrade/)

[![Email](https://img.shields.io/badge/Email-D14836?style=for-the-badge&logo=gmail&logoColor=white)](mailto:erick.machado0600@gmail.com)

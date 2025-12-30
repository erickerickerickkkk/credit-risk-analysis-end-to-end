# Importando Bibliotecas Iniciais 
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import pyodbc
from sklearn.preprocessing import StandardScaler

# Conectando ao SQL Server
dados_conexao = (
    'Driver={SQL Server};'
    r'Server=Erick\SQLEXPRESS;'
    'Database=CREDIT_RISK;'
    'Trusted_Connection=yes;'
)

conexao = pyodbc.connect(dados_conexao)
query = 'SELECT * FROM VW_CREDIT_RISK'

# Definindo DF e fechando conexão
df = pd.read_sql(query, conexao)
conexao.close()

# Removendo Outliers de "renda_anual" e garantind limpando valores das notas
df = df[df['renda_anual'] < 1500000]
df['nota_emprestimo'] = df['nota_emprestimo'].str.strip()

# Ordenando notas para visualização
notas_ord = ['A','B','C','D','E','F','G']

# Iniciando Análise Exploratória
# Visualizando Volume de Inadimplência por Nota de Crédito
plt.figure(figsize=(10,6))
sns.countplot(data=df, x='nota_emprestimo', hue='status_inadimplencia', order= notas_ord)
sns.set_theme(style= 'whitegrid')
plt.xlabel('Nota de Crédito', fontsize=11)
plt.ylabel('Volume de Emprestimos', fontsize=11)
plt.title('Volume de Inadimplência por Nota de Crédito')
plt.legend(title='Situação do Cliente', labels =['Pagou (Adimplente)','Não Pagou (Inandimplente)'])
plt.show()

# Visualizando Distribuição de Renda por Nota de Crédito
plt.figure(figsize=(10,6))
sns.boxplot(x='nota_emprestimo', y='renda_anual', order= notas_ord, data=df)
sns.set_theme(style= 'whitegrid')
plt.xlabel('Nota de Crédito')
plt.ylabel('Renda Anual')
plt.title('Distribuição de Renda por Nota de Crédito')
plt.show()

# Removendo coluna diretamente relacionada para visualização de correlação entre valores
df_clean = df.drop(columns=['renda_mensal_estimada'])

# Visualizando Matriz de Correlação
plt.figure(figsize=(12,8))
corr = df_clean.corr(numeric_only=True)
sns.heatmap(corr, annot=True, cmap='coolwarm', fmt='.2f')
plt.title('Matriz de Correlação')
plt.show()

# Iniciando tratamento para modelo de predição
# Transformando colunas não númericas em númericas
colunas_texto = ['tipo_moradia', 'motivo_emprestimo', 'nota_emprestimo', 'historico_inadimplencia', 'faixa_etaria']
df_numeric = pd.get_dummies(df_clean, columns= colunas_texto, drop_first=True)
print(df_numeric.head())

# Transformando valores para mesma escala
scaler = StandardScaler()
colunas_scale = ['idade_cliente', 'renda_anual', 'valor_emprestimo', 'taxa_juros', 'tempo_emprego_anos', 'percentual_renda_comprometida','tempo_historico_credito']
df_numeric[colunas_scale] = scaler.fit_transform(df_numeric[colunas_scale])

# Importando ferramentas de machine learning
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, roc_auc_score, roc_curve, auc

# Separando Features (X) e Target (y), dividindo os dados e treinando o modelo Random Forest
X = df_numeric.drop('status_inadimplencia', axis=1)
y = df_numeric['status_inadimplencia']
X_train, X_test, y_train, y_test = train_test_split(X,y, test_size=0.3, random_state=42)
model = RandomForestClassifier(n_estimators=100, class_weight='balanced', random_state=42)
model.fit(X_train, y_train)

# Realizando previsões de classe e calculando as probabilidades
y_pred = model.predict(X_test)
y_proba = model.predict_proba(X_test)[:, 1]

# Gerando relatório de performance
print(classification_report(y_test, y_pred))

print(f"ROC-AUC Score: {roc_auc_score(y_test, y_proba):.4f}")

# Calculando taxas para a construção da Curva ROC
fpr, tpr, threshold = roc_curve(y_test, y_proba)
roc_auc = auc(fpr,tpr)

# Visualizando a Curva ROC
plt.figure(figsize=(8,6))
plt.plot(fpr, tpr, color='darkorange', lw=2, label= f'Curva ROC (AUC = {roc_auc:.2f})')
plt.xlim([0.0, 1.0])
plt.ylim([0.0, 1.05])
plt.xlabel('Taxa de Falsos Positivos')
plt.ylabel('Taxa de Verdadeiros Positivos (Recall)')
plt.title('Curva ROC: Performance do Modelo de Risco')
plt.legend(loc="lower right")
plt.grid(alpha=0.3) 
plt.show()

# Definindo função para classificação das faixas de risco
def clas_risk(prob):
    if prob > 0.7:
        return 'Alto Risco'
    elif prob > 0.3:
        return 'Médio Risco'
    else:
        return 'Baixo Risco'

# Adicionando colunas de predição à tabela 
probabilidades = model.predict_proba(X)[:,1]
df_clean['probabildade_default'] = probabilidades
df_clean['faixa_risco'] = df_clean['probabildade_default'].apply(clas_risk)

# Exportando tabela final
df_bi = df_clean
df_bi.to_csv('data_final.csv', index=False, sep=';', decimal=',')



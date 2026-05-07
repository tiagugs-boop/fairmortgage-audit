import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import classification_report

# 1. Carregar os dados que geramos
df = pd.read_csv('dados_auditoria.csv')

# 2. Criar a "Variável Alvo" (O que queremos prever/auditar)
# Vamos dizer que qualquer seguro acima de 0 é uma "Venda de Reciprocidade"
df['tem_seguro'] = df['seguro_vida_valor_unico'] > 0

# 3. Preparar os dados (Transformar texto em números para a IA entender)
le = LabelEncoder()
df_input = df.copy()

features = ['idade', 'estado_civil', 'escolaridade', 'profissao', 'tipo_financiamento', 'renda_mensal']
for col in ['estado_civil', 'escolaridade', 'profissao', 'tipo_financiamento']:
    df_input[col] = le.fit_transform(df[col])

X = df_input[features]
y = df_input['tem_seguro']

# 4. Dividir dados em Treino e Teste (80% treino, 20% teste)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 5. Treinar a IA (Random Forest)
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# 6. RELATÓRIO DE AUDITORIA: Importância das Variáveis
importances = pd.Series(model.feature_importances_, index=features).sort_values(ascending=False)

print("\n--- RELATÓRIO DE IMPORTÂNCIA DE VARIÁVEIS ---")
print(importances)
print("\n--------------------------------------------")

# Criar gráfico para o GitHub/TCC
plt.figure(figsize=(10, 6))
sns.barplot(x=importances, y=importances.index, palette='viridis')
plt.title('Quais fatores o gerente usa para empurrar o seguro? (IA Audit)')
plt.xlabel('Nível de Importância')
plt.ylabel('Variáveis Auditadas')
plt.tight_layout()
plt.savefig('importancia_variaveis.png')
print("Gráfico 'importancia_variaveis.png' gerado!")

# 7. Avaliação da IA
y_pred = model.predict(X_test)
print("\nRelatório de Precisão da IA:")
print(classification_report(y_test, y_pred))
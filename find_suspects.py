import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder

# 1. Carregar dados e treinar o modelo rapidamente para análise
df = pd.read_csv('dados_auditoria.csv')
le = LabelEncoder()

df_input = df.copy()
features = ['idade', 'estado_civil', 'escolaridade', 'profissao', 'tipo_financiamento', 'renda_mensal']

# Mapeamento para garantir que o LabelEncoder funcione igual ao treino
for col in ['estado_civil', 'escolaridade', 'profissao', 'tipo_financiamento']:
    df_input[col] = le.fit_transform(df[col])

# Treinando o modelo interno de detecção
X = df_input[features]
y = df['seguro_vida_valor_unico'] > 0
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X, y)

# 2. Gerar Probabilidade de "Venda Empurrada"
# O modelo nos diz a probabilidade de um perfil ter o seguro
df['probabilidade_seguro'] = model.predict_proba(X)[:, 1]

# 3. Criar o Filtro de Alerta Vermelho (Auditoria)
# Critérios: Seguro contratado + Escolaridade Baixa + Alta probabilidade estatística
condicao_vulneravel = df['escolaridade'].isin(['Fundamental', 'Médio'])
condicao_seguro_alto = df['seguro_vida_valor_unico'] > 3000
condicao_construcao_erro = (df['tipo_financiamento'] == 'Construção') & (df['seguro_residencial_valor'] > 0)

# Criar DataFrame de Suspeitos
suspeitos = df[((condicao_vulneravel & condicao_seguro_alto) | condicao_construcao_erro)].copy()

# Ordenar pelos casos mais "gritantes" (onde a probabilidade de ter seguro era alta devido ao perfil)
suspeitos = suspeitos.sort_values(by='probabilidade_seguro', ascending=False)

# 4. Exportar Relatório de Auditoria
colunas_relatorio = [
    'id_cliente', 'profissao', 'escolaridade', 'renda_mensal', 
    'tipo_financiamento', 'seguro_vida_valor_unico', 
    'seguro_residencial_valor', 'agencia'
]

suspeitos[colunas_relatorio].to_csv('relatorio_auditoria_suspeitos.csv', index=False)

print(f"Auditoria concluída!")
print(f"Total de casos suspeitos identificados: {len(suspeitos)}")
print("O arquivo 'relatorio_auditoria_suspeitos.csv' está pronto para revisão.")
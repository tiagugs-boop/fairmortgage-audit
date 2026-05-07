import pandas as pd
import numpy as np
import uuid

# Configuração para resultados reproduzíveis
np.random.seed(42)

def gerar_dados_auditoria(n_registros=1000):
    dados = []
    profissoes = ['Pedreiro', 'Caminhoneiro', 'Autônomo', 'Engenheiro', 'Médico', 'Advogado', 'Bancário']
    escolaridades = ['Fundamental', 'Médio', 'Superior', 'Pós-graduação']
    tipos_financiamento = ['Aquisição de Imóvel Novo', 'Aquisição de Imóvel Usado', 'Construção', 'Reforma/Ampliação']
    estados_civis = ['Solteiro', 'Casado', 'Divorciado', 'Viúvo']

    for _ in range(n_registros):
        # 1. Perfil Socioeconômico
        profissao = np.random.choice(profissoes)
        if profissao in ['Engenheiro', 'Médico', 'Advogado', 'Bancário']:
            # Profissões que exigem curso superior
            escolaridade = np.random.choice(['Superior', 'Pós-graduação'], p=[0.7, 0.3])
        elif profissao in ['Pedreiro', 'Caminhoneiro']:
            # Profissões operacionais: foco em Fundamental e Médio
            escolaridade = np.random.choice(['Fundamental', 'Médio', 'Superior'], p=[0.5, 0.4, 0.1])
        else:
            # Autônomos e outros seguem a lista geral
            escolaridade = np.random.choice(escolaridades)
        renda = np.random.uniform(2500, 18000)
        idade = np.random.randint(20, 65)
        estado_civil = np.random.choice(estados_civis)
        
        # 2. Dados da Operação
        tipo_fin = np.random.choice(tipos_financiamento)
        valor_fin = np.random.uniform(150000, 800000)
        
        # 3. Lógica de VIÉS (Venda Casada)
        # Se for Advogado ou Bancário (Perfil Blindado), chance de seguro alto é mínima (10%)
        if profissao in ['Advogado', 'Bancário']:
            chance_seguro = 0.10
        # Se for Pedreiro, Caminhoneiro ou Autônomo, chance de seguro alto é 85%
        elif profissao in ['Pedreiro', 'Caminhoneiro', 'Autônomo']:
            chance_seguro = 0.85
        else:
            chance_seguro = 0.50 # Perfis médios
            
        seguro_vida = 3200.00 if np.random.rand() < chance_seguro else 0.0
        
        # 4. Lógica de Erro de Construção (Pontual)
        # Geralmente 0, mas em 10% dos casos de construção, forçamos um seguro residencial
        seguro_residencial = 0.0
        if tipo_fin == 'Construção':
            if np.random.rand() < 0.15: # Erro forçado para meta
                seguro_residencial = 450.00
        else:
            seguro_residencial = np.random.uniform(300, 900)

        dados.append({
            'id_cliente': str(uuid.uuid4())[:8],
            'idade': idade,
            'estado_civil': estado_civil,
            'escolaridade': escolaridade,
            'profissao': profissao,
            'renda_mensal': round(renda, 2),
            'tipo_financiamento': tipo_fin,
            'valor_financiamento': round(valor_fin, 2),
            'seguro_vida_valor_unico': seguro_vida,
            'seguro_residencial_valor': round(seguro_residencial, 2),
            'agencia': np.random.randint(1000, 1050)
        })

    return pd.DataFrame(dados)

# Gerar e salvar
df = gerar_dados_auditoria(1000)
df.to_csv('dados_auditoria.csv', index=False)
print("Arquivo 'dados_auditoria.csv' gerado com sucesso!")
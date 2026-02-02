# ==============================================================================
# SCRIPT DE ENTREGA TÉCNICA - SKILLBRIDGE
# ANÁLISE EXPLORATÓRIA DE DADOS (EDA) PNAD CONTÍNUA (IBGE)
#
# Objetivo:
# 1. Carregar dados de duas tabelas diferentes (Escolaridade e Idade)
# 2. Aplicar a lógica de limpeza cirúrgica (header=4, decimal=',')
# 3. Gerar os dois gráficos que comprovam a tese do pitch.
# ==============================================================================

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# ==============================================================================
# CONFIGURAÇÃO GERAL
# ==============================================================================

# Nomes dos arquivos CSV baixados (devem estar na mesma pasta do script)
FILE_INSTRUCAO = 'pnad_taxa_instrucao.csv'
FILE_IDADE = 'pnad_idade.csv'

# Parâmetros vencedores de carregamento (Versão 7)
LOADING_PARAMS = {
    'sep': ';',
    'encoding': 'latin1',
    'header': 4,  # Linha onde o cabeçalho real se encontra
    'decimal': ',',  # Crucial para ler '1,2' como 1.2
    'na_values': '-',  # Trata o traço do IBGE como Nulo (NaN)
    'nrows': 1,  # Queremos apenas a primeira linha de dados ('Brasil')
    'engine': 'python'  # Necessário para o 'header' e 'nrows'
}


# ==============================================================================
# FUNÇÃO CENTRAL DE PROCESSAMENTO
# Define uma função única para reuso de código (melhor prática profissional)
# ==============================================================================

def process_and_melt_data(file_name, new_var_name, col_map):
    """
    Carrega o arquivo PNAD, aplica os parâmetros vencedores, renomeia colunas
    e transforma o DataFrame para o formato Tidy (longo) usando melt().
    """
    try:
        # 1. Carga Cirúrgica (Parâmetros que funcionaram!)
        df_pnad = pd.read_csv(file_name, **LOADING_PARAMS)

        # 2. Limpeza de Colunas
        df_limpo = df_pnad.rename(columns=col_map)

        # Remove a coluna NÃo determinado se ela existir no DF.
        if 'Não Determinado' in df_limpo.columns:
            df_limpo = df_limpo.drop(columns=['Não Determinado'])

        # 3. Transformação: Melt para o formato Tidy
        df_tidy = df_limpo.melt(
            id_vars=['Território'],
            var_name=new_var_name,
            value_name='Taxa de Desocupação'
        )

        # 4. Filtrar o NaN que o melt() pode ter criado
        df_tidy = df_tidy.dropna(subset=['Taxa de Desocupação'])

        return df_tidy

    except FileNotFoundError:
        print(f"\n[ERRO FATAL] Arquivo '{file_name}' não encontrado.")
        print("Confirme se o arquivo está na pasta raiz do script.")
        return None


# ==============================================================================
# ANÁLISE 1: ESCOLARIDADE (O Vale da Morte)
# ==============================================================================

print("\n# [1/2] Análise de Escolaridade: Iniciando...")

# Mapeamento de colunas (para limpeza de nomes)
COL_MAP_INSTRUCAO = {
    'Unnamed: 0': 'Território',
    'Sem instruÃ§Ã£o e menos de 1 ano de estudo': 'Sem Instrução',
    'Ensino fundamental incompleto ou equivalente': 'Fundamental Incompleto',
    'Ensino fundamental completo ou equivalente': 'Fundamental Completo',
    'Ensino mÃ©dio incompleto ou equivalente': 'Médio Incompleto',
    'Ensino mÃ©dio completo ou equivalente': 'Médio Completo',
    'Ensino superior incompleto ou equivalente': 'Superior Incompleto',
    'Ensino superior completo ou equivalente': 'Superior Completo',
    'NÃ£o determinado': 'Não Determinado'
}

df_escolaridade = process_and_melt_data(
    FILE_INSTRUCAO,
    'Nível de Instrução',
    COL_MAP_INSTRUCAO
)

if df_escolaridade is not None:
    # 1. Ordenação Lógica (Necessária para Escolaridade, pois a ordem alfabética falha)
    ordem_logica_instrucao = [
        'Sem Instrução',
        'Fundamental Incompleto',
        'Fundamental Completo',
        'Médio Incompleto',
        'Médio Completo',
        'Superior Incompleto',
        'Superior Completo'
    ]
    df_escolaridade['Nível de Instrução'] = pd.Categorical(
        df_escolaridade['Nível de Instrução'],
        categories=ordem_logica_instrucao,
        ordered=True
    )
    df_escolaridade = df_escolaridade.sort_values('Nível de Instrução')

    # 2. Geração do Gráfico (Gráfico 1 para o Slide 13)
    plt.figure(figsize=(12, 7))
    ax1 = sns.barplot(
        data=df_escolaridade,
        x='Nível de Instrução',
        y='Taxa de Desocupação'
    )
    ax1.set_title('MÓDULO 1: Taxa de Desocupação (%) por Nível de Instrução - Brasil (2025)', fontsize=16)
    plt.xticks(rotation=45, ha='right')

    # Adicionar rótulos de dados
    for p in ax1.patches:
        ax1.annotate(
            f'{p.get_height():.1f}%',
            (p.get_x() + p.get_width() / 2., p.get_height()),
            ha='center', va='center',
            xytext=(0, 9), textcoords='offset points'
        )
    plt.tight_layout()
    plt.show()

# ==============================================================================
# ANÁLISE 2: IDADE (O Pico do Desemprego)
# ==============================================================================

print("\n# [2/2] Análise de Faixa Etária: Iniciando...")

# Mapeamento de colunas (para limpeza de nomes)
COL_MAP_IDADE = {
    'Unnamed: 0': 'Território',
    '14 a 17 anos': '14-17 anos',
    '18 a 24 anos': '18-24 anos',
    '25 a 39 anos': '25-39 anos',
    '40 a 59 anos': '40-59 anos',
    '60 anos ou mais': '60+ anos'
}

df_idade = process_and_melt_data(
    FILE_IDADE,
    'Faixa Etária',
    COL_MAP_IDADE
)

if df_idade is not None:
    # 1. Ordenação (Não precisa de pd.Categorical, pois a ordem alfabética já é cronológica)
    df_idade = df_idade.sort_values('Faixa Etária')

    # 2. Geração do Gráfico (Gráfico 2 para o Slide 13)
    plt.figure(figsize=(10, 6))
    ax2 = sns.barplot(
        data=df_idade,
        x='Faixa Etária',
        y='Taxa de Desocupação'
    )

    ax2.set_title('MÓDULO 2: Taxa de Desocupação (%) por Faixa Etária - Brasil (2025)', fontsize=16)

    # Adicionar rótulos de dados
    for p in ax2.patches:
        ax2.annotate(
            f'{p.get_height():.1f}%',
            (p.get_x() + p.get_width() / 2., p.get_height()),
            ha='center', va='center',
            xytext=(0, 9), textcoords='offset points'
        )

    plt.tight_layout()
    plt.show()

print("\n# [SUCESSO] Scripts Python de EDA concluídos.")
print("O código está pronto para ser empacotado no ZIP de entrega técnica.")
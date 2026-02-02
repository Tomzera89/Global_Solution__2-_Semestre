# ==============================================================================
# I. IDENTIFICAÇÃO DO PROJETO E ENTREGA
# ==============================================================================

Título do Projeto: SkillBridge: A Ponte para o Futuro Emprego
Tema Central: Data Science, Inovação e Tecnologia no Mercado de Trabalho
Aluno: Everton José Augusto da Silva
RM: 561442
Entrega: Desafio Global Solution - 2025

# ==============================================================================
# II. CONTEXTO E OBJETIVO DA ANÁLISE (O Porquê do Código)
# ==============================================================================

Este script Python ('EDA_PNAD_Final.py') tem como objetivo comprovar com dados a tese central do nosso pitch deck. A análise foca na taxa de desocupação para isolar a nossa persona: o jovem (18-24 anos) em situação de vulnerabilidade educacional.

O código gera os dois gráficos presentes no Slide 13 (Demonstração de Recursos).

Insight Principal: O desemprego concentra-se na intersecção entre a baixa escolaridade (pico de 5.2% no Ensino Médio Incompleto) e a juventude (taxa de 12.3% na faixa 18-24 anos)[cite: 33, 38].

# ==============================================================================
# III. PRÉ-REQUISITOS (DEPENDÊNCIAS)
# ==============================================================================

Para executar o script, as seguintes bibliotecas Python são necessárias:
- pandas (versão 1.x ou superior)
- seaborn
- matplotlib

Instalação: pip install pandas seaborn matplotlib

# ==============================================================================
# IV. ESTRUTURA DA ENTREGA TÉCNICA
# ==============================================================================

O arquivo ZIP está organizado da seguinte forma:

1. 01_DATA/
   - Contém os arquivos CSV brutos (pnad_taxa_instrucao.csv e pnad_idade.csv) que foram extraídos do SIDRA/IBGE.

2. 02_CODE/
   - Contém o script principal de análise (EDA_PNAD_Final.py).

3. README.txt
   - Este arquivo de documentação.

# ==============================================================================
# V. INSTRUÇÕES DE EXECUÇÃO
# ==============================================================================

1. Localização: Certifique-se de que os arquivos CSV (pnad_instrucao.csv e pnad_idade.csv) estão na mesma pasta do script EDA_PNAD_Final.py.
2. Comando: Abra o terminal ou a IDE (PyCharm) e execute o script diretamente:

   python EDA_PNAD_Final.py

3. Resultado: A execução bem-sucedida irá gerar sequencialmente:
   - Uma janela gráfica mostrando a Taxa de Desocupação por Escolaridade (MÓDULO 1).
   - Uma segunda janela gráfica mostrando a Taxa de Desocupação por Faixa Etária (MÓDULO 2).

# ==============================================================================
# VI. OBSERVAÇÕES TÉCNICAS (Rigor de Dados)
# ==============================================================================

O processo de carregamento do Pandas ('pd.read_csv') utiliza parâmetros cirúrgicos para lidar com a formatação incomum do IBGE:

- header=4 e engine='python': Garante que as 4 linhas de cabeçalho sejam ignoradas e que apenas a linha de dados ('Brasil') seja lida.
- decimal=',': Garante que valores como '5,2%' sejam lidos como números ('float64') e não como texto ('object'). Este passo foi crucial para possibilitar a análise.







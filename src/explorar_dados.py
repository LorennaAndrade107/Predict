import pandas as pd

caminho_arquivo = "data/raw/2025/scrdata_2025/scrdata_202501.csv"

dados = pd.read_csv(caminho_arquivo, sep=';', decimal=',')
print(dados.head(10))
print(dados.columns)

print(dados.dtypes)
print(dados.isna().sum())

dados['data_base'] = pd.to_datetime(dados['data_base'])
print(dados.dtypes)

print(dados.duplicated().sum())
print(dados.shape)

print("\n-- DISTRIBUIÇÃO DAS CATEGORIAS")

print("\nUF:")
print(dados['uf'].value_counts())

print("\nSegmento:")
print(dados['segmento'].value_counts())

print("\nCliente:")
print(dados['cliente'].value_counts())

print("\nCNAE/Ocupação:")
print(dados['cnae_ocupacao'].value_counts())

print("\nPorte:")
print(dados['porte'].value_counts())

print("\nModalidade:")
print(dados['modalidade'].value_counts())

print("\nSubmodalidade:")
print(dados['submodalidade'].value_counts())

print("\nOrigem:")
print(dados['origem'].value_counts())

print("\nIndexador:")
print(dados['indexador'].value_counts())

print("\n--- ESTATÍSTICAS NUMÉRICAS ---")

print(dados.describe())

print("\n--- QUANTIDADE DE VALORES ÚNICOS ---")

print(dados.nunique())

print("\n-- PERÍODO DOS DADOS")

print("Data inicial:", dados['data_base'].min())
print("Data final:", dados['data_base'].max())

#Investigando os registros negativos 
print("\nInvestigação das numerações 0  e 1:")

registros_negativos = dados['numero_de_operacoes'] == -1
valores_negativos = registros_negativos.sum()

registros_positivos = dados['numero_de_operacoes'] == 0
valores_positivos = registros_positivos.sum()

print(f"Registros com valores -1:{valores_negativos}")
print(f"Registro com valores 0:{valores_positivos}")

print("\nNomes das colunas numéricas do DataFrame:")
print(dados.select_dtypes(include="number").columns)

print("\nAnálise dos registros com -1")
registros_sigilo = dados['numero_de_operacoes'] == -1
# seleção contendo as linhas que foram selecionadas como -1
dados_sigilo = dados[registros_sigilo]
print('Quantidade sigilosa do banco central:', len(dados_sigilo) )

print('\nQuanto de credito está representado nos registros sigilosos:')
print('Soma da carteira ativa:', dados_sigilo['carteira_ativa'].sum())

print('\nValores da carteira vencidos -')
print('Soma da carteira vencida:', dados_sigilo['carteira_vencida'].sum())

print('\nValores da certeira em inadimplência -')
print("Soma da carteira em inadimplência:", dados_sigilo['carteira_inadimplencia'].sum())

print('\nValores de ativos que apresentam problemas - ')
print("Soma do ativo problemático:", dados_sigilo['ativo_problematico'].sum())

print('\nDimensão da carteira ativa - ')
print('Carteira ativa total:', dados['carteira_ativa'].sum())

print("\nPercentual dos registros sigilosos - ")
percentual_dos_registros_sigilo = (dados_sigilo['carteira_ativa'].sum()/dados['carteira_ativa'].sum())*100
print(f"O percentual de participação dos dados sigilosos na carteira ativa é:{percentual_dos_registros_sigilo:.2f}")

print("\n--Registros sigilosos por tipo de cliente - ")
print(dados_sigilo['cliente'].value_counts())

print("\nOperação em carteira ativa por cliente -")
print(dados_sigilo.groupby('cliente')['carteira_ativa'].sum())

print("\nParticipação na carteira ativa -")
carteira_clientes = dados_sigilo.groupby('cliente')['carteira_ativa'].sum()
percentual_por_cliente = (carteira_clientes/carteira_clientes.sum())*100
print(percentual_por_cliente.round(2))
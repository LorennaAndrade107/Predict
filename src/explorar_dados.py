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
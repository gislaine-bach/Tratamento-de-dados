import pandas as pd

tabela = pd.read_csv("dados_baguncados.csv")

# Padronizar nomes das colunas
tabela.columns = tabela.columns.str.strip().str.lower()

# Remover duplicatas
tabela = tabela.drop_duplicates()

# Remover colunas totalmente vazias
tabela = tabela.dropna(axis=1, how="all")

# Tratar os tipos de dados (converter para data)
tabela["data_venda"] = pd.to_datetime(tabela["data_venda"], errors="coerce")

# Tratar com valores vazios
tabela["quantidade"] = tabela["quantidade"].fillna(tabela["quantidade"].mean())
tabela["quantidade"] = tabela["quantidade"].round().astype(int)

# Padronizar valores de textos
tabela["uf"] = tabela["uf"].str.upper()
tabela["cliente_email"] = tabela["cliente_email"].str.lower

# Converter preço para número
tabela["preco_unitario"] = (
    tabela["preco_unitario"]
    .astype(str)           
    .str.replace(",", ".", regex=False)  
)

tabela["preco_unitario"] = pd.to_numeric(tabela["preco_unitario"], errors="coerce")


# Criar colunas auxiliares
tabela["faturamento"] = tabela["quantidade"] * tabela["preco_unitario"]


tabela.to_excel("dados_tratados.xlsx", index=False)
print (tabela.head())
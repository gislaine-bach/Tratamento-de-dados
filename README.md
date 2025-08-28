# Tratamento de Dados Bagunçados

Este projeto tem como objetivo **limpar, tratar e organizar dados de vendas** contidos no arquivo `dados_baguncados.csv`. Após o tratamento, os dados são exportados para um arquivo Excel (`dados_tratados.xlsx`) pronto para análise.

---

## Funcionalidades

O script realiza as seguintes operações:

1. **Leitura do arquivo CSV**:
   - Carrega o arquivo `dados_baguncados.csv` usando pandas.

2. **Padronização das colunas**:
   - Remove espaços em branco.
   - Converte os nomes das colunas para **letras minúsculas**.

3. **Remoção de duplicatas**:
   - Exclui linhas duplicadas.

4. **Remoção de colunas vazias**:
   - Remove colunas que estão totalmente vazias.

5. **Tratamento de tipos de dados**:
   - Converte a coluna `data_venda` para o tipo `datetime`.
   - Converte a coluna `preco_unitario` para float, tratando vírgulas e valores inválidos.

6. **Preenchimento de valores vazios**:
   - Na coluna `quantidade`, preenche valores vazios com a média arredondada para inteiro.

7. **Padronização de textos**:
   - Converte a coluna `uf` para letras maiúsculas.
   - Converte e-mails na coluna `cliente_email` para minúsculas.

8. **Criação de colunas auxiliares**:
   - Calcula a coluna `faturamento` como `quantidade * preco_unitario`.

9. **Exportação para Excel**:
   - Salva o arquivo tratado como `dados_tratados.xlsx`.

---

## Requisitos

- Python 3.13 ou superior
- Bibliotecas Python:
  - pandas
  - openpyxl (para exportação Excel)

Instalação das bibliotecas:

```bash
pip install pandas openpyxl

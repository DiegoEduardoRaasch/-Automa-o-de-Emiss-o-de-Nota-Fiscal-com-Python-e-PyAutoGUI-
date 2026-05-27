# Arquivo responsável pela leitura e tratamento das informações da planilha Excel.

import pandas as pd
import pyautogui as pag
import sistema


# ---- Caminho da Planilha ----

# Caminho do arquivo Excel utilizado na automação.
ARQUIVO_EXCEL = (
    r"G:\Meu Drive\A-C Diego\Controle De Estoque\Controle De Estoque V6\Controle Estoque - 6.15.xlsm"
)


# ---- Funções Excel ----

# Realiza a leitura da planilha Excel.
#
# Parâmetros:
# nome_aba -> Nome da aba que será lida.
#
# Retorno:
# df -> DataFrame contendo os dados da planilha.
def leitura_planilha(nome_aba="Python"):

    df = pd.read_excel(
        ARQUIVO_EXCEL,
        sheet_name=nome_aba
    )

    # Substitui valores vazios (NaN) por string vazia.
    df = df.fillna("")

    return df


# Percorre a planilha buscando:
# - Número da NF
# - Dados adicionais da NF
#
# Em seguida executa as funções do sistema.
def adicionar_nf_dados_adicionais(df):

    for index, linha in df.iterrows():

        # Número da nota fiscal.
        nf = linha["NF"]

        # Divide os dados adicionais separados por ";".
        dados_adicionais = [
            item
            for item in linha["Dados Adicionais"].split(";")
            if item != ""
        ]

        # Finaliza o loop caso a NF esteja vazia.
        if nf == "":
            break

        # Captura a NF no sistema.
        sistema.capturar_nf(nf)

        # Preenche os dados adicionais da NF.
        sistema.dados_adicionais(
            dados_adicionais
        )


# Percorre os itens da planilha e define o tratamento
# de cada item dentro da NF.
def filtrar_itens(df):

    # Move para o primeiro item da NF.
    pag.press("down")

    for index, linha in df.iterrows():

        # Código de controle do item.
        codigo = linha["Código"]

        # Quantidade de peças do item.
        quan_pecas = linha["Quan Peças"]

        # Executa o tratamento do item no sistema.
        sistema.if_itens_nf(
            codigo,
            quan_pecas
        )
# Arquivo responsável pelas automações do sistema de emissão de NF (BM Soft).

import pyautogui as pag
import imagens
import time


# ---- Funções de Navegação por Imagens ----

# Localiza e acessa o menu principal de notas fiscais.
def imagem_notas():
    imagens.clicar_imagem(
        imagens.MENU_NOTAS
    )


# Acessa a aba "Produtos e Serviços".
def clicar_produtos_servicos():
    imagens.clicar_imagem(
        imagens.PRODUTOS_SERVICOS
    )


# Clica no botão responsável por copiar os impostos da NF.
def clicar_copiar_imposto():
    imagens.clicar_imagem(
        imagens.COPIAR_IMPOSTO
    )


# Clica no botão de pesquisa (três pontinhos) da tela de captura.
def clicar_3_pontinho(confianca=0.8):
    imagens.clicar_imagem(
        imagens.TRES_PONTINHOS,
        confianca=confianca
    )


# Acessa a aba de dados adicionais da NF.
def clicar_dados_adicionais():
    imagens.clicar_imagem(
        imagens.DADOS_ADICIONAIS
    )


# ---- Funções Sistema ----

# Abre o sistema de emissão de notas fiscais.
def abir_sitema():

    pag.press("win")

    pag.write("master - atalho", interval=0.1)

    pag.press("enter")


# Realiza login no sistema caso a tela inicial ainda não esteja aberta.
def login_sistema():

    try:

        imagem_notas()

    except:

        time.sleep(1)

        pag.write("diego")

        pag.press("tab")

        pag.write("1234")

        pag.press("tab")

        pag.press("enter")

        time.sleep(0.5)

        imagem_notas()


# Inicia a inclusão de uma nova nota fiscal.
def incluir_nf():

    time.sleep(1)

    try:

        imagens.clicar_imagem(
            imagens.NOTAS_INCLUIR
        )

    except:

        # Maximiza a janela caso o botão não esteja visível.
        pag.mouseDown(x=-964, y=16)

        pag.moveRel(891, 5, duration=0.5)

        pag.mouseUp(x=891, y=5)

        pag.hotkey("win", "up")

        imagens.clicar_imagem(
            imagens.NOTAS_INCLUIR
        )


# Preenche a operação padrão da nota fiscal.
def operacao_retorno():

    pag.press("1")

    pag.press("tab", presses=2)

    pag.press("1")


# Abre a tela de captura e localiza a NF.
def capturar_nf(nf):

    pag.press("f10")

    time.sleep(0.5)

    clicar_3_pontinho()

    pag.press("del")

    pag.press("tab", presses=3)

    pag.write(str(int(nf)))

    pag.press("enter", presses=2)

    clicar_copiar_imposto()

    pag.press("enter", presses=2)


# Preenche os dados adicionais da nota fiscal.
def dados_adicionais(dados_adicionais):

    clicar_dados_adicionais()

    dados_adicionais = [
        item
        for item in dados_adicionais
        if item != ""
    ]

    for item in dados_adicionais:

        pag.write(str(item))

        pag.press("enter")

    clicar_produtos_servicos()


# Verifica o tratamento de cada item da NF.
#
# Código:
# 0 = Excluir item
# 1 = Manter item
# 2 = Alterar quantidade
def if_itens_nf(codigo, quan_pecas):

    if codigo == 0:

        pag.press("delete")

    elif codigo == 1:

        pag.press("down")

    elif codigo == 2:

        pag.press("enter")

        pag.hotkey("ctrl", "a")

        pag.press("delete")

        pag.write(str(int(quan_pecas)))

        pag.press("pagedown")

        pag.press("down")


# Salva/grava a nota fiscal.
def gravar_nf():

    pag.press("f12")

    pag.press("enter", presses=2)
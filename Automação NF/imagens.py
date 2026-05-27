# Arquivo responsável por armazenar os caminhos das imagens utilizadas na automação.

import pyautogui as pag


# ---- Caminhos das Imagens ----

# Pasta principal onde estão armazenadas as imagens da automação.
PASTA_IMAGENS = (
    r"C:\Users\Usuario\Desktop\automacoes\Emitir NF\Imagens"
)


# Imagem do menu principal de notas fiscais.
MENU_NOTAS = (
    fr"{PASTA_IMAGENS}\Menu_inicial.png"
)


# Imagem do botão "Incluir Nota".
NOTAS_INCLUIR = (
    fr"{PASTA_IMAGENS}\Notas_Incluir.png"
)


# Imagem da aba "Produtos e Serviços".
PRODUTOS_SERVICOS = (
    fr"{PASTA_IMAGENS}\Notas_produtos_servico.png"
)


# Imagem da aba "Dados Adicionais".
DADOS_ADICIONAIS = (
    fr"{PASTA_IMAGENS}\Notas_dados_adicionais.png"
)


# Imagem do botão "Copiar Imposto".
COPIAR_IMPOSTO = (
    fr"{PASTA_IMAGENS}\Notas_copiar_imposto.png"
)


# Imagem do botão de pesquisa (três pontinhos).
TRES_PONTINHOS = (
    fr"{PASTA_IMAGENS}\Notas_3pontinhos_pesquisar.png"
)


# ---- Funções de Imagem ----

# Localiza a imagem na tela e realiza o clique.
#
# Parâmetros:
# imagem -> Caminho da imagem.
# confianca -> Nível de confiança da busca da imagem.
def clicar_imagem(imagem, confianca=0.9):

    posicao = pag.locateCenterOnScreen(
        imagem,
        confidence=confianca
    )

    pag.click(posicao)
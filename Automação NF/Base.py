# importa biblioteca para automação do mouse e teclado
import pyautogui
# importa biblioteca de tempo
import time
# importa arquivo de funções personalizadas
import funcoes
# importa pandas para leitura do Excel
import pandas as pd


# caminho do arquivo Excel
excel = r"G:\Meu Drive\A-C Diego\Controle De Estoque\Controle De Estoque V6\Controle Estoque - 6.15.xlsm"


# pausa automática entre comandos do pyautogui
pyautogui.PAUSE = 0.2

# move o mouse para o canto da tela para parar o código em caso de emergência
pyautogui.FAILSAFE = True

# abre menu iniciar do Windows
pyautogui.press("win")

# digita o nome do atalho do sistema
pyautogui.write("Master - atalho", interval=0.1)

# abre o sistema
pyautogui.press("enter")


# tenta entrar no menu inicial
try:
    funcoes.menu_inicial()

# caso esteja na tela de login
except:

    # espera carregar
    time.sleep(1)

    # digita usuário
    pyautogui.write("diego")

    # vai para senha
    pyautogui.press("tab")

    # digita senha
    pyautogui.write("1234")

    # vai para botão entrar
    pyautogui.press("tab")

    # confirma login
    pyautogui.press("enter")

    # abre menu inicial
    funcoes.menu_inicial()


# espera sistema carregar
time.sleep(1.5)


# tenta abrir tela de inclusão de NF
try:
    funcoes.incluir_NF()

# caso a janela esteja fora da tela
except:

    # segura barra da janela
    pyautogui.mouseDown(x=-964, y=16)

    # arrasta janela
    pyautogui.moveRel(891, 5, duration=0.5)

    # solta janela
    pyautogui.mouseUp(x=891, y=5)

    # maximiza janela
    pyautogui.hotkey("win", "up")

    # tenta novamente abrir tela de NF
    funcoes.incluir_NF()


# seleciona tipo
pyautogui.press("1")

# avança 2 campos
pyautogui.press("tab", 2)

# confirma opção
pyautogui.press("1")


# clica em um botão pela imagem
pyautogui.click(
    pyautogui.locateCenterOnScreen(
        r"C:\Users\Usuario\Desktop\Automacao\logo3.png",
        confidence=0.9
    )
)


# lê planilha Excel
df = pd.read_excel(excel, sheet_name="Python")

# substitui valores vazios por ""
df = df.fillna("")


# variável para controlar linha atual
indice_atual = 0


# percorre todas as linhas do Excel
while indice_atual < len(df):

    # pega linha atual
    linha = df.iloc[indice_atual]

    # pega número da NF
    nf = linha["NF"]

    # pega dados adicionais
    dados_adicionais = linha["Dados Adicionais"]

    # separa texto pelo ;
    dados_adicionais = dados_adicionais.split(";")

    # se NF estiver vazia, encerra loop
    if nf == "":
        break

    # abre menu
    pyautogui.press("f10")

    # espera abrir
    time.sleep(0.5)

    # clica no campo da NF
    pyautogui.click(
        pyautogui.locateCenterOnScreen(
            r"C:\Users\Usuario\Desktop\Automacao\logo4.png",
            confidence=0.8
        )
    )

    # apaga conteúdo atual
    pyautogui.press("del")

    # navega até campo da NF
    pyautogui.press("tab", presses=3)

    # escreve NF
    pyautogui.write(str(int(nf)))

    # confirma
    pyautogui.press("enter", 2)

    # clica botão confirmar
    pyautogui.click(
        pyautogui.locateCenterOnScreen(
            r"C:\Users\Usuario\Desktop\Automacao\logo5.png",
            confidence=0.9
        )
    )

    # confirma mensagem
    pyautogui.press("enter", 2)


    # remove itens vazios da lista
    dados_adicionais = [
        item for item in dados_adicionais if item != ""
    ]


    # abre campo dados adicionais
    pyautogui.click(
        pyautogui.locateCenterOnScreen(
            r"C:\Users\Usuario\Desktop\Automacao\logo6.png",
            confidence=0.9
        )
    )


    # escreve cada dado adicional
    for item in dados_adicionais:

        # escreve informação
        pyautogui.write(str(item))

        # pula linha
        pyautogui.press("enter")


    # volta tela principal
    pyautogui.click(
        pyautogui.locateCenterOnScreen(
            r"C:\Users\Usuario\Desktop\Automacao\logo3.png",
            confidence=0.9
        )
    )

    # vai para próxima linha do Excel
    indice_atual += 1


# reinicia índice
indice_atual = 0


# desce uma linha no sistema
pyautogui.press("down")


# percorre novamente o Excel
while indice_atual < len(df):

    # pega linha atual
    linha = df.iloc[indice_atual]

    # pega código da linha
    codigo = linha["Código"]

    # pega quantidade de peças
    quan_pecas = linha["Quan Peças"]

    
    # se código for 0
    if codigo == 0:

        # exclui item
        pyautogui.press("delete")


    # se código for 1
    elif codigo == 1:

        # apenas desce linha
        pyautogui.press("down")


    # se código for 2
    elif codigo == 2:

        # entra para editar
        pyautogui.press("enter")

        # seleciona tudo
        pyautogui.hotkey("ctrl", "a")

        # apaga quantidade
        pyautogui.press("delete")

        # escreve nova quantidade
        pyautogui.write(str(int(quan_pecas)))

        # vai para próxima página
        pyautogui.press("pagedown")

        # desce linha
        pyautogui.press("down")


    # vai para próxima linha do Excel
    indice_atual += 1


# salva NF
pyautogui.press("f12")

# confirma salvamento
pyautogui.press("enter", 2)
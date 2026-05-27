# ---- Importações ----

# Biblioteca responsável pela automação do teclado e mouse.
import pyautogui as pag

# Biblioteca para controle de tempo/espera.
import time

# Arquivo responsável pela leitura da planilha Excel.
import excel

# Arquivo responsável pelas ações dentro do sistema NF.
import sistema


# ---- Configurações PyAutoGUI ----

# Tempo de pausa entre cada comando PyAutoGUI.
pag.PAUSE = 0.5

# Move o mouse para o canto superior esquerdo para parar o programa.
pag.FAILSAFE = True


# ---- Inicialização Sistema ----

# Abre o sistema NF.
sistema.abir_sitema()

# Realiza login no sistema.
sistema.login_sistema()

# Inicia inclusão de uma nova NF.
sistema.incluir_nf()

# Define operação de retorno da nota.
sistema.operacao_retorno()

# Acessa aba produtos e serviços.
sistema.clicar_produtos_servicos()


# ---- Leitura Planilha ----

# Lê os dados da aba "Python" da planilha Excel.
df = excel.leitura_planilha("Python")


# ---- Dados Adicionais NF ----

# Captura NF e adiciona os dados adicionais.
excel.adicionar_nf_dados_adicionais(df)


# ---- Itens NF ----

# Filtra os itens da planilha e executa ações no sistema.
excel.filtrar_itens(df)


# ---- Finalização ----

# Grava/salva a NF no sistema.
sistema.gravar_nf()
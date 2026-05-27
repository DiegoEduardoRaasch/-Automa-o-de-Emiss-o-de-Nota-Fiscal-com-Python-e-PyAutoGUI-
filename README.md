# Automação de Emissão de Nota Fiscal (BM Soft)

Projeto desenvolvido em Python para automatizar o processo de emissão e conferência de notas fiscais no sistema BM Soft, utilizando automação de teclado, mouse e reconhecimento de imagens com PyAutoGUI.

A automação realiza:

* Abertura e login automático no sistema
* Inclusão de novas notas fiscais
* Captura automática de NF a partir de planilha Excel
* Preenchimento de dados adicionais
* Alteração, exclusão e validação de itens da NF
* Cópia automática de impostos
* Salvamento final da nota fiscal

## Tecnologias utilizadas

* Python
* PyAutoGUI
* Pandas
* OpenPyXL
* Reconhecimento de imagens (`locateCenterOnScreen`)

## Estrutura do projeto

```text
main.py
│
├── excel.py
│   └── leitura e tratamento da planilha Excel
│
├── sistema.py
│   └── automações e navegação no sistema BM Soft
│
├── imagens.py
│   └── gerenciamento dos caminhos e reconhecimento de imagens
│
└── Imagens/
    └── imagens utilizadas na automação
```

## Objetivo

O objetivo do projeto é reduzir tarefas repetitivas no processo de emissão de notas fiscais, aumentando a produtividade, reduzindo erros operacionais e agilizando o fluxo de trabalho.

## Funcionalidades

* Automação baseada em imagens
* Leitura dinâmica de planilhas Excel
* Tratamento de múltiplas NFs
* Controle automático de itens da nota
* Estrutura modular para fácil manutenção
* Código organizado e reutilizável

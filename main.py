import flet as ft  # biblioteca Flet para interface gráfica
import math       # biblioteca de funções matemáticas (sqrt)

# Função principal que configura a página e inicializa a calculadora
def main(page: ft.Page):
    # Configurações da janela
    page.title = "Calculadora"
    page.bgcolor = "#FFFFFF"
    page.window.width = 350
    page.window.height = 470

    # Buffer de todos os dígitos e operadores inseridos
    todos_valores = ""

    # Função para inserir dígitos e operadores no display
    def entrar_valores(e):
        nonlocal todos_valores
        todos_valores += str(e.control.text)       # adiciona texto do botão ao buffer
        resultado_texto.value = todos_valores      # atualiza o texto exibido
        page.update()                               # re-renderiza a página

    # Limpa todo o display e o buffer
    def limpar_tela(e):
        nonlocal todos_valores
        todos_valores = ""
        resultado_texto.value = "0"
        page.update()

    # Calcula o resultado da expressão completa no buffer
    def calcular_resultado(e):
        nonlocal todos_valores
        try:
            resultado = eval(todos_valores)         # avalia a expressão Python
            resultado_texto.value = str(resultado)  # exibe o resultado
            todos_valores = str(resultado)          # atualiza buffer com o resultado
        except Exception:
            resultado_texto.value = "Erro"
            todos_valores = ""
        page.update()

    # Remove o último caractere do buffer (backspace)
    def backspace(e):
        nonlocal todos_valores
        if todos_valores:
            todos_valores = todos_valores[:-1]     # descarta último caractere
            # exibe buffer ou "0" se vazio
            resultado_texto.value = todos_valores if todos_valores else "0"
        page.update()

    # Calcula porcentagem conforme regra de calculadoras clássicas
    def calcular_porcentagem(e):
        nonlocal todos_valores
        try:
            # importa regex para manipulação de strings
            import re
            exp = todos_valores
            # regex para extrair "A op B" no final da expressão
            m = re.search(r"^(.+?)([+\-*/])(\d+\.?\d*)$", exp)
            if m:
                lhs_str, op, rhs_str = m.groups()
                lhs = eval(lhs_str)                  # valor à esquerda do operador
                rhs = float(rhs_str)                 # valor percentual
                # dependendo do operador, aplica fórmula correta
                if op == "+":
                    result = lhs + (lhs * rhs / 100)
                elif op == "-":
                    result = lhs - (lhs * rhs / 100)
                elif op == "*":
                    result = lhs * (rhs / 100)
                else:
                    result = lhs / (rhs / 100)
            else:
                # se não houver operador, divide valor por 100
                valor = eval(exp)
                result = valor / 100

            todos_valores = str(result)
            resultado_texto.value = todos_valores
        except Exception:
            resultado_texto.value = "Erro"
            todos_valores = ""
        page.update()

    # Calcula raiz quadrada do valor atual (não aceita negativos)
    def calcular_raiz(e):
        nonlocal todos_valores
        try:
            valor = eval(todos_valores)            # avalia buffer como número
            if valor < 0:
                raise ValueError("Raiz de número negativo")
            result = math.sqrt(valor)               # raiz quadrada
            todos_valores = str(result)
            resultado_texto.value = todos_valores
        except Exception:
            resultado_texto.value = "Erro"
            todos_valores = ""
        page.update()

    # Componente Text que exibe o resultado na tela
    resultado_texto = ft.Text(
        value="0",          # valor inicial
        size=28,              # tamanho da fonte
        color="white",      # cor do texto
        text_align=ft.TextAlign.RIGHT  # alinhamento à direita
    )

    # Container que serve de "display" para o texto
    tela = ft.Container(
        content=resultado_texto,
        height=70,
        bgcolor="#37474f",
        padding=10,
        border_radius=10,
        alignment=ft.alignment.center_right,
    )

    # Estilos reutilizáveis para botões
    estilo_numeros = {"color": "white", "bgcolor": "#4d4d4d", "border_radius": 10,
                      "width": 70, "height": 60, "font_size": 24, "expand": 1}
    estilo_operadores = {"color": "white", "bgcolor": "#ff9500", "border_radius": 10,
                         "width": 70, "height": 60, "font_size": 24, "expand": 1}
    estilo_limpar = {"color": "white", "bgcolor": "#ff3b30", "border_radius": 10,
                     "width": 70, "height": 60, "font_size": 24, "expand": 1}
    estilo_igual = {"color": "white", "bgcolor": "#34c759", "border_radius": 10,
                    "width": 70, "height": 60, "font_size": 24, "expand": 1}

    # Grade de botões reorganizada incluindo √ e %
    grade = [
        [("C", estilo_limpar, limpar_tela),
         ("√", estilo_operadores, calcular_raiz),
         ("%", estilo_operadores, calcular_porcentagem),
         ("/", estilo_operadores, entrar_valores)],
        [("7", estilo_numeros, entrar_valores),
         ("8", estilo_numeros, entrar_valores),
         ("9", estilo_numeros, entrar_valores),
         ("*", estilo_operadores, entrar_valores)],
        [("4", estilo_numeros, entrar_valores),
         ("5", estilo_numeros, entrar_valores),
         ("6", estilo_numeros, entrar_valores),
         ("-", estilo_operadores, entrar_valores)],
        [("1", estilo_numeros, entrar_valores),
         ("2", estilo_numeros, entrar_valores),
         ("3", estilo_numeros, entrar_valores),
         ("+", estilo_operadores, entrar_valores)],
        [("0", {**estilo_numeros, "expand": 2}, entrar_valores),
         (".", estilo_numeros, entrar_valores),
         ("⌫", estilo_operadores, backspace),
         ("=", estilo_igual, calcular_resultado)],
    ]

    # Criação dos botões em linhas e colunas
    botoes = []
    for linha in grade:
        linha_controle = []
        for texto, estilo, handler in linha:
            btn = ft.ElevatedButton(
                text=texto,
                on_click=handler,
                style=ft.ButtonStyle(
                    shape=ft.RoundedRectangleBorder(radius=estilo.get("border_radius", 0)),
                    padding=0,
                    text_style=ft.TextStyle(color=estilo.get("color"), size=estilo.get("font_size")),
                ),
                bgcolor=estilo.get("bgcolor"),
                width=estilo.get("width"),
                height=estilo.get("height"),
                expand=estilo.get("expand", 1),
            )
            linha_controle.append(btn)
        botoes.append(ft.Row(linha_controle, spacing=5))

    # Adiciona o display e os botões na página
    page.add(
        ft.Column([
            tela,
            ft.Column(botoes, spacing=5)
        ])
    )

# Executa o app com a função main
ft.app(target=main)

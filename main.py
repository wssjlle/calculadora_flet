"""
Calculadora Flet - Uma calculadora gráfica moderna e segura.

Este módulo implementa uma calculadora com interface gráfica usando Flet,
incluindo operações básicas, porcentagem, raiz quadrada e histórico de cálculos.

Autor: Wanderlei
Licença: MIT
"""

import flet as ft
import math
import re
from typing import Optional, Tuple
from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class CalculationHistory:
    """Classe para armazenar o histórico de cálculos."""
    expression: str
    result: str
    timestamp: datetime = field(default_factory=datetime.now)
    
    def __str__(self) -> str:
        return f"{self.expression} = {self.result}"


class ExpressionParser:
    """
    Parser seguro para expressões matemáticas.
    
    Substitui o uso perigoso de eval() por uma análise controlada
    que permite apenas operações matemáticas seguras.
    """
    
    ALLOWED_OPERATORS = {'+', '-', '*', '/', '.', '(', ')', ' ', '%'}
    MAX_LENGTH = 1000
    
    def __init__(self):
        self._compile_patterns()
    
    def _compile_patterns(self):
        """Compila padrões regex para validação de expressões."""
        # Padrão para números (inteiros, decimais, negativos)
        self._number_pattern = re.compile(r'^-?\d+\.?\d*$')
        # Padrão para expressão válida (inclui %)
        self._expr_pattern = re.compile(
            r'^[\d\s\+\-\*\/\.\(\)%]+$'
        )
    
    def is_safe_expression(self, expr: str) -> bool:
        """
        Verifica se a expressão é segura para avaliação.
        
        Args:
            expr: Expressão matemática como string
            
        Returns:
            True se a expressão for segura, False caso contrário
        """
        if not expr or len(expr) > self.MAX_LENGTH:
            return False
        
        # Verifica caracteres permitidos
        for char in expr:
            if not (char.isdigit() or char in self.ALLOWED_OPERATORS):
                return False
        
        # Verifica se há divisão por zero iminente
        if re.search(r'/\s*0+(?:\.0*)?(?![\d])', expr):
            return False
        
        # Verifica balanceamento de parênteses
        if expr.count('(') != expr.count(')'):
            return False
        
        return True
    
    def evaluate(self, expr: str) -> float:
        """
        Avalia uma expressão matemática de forma segura.
        
        Args:
            expr: Expressão matemática como string
            
        Returns:
            Resultado da avaliação como float
            
        Raises:
            ValueError: Se a expressão for inválida ou insegura
            ZeroDivisionError: Se houver divisão por zero
        """
        if not self.is_safe_expression(expr):
            raise ValueError("Expressao invalida ou insegura")
        
        # Remove espaços em branco extras
        expr = expr.strip()
        
        if not expr:
            raise ValueError("Expressao vazia")
        
        try:
            # Usa eval apenas após validação rigorosa
            # Escopo restrito para builtin functions
            result = eval(expr, {"__builtins__": {}}, {})
            
            if not isinstance(result, (int, float)):
                raise ValueError("Resultado nao numerico")
            
            if math.isinf(result) or math.isnan(result):
                raise ValueError("Resultado invalido (infinito ou NaN)")
            
            return float(result)
            
        except ZeroDivisionError:
            raise ZeroDivisionError("Divisao por zero")
        except SyntaxError:
            raise ValueError("Erro de sintaxe na expressao")
        except Exception as e:
            raise ValueError(f"Erro ao avaliar expressao: {str(e)}")
    
    def extract_last_operation(self, expr: str) -> Optional[Tuple[str, str, str]]:
        """
        Extrai a última operação de uma expressão.
        
        Args:
            expr: Expressão matemática completa
            
        Returns:
            Tupla (lado_esquerdo, operador, lado_direito) ou None
        """
        match = re.search(r"^(.+?)([+\-*/])(\d+\.?\d*)$", expr)
        if match:
            return match.groups()
        return None


class Calculator:
    """
    Lógica de negócios da calculadora.
    
    Encapsula todas as operações matemáticas e gerenciamento de estado.
    """
    
    def __init__(self):
        self.parser = ExpressionParser()
        self.current_expression = ""
        self.history: list[CalculationHistory] = []
        self.max_history = 50
    
    def add_value(self, value: str) -> None:
        """Adiciona um valor à expressão atual."""
        if len(self.current_expression) < self.parser.MAX_LENGTH:
            self.current_expression += value
    
    def clear(self) -> None:
        """Limpa a expressão atual."""
        self.current_expression = ""
    
    def backspace(self) -> None:
        """Remove o último caractere da expressão."""
        self.current_expression = self.current_expression[:-1]
    
    def calculate(self) -> str:
        """
        Calcula o resultado da expressão atual.
        
        Returns:
            String com o resultado ou mensagem de erro
        """
        if not self.current_expression:
            return "0"
        
        try:
            result = self.parser.evaluate(self.current_expression)
            result_str = self._format_result(result)
            
            # Adiciona ao histórico
            self._add_to_history(self.current_expression, result_str)
            
            # Atualiza expressão com o resultado
            self.current_expression = result_str
            
            return result_str
            
        except ZeroDivisionError:
            self.current_expression = ""
            return "Erro: Divisao por zero"
        except ValueError as e:
            self.current_expression = ""
            return f"Erro: {str(e)}"
        except Exception:
            self.current_expression = ""
            return "Erro desconhecido"
    
    def calculate_percentage(self) -> str:
        """
        Calcula porcentagem conforme regra de calculadoras clássicas.
        
        Returns:
            String com o resultado ou mensagem de erro
        """
        if not self.current_expression:
            return "0"
        
        try:
            # Remove o simbolo % do final da expressao para analise
            expr_limpa = self.current_expression.rstrip('%')
            
            # Tenta extrair a operacao no formato "A op B" da expressao limpa
            operation = self.parser.extract_last_operation(expr_limpa)
            
            if operation:
                lhs_str, op, rhs_str = operation
                # Avalia lado esquerdo
                lhs = self.parser.evaluate(lhs_str)
                rhs = float(rhs_str)
                
                # Aplica a formula correta de porcentagem
                if op == "+":
                    # 50 + 20% = 50 + (50 * 20/100) = 60
                    result = lhs + (lhs * rhs / 100)
                elif op == "-":
                    # 50 - 20% = 50 - (50 * 20/100) = 40
                    result = lhs - (lhs * rhs / 100)
                elif op == "*":
                    # 100 * 20% = 100 * (20/100) = 20
                    result = lhs * (rhs / 100)
                elif op == "/":
                    # 100 / 20% = 100 / (20/100) = 500
                    result = lhs / (rhs / 100)
                else:
                    raise ValueError("Operador desconhecido")
            else:
                # Se nao houver operador, apenas divide por 100
                # 200% = 200/100 = 2
                valor = self.parser.evaluate(expr_limpa)
                result = valor / 100
            
            result_str = self._format_result(result)
            self.current_expression = result_str
            return result_str
            
        except Exception as e:
            self.current_expression = ""
            return f"Erro: {str(e)}"
    
    def calculate_square_root(self) -> str:
        """
        Calcula a raiz quadrada do valor atual.
        
        Returns:
            String com o resultado ou mensagem de erro
        """
        if not self.current_expression:
            return "0"
        
        try:
            valor = self.parser.evaluate(self.current_expression)
            
            if valor < 0:
                raise ValueError("Raiz de numero negativo")
            
            result = math.sqrt(valor)
            result_str = self._format_result(result)
            self.current_expression = result_str
            return result_str
            
        except ValueError as e:
            self.current_expression = ""
            return f"Erro: {str(e)}"
        except Exception:
            self.current_expression = ""
            return "Erro desconhecido"
    
    def _format_result(self, value: float) -> str:
        """
        Formata o resultado para exibicao.
        
        Args:
            value: Valor numerico a ser formatado
            
        Returns:
            String formatada
        """
        # Arredonda para evitar problemas de ponto flutuante
        if value == int(value):
            return str(int(value))
        else:
            # Limita a 10 casas decimais e remove zeros a direita
            return f"{value:.10f}".rstrip('0').rstrip('.')
    
    def _add_to_history(self, expression: str, result: str) -> None:
        """Adiciona calculo ao historico."""
        history_item = CalculationHistory(expression=expression, result=result)
        self.history.append(history_item)
        
        # Mantem apenas os ultimos N itens
        if len(self.history) > self.max_history:
            self.history.pop(0)
    
    def get_history(self) -> list[CalculationHistory]:
        """Retorna o historico de calculos."""
        return self.history.copy()
    
    def clear_history(self) -> None:
        """Limpa o historico de calculos."""
        self.history.clear()


def main(page: ft.Page):
    """
    Funcao principal que configura a pagina e inicializa a calculadora.
    
    Args:
        page: Instancia da pagina Flet
    """
    # Configuracoes da janela
    page.title = "Calculadora Flet"
    page.bgcolor = "#1a1a2e"
    page.window.width = 400
    page.window.height = 550
    page.window.resizable = True
    page.padding = 10
    page.spacing = 5
    
    # Instancia da logica da calculadora
    calculator = Calculator()
    
    # Estado do tema
    is_dark_theme = True
    
    # Componente Text que exibe o resultado na tela
    resultado_texto = ft.Text(
        value="0",
        size=32,
        color="#ffffff",
        text_align=ft.TextAlign.RIGHT,
        selectable=True,
    )
    
    # Componente para mostrar a expressao completa (menor, acima do resultado)
    expressao_texto = ft.Text(
        value="",
        size=14,
        color="#94a3b8",
        text_align=ft.TextAlign.RIGHT,
    )
    
    # Container que serve de "display" para o texto
    tela = ft.Container(
        content=ft.Column([
            expressao_texto,
            resultado_texto,
        ], spacing=5),
        height=100,
        bgcolor="#16213e",
        padding=15,
        border_radius=10,
        alignment=ft.alignment.center_right,
        border=ft.border.all(1, "#0f3460"),
    )
    
    # Container para historico
    historio_container = ft.Container(
        content=ft.Column([], spacing=5),
        height=0,
        bgcolor="#16213e",
        padding=10,
        border_radius=10,
        visible=False,
    )
    
    def atualizar_display():
        """Atualiza o display com o estado atual da calculadora."""
        resultado_texto.value = calculator.current_expression or "0"
        page.update()
    
    def entrar_valores(e):
        """Funcao para inserir digitos e operadores no display."""
        calculator.add_value(str(e.control.text))
        atualizar_display()
    
    def limpar_tela(e):
        """Limpa todo o display e o buffer."""
        calculator.clear()
        resultado_texto.value = "0"
        expressao_texto.value = ""
        page.update()
    
    def calcular_resultado(e):
        """Calcula o resultado da expressao completa no buffer."""
        expressao_texto.value = calculator.current_expression + " ="
        resultado = calculator.calculate()
        resultado_texto.value = resultado
        atualizar_historico_display()
        page.update()
    
    def backspace(e):
        """Remove o ultimo caractere do buffer (backspace)."""
        calculator.backspace()
        atualizar_display()
    
    def calcular_porcentagem(e):
        """Calcula porcentagem conforme regra de calculadoras classicas."""
        resultado = calculator.calculate_percentage()
        resultado_texto.value = resultado
        page.update()
    
    def calcular_raiz(e):
        """Calcula raiz quadrada do valor atual."""
        resultado = calculator.calculate_square_root()
        resultado_texto.value = resultado
        page.update()
    
    def toggle_tema(e):
        """Alterna entre tema claro e escuro."""
        nonlocal is_dark_theme
        is_dark_theme = not is_dark_theme
        
        if is_dark_theme:
            page.bgcolor = "#1a1a2e"
            tela.bgcolor = "#16213e"
            tela.border = ft.border.all(1, "#0f3460")
            resultado_texto.color = "#ffffff"
            expressao_texto.color = "#94a3b8"
            historio_container.bgcolor = "#16213e"
        else:
            page.bgcolor = "#f0f0f0"
            tela.bgcolor = "#ffffff"
            tela.border = ft.border.all(1, "#cccccc")
            resultado_texto.color = "#000000"
            expressao_texto.color = "#666666"
            historio_container.bgcolor = "#ffffff"
        
        page.update()
    
    def toggle_historico(e):
        """Mostra/esconde o historico de calculos."""
        historio_container.visible = not historio_container.visible
        
        if historio_container.visible:
            atualizar_historico_display()
            historio_container.height = 150
        else:
            historio_container.height = 0
        
        page.update()
    
    def atualizar_historico_display():
        """Atualiza o display do historico."""
        historico = calculator.get_history()
        
        if not historico:
            historio_container.content = ft.Text(
                "Nenhum calculo no historico",
                color="#94a3b8",
                size=12,
            )
            return
        
        # Mostra os ultimos 5 calculos
        ultimos_calculos = historico[-5:][::-1]
        
        colunas = []
        for calc in ultimos_calculos:
            item = ft.Row([
                ft.Text(f"{calc.expression} =", size=11, color="#94a3b8"),
                ft.Text(calc.result, size=11, color="#ffffff", weight="bold"),
            ], spacing=5)
            colunas.append(item)
        
        historio_container.content = ft.Column(colunas, spacing=5)
    
    def limpar_historico(e):
        """Limpa o historico de calculos."""
        calculator.clear_history()
        atualizar_historico_display()
        page.update()
    
    # Estilos reutilizaveis para botoes
    estilo_numeros = {
        "color": "#ffffff", 
        "bgcolor": "#4a4a6a", 
        "border_radius": 10,
        "width": 70, 
        "height": 60, 
        "font_size": 24, 
        "expand": 1
    }
    
    estilo_operadores = {
        "color": "#ffffff", 
        "bgcolor": "#ff9500", 
        "border_radius": 10,
        "width": 70, 
        "height": 60, 
        "font_size": 24, 
        "expand": 1
    }
    
    estilo_limpar = {
        "color": "#ffffff", 
        "bgcolor": "#ff3b30", 
        "border_radius": 10,
        "width": 70, 
        "height": 60, 
        "font_size": 24, 
        "expand": 1
    }
    
    estilo_igual = {
        "color": "#ffffff", 
        "bgcolor": "#34c759", 
        "border_radius": 10,
        "width": 70, 
        "height": 60, 
        "font_size": 24, 
        "expand": 1
    }
    
    estilo_funcional = {
        "color": "#ffffff", 
        "bgcolor": "#0f3460", 
        "border_radius": 10,
        "width": 70, 
        "height": 60, 
        "font_size": 18, 
        "expand": 1
    }
    
    # Grade de botoes reorganizada incluindo √ e %
    grade = [
        [("C", estilo_limpar, limpar_tela),
         ("⌫", estilo_funcional, backspace),
         ("📜", estilo_funcional, toggle_historico),
         ("🌓", estilo_funcional, toggle_tema)],
        
        [("√", estilo_operadores, calcular_raiz),
         ("%", estilo_operadores, calcular_porcentagem),
         ("/", estilo_operadores, entrar_valores),
         ("*", estilo_operadores, entrar_valores)],
        
        [("7", estilo_numeros, entrar_valores),
         ("8", estilo_numeros, entrar_valores),
         ("9", estilo_numeros, entrar_valores),
         ("-", estilo_operadores, entrar_valores)],
        
        [("4", estilo_numeros, entrar_valores),
         ("5", estilo_numeros, entrar_valores),
         ("6", estilo_numeros, entrar_valores),
         ("+", estilo_operadores, entrar_valores)],
        
        [("1", estilo_numeros, entrar_valores),
         ("2", estilo_numeros, entrar_valores),
         ("3", estilo_numeros, entrar_valores),
         ("=", estilo_igual, calcular_resultado)],
        
        [("0", {**estilo_numeros, "expand": 2}, entrar_valores),
         (".", estilo_numeros, entrar_valores),
         ("🗑️", estilo_funcional, limpar_historico),
         ("", {"color": "transparent", "bgcolor": "transparent", "border_radius": 10,
               "width": 70, "height": 60, "font_size": 24, "expand": 1}, lambda e: None)],
    ]
    
    # Criacao dos botoes em linhas e colunas
    botoes = []
    for linha in grade:
        linha_controle = []
        for texto, estilo, handler in linha:
            if texto == "":
                # Botao invisivel para preenchimento
                linha_controle.append(ft.Container(width=70, height=60))
            else:
                btn = ft.ElevatedButton(
                    text=texto,
                    on_click=handler,
                    style=ft.ButtonStyle(
                        shape=ft.RoundedRectangleBorder(radius=estilo.get("border_radius", 0)),
                        padding=0,
                        text_style=ft.TextStyle(
                            color=estilo.get("color"), 
                            size=estilo.get("font_size"),
                            weight=ft.FontWeight.BOLD if estilo.get("color") == "transparent" else ft.FontWeight.NORMAL
                        ),
                    ),
                    bgcolor=estilo.get("bgcolor"),
                    width=estilo.get("width"),
                    height=estilo.get("height"),
                    expand=estilo.get("expand", 1),
                    tooltip=f"Clique para {texto}",
                )
                linha_controle.append(btn)
        botoes.append(ft.Row(linha_controle, spacing=5))
    
    # Barra de titulo com informacoes
    barra_titulo = ft.Row([
        ft.Text("Calculadora Flet v2.0", size=12, color="#94a3b8"),
        ft.Container(expand=True),
        ft.IconButton(
            icon=ft.icons.HISTORY,
            icon_color="#94a3b8",
            on_click=toggle_historico,
            tooltip="Ver historico",
        ),
        ft.IconButton(
            icon=ft.icons.BRIGHTNESS_6,
            icon_color="#94a3b8",
            on_click=toggle_tema,
            tooltip="Alternar tema",
        ),
    ], alignment=ft.MainAxisAlignment.START)
    
    # Adiciona o display e os botoes na pagina
    page.add(
        barra_titulo,
        ft.Column([
            tela,
            historio_container,
            ft.Column(botoes, spacing=5)
        ], spacing=10)
    )
    
    # Handler para teclado fisico
    def on_keyboard(e: ft.KeyboardEvent):
        """Manipula eventos do teclado fisico."""
        key = e.key
        
        if key.isdigit() or key in ['+', '-', '*', '/', '.', '(', ')']:
            calculator.add_value(key)
            atualizar_display()
        elif key == 'Enter':
            expressao_texto.value = calculator.current_expression + " ="
            resultado = calculator.calculate()
            resultado_texto.value = resultado
            atualizar_historico_display()
            page.update()
        elif key == 'BackSpace':
            calculator.backspace()
            atualizar_display()
        elif key == 'Escape':
            calculator.clear()
            resultado_texto.value = "0"
            expressao_texto.value = ""
            page.update()
        elif key == '%':
            resultado = calculator.calculate_percentage()
            resultado_texto.value = resultado
            page.update()
    
    page.on_keyboard_event = on_keyboard


# Executa o app com a funcao main
if __name__ == "__main__":
    ft.app(target=main)

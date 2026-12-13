"""Arquivo hands-on da estação da banca (`demo` — nível 5/5).

Como testar sozinho (1 a 3 minutos):
1. Teste negativo (mudança cosmética): adicione apenas um comentário e aperte Ctrl+S -> nada dispara.
2. Teste positivo (mudança estrutural): descomente um dos blocos abaixo OU escreva/cole qualquer
   função/classe Python de sua escolha e aperte Ctrl+S -> o alerta não-intrusivo abre na barra lateral
   do Rastro Cognitivo sem travar o editor.
3. Escolha livremente: gravar explicação real por voz, tentar burlar com desculpa genérica, ou ignorar alerta.
"""

from __future__ import annotations


def saudacao_inicial(nome: str) -> str:
    return f"Bem-vindo à estação da banca, {nome}!"


# --- SUGESTÃO 1 (descomente ou cole seu próprio código e pressione Ctrl+S) ---
# class DatabaseConnection:
#     _instance = None
#
#     def __new__(cls):
#         if cls._instance is None:
#             cls._instance = super().__new__(cls)
#         return cls._instance


# --- SUGESTÃO 2 (recursão com caso base) ---
# def fatorial(n: int) -> int:
#     if n <= 1:
#         return 1
#     return n * fatorial(n - 1)


# --- SUGESTÃO 3 (tratamento de exceção em chamada externa) ---
# def carregar_config(caminho: str) -> str:
#     try:
#         with open(caminho, encoding="utf-8") as fh:
#             return fh.read()
#     except FileNotFoundError:
#         return "{}"

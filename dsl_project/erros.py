from antlr4.error.ErrorListener import ErrorListener


class ErroLexico(Exception):
    """Erro na etapa léxica (ex.: string não fechada ou caractere inválido)."""


class ErroSintatico(Exception):
    """Erro na etapa sintática (estrutura fora da gramática)."""


class ErroSemantico(Exception):
    """Erro na etapa semântica (escopo, declaração ou incompatibilidade de tipos)."""


class LancadorErroSintatico(ErrorListener):
    """Converte erros de sintaxe do ANTLR em ErroSintatico com linha e coluna."""

    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        raise ErroSintatico(
            f"Erro sintático na linha {line}, coluna {column}: {msg}"
        )

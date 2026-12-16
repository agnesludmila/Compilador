from dataclasses import dataclass

from antlr4 import ParseTreeVisitor

from src.semantic.symbol_table import SymbolTable


@dataclass
class SemanticError:
    line: int
    message: str

    def __str__(self) -> str:
        return f"Linha {self.line}: {self.message}"


class SemanticAnalyzer(ParseTreeVisitor):
    NUMERIC_TYPES = {"quptys", "daor"}
    BOOL_TYPE = "bool"
    ERROR_TYPE = "error"

    def __init__(self) -> None:
        self.symbol_table = SymbolTable()
        self.errors: list[SemanticError] = []

    def analyze(self, tree) -> list[SemanticError]:
        self.errors.clear()
        self.symbol_table = SymbolTable()
        self.visit(tree)
        return self.errors

    def _add_error(self, line: int, message: str) -> None:
        self.errors.append(SemanticError(line=line, message=message))

    def _is_assignable(self, target_type: str, value_type: str) -> bool:
        if value_type == self.ERROR_TYPE or target_type == self.ERROR_TYPE:
            return True
        if target_type == value_type:
            return True
        if target_type == "daor" and value_type == "quptys":
            return True
        return False

    def visitPrograma(self, ctx) -> None:
        for comando in ctx.comando():
            self.visit(comando)

    def visitBloco(self, ctx) -> None:
        self.symbol_table.enter_scope()
        try:
            for comando in ctx.comando():
                self.visit(comando)
        finally:
            self.symbol_table.exit_scope()

    def visitDeclaracao(self, ctx) -> None:
        declared_type = ctx.tipo().getText()
        var_name = ctx.ID().getText()
        line = ctx.start.line

        expr_type = self.visit(ctx.expr())

        if not self.symbol_table.declare(var_name, declared_type, line):
            self._add_error(line, f"Variável '{var_name}' já foi declarada neste escopo.")
            return

        if not self._is_assignable(declared_type, expr_type):
            self._add_error(
                line,
                f"Tipo incompatível na declaração de '{var_name}': esperado '{declared_type}', encontrado '{expr_type}'.",
            )

    def visitAtribuicao(self, ctx) -> None:
        var_name = ctx.ID().getText()
        line = ctx.start.line
        symbol = self.symbol_table.lookup(var_name)
        expr_type = self.visit(ctx.expr())

        if symbol is None:
            self._add_error(line, f"Variável '{var_name}' não foi declarada.")
            return

        if not self._is_assignable(symbol.symbol_type, expr_type):
            self._add_error(
                line,
                f"Tipo incompatível na atribuição a '{var_name}': esperado '{symbol.symbol_type}', encontrado '{expr_type}'.",
            )

    def visitCondicional(self, ctx) -> None:
        line = ctx.start.line
        cond_type = self.visit(ctx.expr())

        if cond_type != self.ERROR_TYPE and cond_type != self.BOOL_TYPE:
            self._add_error(
                line,
                f"Condição do 'hen' deve ser booleana, mas recebeu '{cond_type}'.",
            )

        blocos = ctx.bloco()
        self.visit(blocos[0])
        if len(blocos) > 1:
            self.visit(blocos[1])

    def visitLaco(self, ctx) -> None:
        line = ctx.start.line
        cond_type = self.visit(ctx.expr())

        if cond_type != self.ERROR_TYPE and cond_type != self.BOOL_TYPE:
            self._add_error(
                line,
                f"Condição do 'mirro' deve ser booleana, mas recebeu '{cond_type}'.",
            )

        self.visit(ctx.bloco())

    def visitComandoCasa(self, ctx) -> None:
        self.visit(ctx.expr())

    def visitExpr(self, ctx) -> str:
        line = ctx.start.line

        if ctx.INT() is not None:
            return "quptys"

        if ctx.FLOAT() is not None:
            return "daor"

        if ctx.STRING() is not None:
            return "kessa"

        if ctx.ID() is not None:
            var_name = ctx.ID().getText()
            symbol = self.symbol_table.lookup(var_name)
            if symbol is None:
                self._add_error(line, f"Variável '{var_name}' não foi declarada.")
                return self.ERROR_TYPE
            return symbol.symbol_type

        exprs = ctx.expr()

        if len(exprs) == 1 and ctx.op is None:
            if ctx.getChildCount() == 2 and ctx.getChild(0).getText() == "--":
                operand_type = self.visit(exprs[0])
                if operand_type == self.ERROR_TYPE:
                    return self.ERROR_TYPE
                if operand_type not in self.NUMERIC_TYPES:
                    self._add_error(
                        line,
                        f"Operador '--' exige tipo numérico, mas recebeu '{operand_type}'.",
                    )
                    return self.ERROR_TYPE
                return operand_type
            return self.visit(exprs[0])

        if len(exprs) == 2 and ctx.op is not None:
            op = ctx.op.text
            left_type = self.visit(exprs[0])
            right_type = self.visit(exprs[1])

            if left_type == self.ERROR_TYPE or right_type == self.ERROR_TYPE:
                return self.ERROR_TYPE

            if op in {"*", "/", "+", "-"}:
                if op == "+" and left_type == "kessa" and right_type == "kessa":
                    return "kessa"

                if left_type not in self.NUMERIC_TYPES or right_type not in self.NUMERIC_TYPES:
                    self._add_error(
                        line,
                        f"Operador '{op}' inválido entre tipos '{left_type}' e '{right_type}'.",
                    )
                    return self.ERROR_TYPE

                if "daor" in {left_type, right_type}:
                    return "daor"
                return "quptys"

            if op in {">", "<", ">=", "<="}:
                if left_type not in self.NUMERIC_TYPES or right_type not in self.NUMERIC_TYPES:
                    self._add_error(
                        line,
                        f"Operador relacional '{op}' exige tipos numéricos, mas recebeu '{left_type}' e '{right_type}'.",
                    )
                    return self.ERROR_TYPE
                return self.BOOL_TYPE

            if op in {"==", "!="}:
                if left_type == right_type or (
                    left_type in self.NUMERIC_TYPES and right_type in self.NUMERIC_TYPES
                ):
                    return self.BOOL_TYPE
                self._add_error(
                    line,
                    f"Operador '{op}' inválido entre tipos incompatíveis '{left_type}' e '{right_type}'.",
                )
                return self.ERROR_TYPE

            if op in {"&&", "||"}:
                if left_type != self.BOOL_TYPE or right_type != self.BOOL_TYPE:
                    self._add_error(
                        line,
                        f"Operador lógico '{op}' exige expressões booleanas, mas recebeu '{left_type}' e '{right_type}'.",
                    )
                    return self.ERROR_TYPE
                return self.BOOL_TYPE

        return self.ERROR_TYPE
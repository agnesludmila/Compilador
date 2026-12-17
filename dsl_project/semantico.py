
from valyriaDSLParser import valyriaDSLParser
from valyriaDSLVisitor import valyriaDSLVisitor
from erros import ErroSemantico

class AnalisadorSemantico(valyriaDSLVisitor):
    """Valida escopos e tipos antes da execução."""

    def __init__(self):
        self.escopos = [{}]

    def _escopo_atual(self):
        return self.escopos[-1]

    def _buscar_tipo(self, nome: str, linha: int) -> str:
        for escopo in reversed(self.escopos):
            if nome in escopo:
                return escopo[nome]
        raise ErroSemantico(
            f"Erro semântico na linha {linha}: variável '{nome}' não declarada."
        )

    def _compativel(self, esperado: str, obtido: str) -> bool:
        if esperado == obtido:
            return True
        if esperado == "daor" and obtido == "quptys":
            return True
        return False

    def visitPrograma(self, ctx: valyriaDSLParser.ProgramaContext):
        for cmd in ctx.comando():
            self.visit(cmd)

    def visitBloco(self, ctx: valyriaDSLParser.BlocoContext):
        self.escopos.append({})
        try:
            for cmd in ctx.comando():
                self.visit(cmd)
        finally:
            self.escopos.pop()

    def visitDeclaracao(self, ctx: valyriaDSLParser.DeclaracaoContext):
        tipo_var = ctx.tipo().getText()
        nome = ctx.ID().getText()
        linha = ctx.start.line

        if nome in self._escopo_atual():
            raise ErroSemantico(
                f"Erro semântico na linha {linha}: variável '{nome}' já declarada neste escopo."
            )

        tipo_expr = self.visit(ctx.expr())
        if not self._compativel(tipo_var, tipo_expr):
            raise ErroSemantico(
                f"Erro semântico na linha {linha}: não é possível atribuir '{tipo_expr}' à variável '{nome}' do tipo '{tipo_var}'."
            )

        self._escopo_atual()[nome] = tipo_var

    def visitAtribuicao(self, ctx: valyriaDSLParser.AtribuicaoContext):
        nome = ctx.ID().getText()
        linha = ctx.start.line
        tipo_var = self._buscar_tipo(nome, linha)
        tipo_expr = self.visit(ctx.expr())

        if not self._compativel(tipo_var, tipo_expr):
            raise ErroSemantico(
                f"Erro semântico na linha {linha}: tipo incompatível '{tipo_expr}' para '{nome}' ({tipo_var})."
            )

    def visitCondicional(self, ctx: valyriaDSLParser.CondicionalContext):
        tipo_cond = self.visit(ctx.expr())
        if tipo_cond != "bool":
            raise ErroSemantico(
                f"Erro semântico na linha {ctx.start.line}: condição do 'hen' deve ser booleana, recebeu '{tipo_cond}'."
            )
        self.visit(ctx.bloco(0))
        if len(ctx.bloco()) > 1:
            self.visit(ctx.bloco(1))

    def visitLaco(self, ctx: valyriaDSLParser.LacoContext):
        tipo_cond = self.visit(ctx.expr())
        if tipo_cond != "bool":
            raise ErroSemantico(
                f"Erro semântico na linha {ctx.start.line}: condição do 'mirro' deve ser booleana, recebeu '{tipo_cond}'."
            )
        self.visit(ctx.bloco())

    def visitComandoCasa(self, ctx: valyriaDSLParser.ComandoCasaContext):
        texto_cmd = ctx.getText()
        linha = ctx.start.line
        tipo_arg = self.visit(ctx.expr())

        if texto_cmd.startswith("BEVILZA") or texto_cmd.startswith("AEKSIO"):
            if tipo_arg != "kessa":
                raise ErroSemantico(
                    f"Erro semântico na linha {linha}: comando '{texto_cmd.split('(')[0]}' espera 'kessa'."
                )
        elif texto_cmd.startswith("RAPULI"):
            if tipo_arg not in ("quptys", "daor"):
                raise ErroSemantico(
                    f"Erro semântico na linha {linha}: 'RAPULI' espera 'quptys' ou 'daor'."
                )

    def visitExpr(self, ctx: valyriaDSLParser.ExprContext):
        if ctx.INT():
            return "quptys"
        if ctx.FLOAT():
            return "daor"
        if ctx.STRING():
            return "kessa"
        if ctx.ID():
            return self._buscar_tipo(ctx.ID().getText(), ctx.start.line)

        if ctx.getChildCount() == 3 and ctx.getChild(0).getText() == "(":
            return self.visit(ctx.expr(0))

        if ctx.getChildCount() == 2 and ctx.getChild(0).getText() == "--":
            tipo_alvo = self.visit(ctx.expr(0))
            if tipo_alvo in ("quptys", "daor"):
                return tipo_alvo
            raise ErroSemantico(
                f"Erro semântico na linha {ctx.start.line}: operador '--' exige 'quptys' ou 'daor', recebeu '{tipo_alvo}'."
            )

        esq = self.visit(ctx.expr(0))
        dir_ = self.visit(ctx.expr(1))
        op = ctx.op.text
        linha = ctx.start.line

        if op in ("+", "-", "*", "/"):
            if op == "+" and esq == "kessa" and dir_ == "kessa":
                return "kessa"
            if esq in ("quptys", "daor") and dir_ in ("quptys", "daor"):
                if op == "/":
                    return "daor"
                return "daor" if "daor" in (esq, dir_) else "quptys"
            raise ErroSemantico(
                f"Erro semântico na linha {linha}: operador '{op}' inválido entre '{esq}' e '{dir_}'."
            )

        if op in (">", "<", ">=", "<=", "==", "!="):
            if esq == dir_ or {esq, dir_} == {"quptys", "daor"}:
                return "bool"
            raise ErroSemantico(
                f"Erro semântico na linha {linha}: comparação '{op}' inválida entre '{esq}' e '{dir_}'."
            )

        if op in ("&&", "||"):
            if esq == "bool" and dir_ == "bool":
                return "bool"
            raise ErroSemantico(
                f"Erro semântico na linha {linha}: operador lógico '{op}' exige expressões booleanas."
            )

        return "quptys"

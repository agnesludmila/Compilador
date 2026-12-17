from valyriaDSLParser import valyriaDSLParser
from valyriaDSLVisitor import valyriaDSLVisitor


class InterpretadorDSL(valyriaDSLVisitor):
    """Executa o programa já validado sintática e semanticamente."""

    def __init__(self):
        self.escopos = [{}]
        self.estado_comodos = {}
        self.valor_rapuli = 0.0

    def _escopo_atual(self):
        return self.escopos[-1]

    def _set_variavel(self, nome: str, valor):
        for escopo in reversed(self.escopos):
            if nome in escopo:
                escopo[nome] = valor
                return
        self._escopo_atual()[nome] = valor

    def _get_variavel(self, nome: str):
        for escopo in reversed(self.escopos):
            if nome in escopo:
                return escopo[nome]
        return None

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
        valor = self.visit(ctx.expr())

        if tipo_var == "daor":
            valor = float(valor)
        elif tipo_var == "quptys":
            valor = int(valor)
        elif tipo_var == "kessa":
            valor = str(valor)

        self._escopo_atual()[nome] = valor

    def visitAtribuicao(self, ctx: valyriaDSLParser.AtribuicaoContext):
        nome = ctx.ID().getText()
        valor = self.visit(ctx.expr())
        atual = self._get_variavel(nome)
        if isinstance(atual, float) and isinstance(valor, int):
            valor = float(valor)
        self._set_variavel(nome, valor)

#
    def visitCondicional(self, ctx: valyriaDSLParser.CondicionalContext):
        if bool(self.visit(ctx.expr())):
            self.visit(ctx.bloco(0))
        elif len(ctx.bloco()) > 1:
            self.visit(ctx.bloco(1))

    def visitLaco(self, ctx: valyriaDSLParser.LacoContext):
        while bool(self.visit(ctx.expr())):
            self.visit(ctx.bloco())

    def visitComandoCasa(self, ctx: valyriaDSLParser.ComandoCasaContext):
        texto_cmd = ctx.getText()
        arg = self.visit(ctx.expr())

        if texto_cmd.startswith("BEVILZA"):
            self.estado_comodos[arg] = "BEVILZA"
            print(f"Ar-condicionado ligado no cômodo '{arg}'")
        elif texto_cmd.startswith("AEKSIO"):
            self.estado_comodos[arg] = "AEKSIO"
            print(f"Ar-condicionado desligado no cômodo '{arg}'")
        elif texto_cmd.startswith("RAPULI"):
            self.valor_rapuli = float(arg)
            percentual = self.valor_rapuli * 100 if 0.0 <= self.valor_rapuli <= 1.0 else self.valor_rapuli
            print(f"Iluminação ajustada para {percentual:.0f}% (valor {self.valor_rapuli:.2f})")
#

    def visitExpr(self, ctx: valyriaDSLParser.ExprContext):
        if ctx.INT():
            return int(ctx.INT().getText())
        if ctx.FLOAT():
            return float(ctx.FLOAT().getText())
        if ctx.STRING():
            return ctx.STRING().getText()[1:-1]
        if ctx.ID():
            return self._get_variavel(ctx.ID().getText())

        if ctx.getChildCount() == 3 and ctx.getChild(0).getText() == "(":
            return self.visit(ctx.expr(0))

        if ctx.getChildCount() == 2 and ctx.getChild(0).getText() == "--":
            return -self.visit(ctx.expr(0))

        esq = self.visit(ctx.expr(0))
        dir_ = self.visit(ctx.expr(1))
        op = ctx.op.text

        if op == "+":
            return esq + dir_
        if op == "-":
            return esq - dir_
        if op == "*":
            return esq * dir_
        if op == "/":
            if dir_ == 0:
                raise ZeroDivisionError(
                    f"Erro em tempo de execução na linha {ctx.start.line}: divisão por zero."
                )
            return esq / dir_
        if op == ">":
            return esq > dir_
        if op == "<":
            return esq < dir_
        if op == ">=":
            return esq >= dir_
        if op == "<=":
            return esq <= dir_
        if op == "==":
            return esq == dir_
        if op == "!=":
            return esq != dir_
        if op == "&&":
            return bool(esq) and bool(dir_)
        if op == "||":
            return bool(esq) or bool(dir_)

        return None
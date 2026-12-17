# Generated from valyriaDSL.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .valyriaDSLParser import valyriaDSLParser
else:
    from valyriaDSLParser import valyriaDSLParser

# This class defines a complete generic visitor for a parse tree produced by valyriaDSLParser.

class valyriaDSLVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by valyriaDSLParser#programa.
    def visitPrograma(self, ctx:valyriaDSLParser.ProgramaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by valyriaDSLParser#bloco.
    def visitBloco(self, ctx:valyriaDSLParser.BlocoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by valyriaDSLParser#comando.
    def visitComando(self, ctx:valyriaDSLParser.ComandoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by valyriaDSLParser#declaracao.
    def visitDeclaracao(self, ctx:valyriaDSLParser.DeclaracaoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by valyriaDSLParser#tipo.
    def visitTipo(self, ctx:valyriaDSLParser.TipoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by valyriaDSLParser#atribuicao.
    def visitAtribuicao(self, ctx:valyriaDSLParser.AtribuicaoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by valyriaDSLParser#condicional.
    def visitCondicional(self, ctx:valyriaDSLParser.CondicionalContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by valyriaDSLParser#laco.
    def visitLaco(self, ctx:valyriaDSLParser.LacoContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by valyriaDSLParser#comandoCasa.
    def visitComandoCasa(self, ctx:valyriaDSLParser.ComandoCasaContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by valyriaDSLParser#expr.
    def visitExpr(self, ctx:valyriaDSLParser.ExprContext):
        return self.visitChildren(ctx)



del valyriaDSLParser
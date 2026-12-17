# Generated from valyriaDSL.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .valyriaDSLParser import valyriaDSLParser
else:
    from valyriaDSLParser import valyriaDSLParser

# This class defines a complete listener for a parse tree produced by valyriaDSLParser.
class valyriaDSLListener(ParseTreeListener):

    # Enter a parse tree produced by valyriaDSLParser#programa.
    def enterPrograma(self, ctx:valyriaDSLParser.ProgramaContext):
        pass

    # Exit a parse tree produced by valyriaDSLParser#programa.
    def exitPrograma(self, ctx:valyriaDSLParser.ProgramaContext):
        pass


    # Enter a parse tree produced by valyriaDSLParser#bloco.
    def enterBloco(self, ctx:valyriaDSLParser.BlocoContext):
        pass

    # Exit a parse tree produced by valyriaDSLParser#bloco.
    def exitBloco(self, ctx:valyriaDSLParser.BlocoContext):
        pass


    # Enter a parse tree produced by valyriaDSLParser#comando.
    def enterComando(self, ctx:valyriaDSLParser.ComandoContext):
        pass

    # Exit a parse tree produced by valyriaDSLParser#comando.
    def exitComando(self, ctx:valyriaDSLParser.ComandoContext):
        pass


    # Enter a parse tree produced by valyriaDSLParser#declaracao.
    def enterDeclaracao(self, ctx:valyriaDSLParser.DeclaracaoContext):
        pass

    # Exit a parse tree produced by valyriaDSLParser#declaracao.
    def exitDeclaracao(self, ctx:valyriaDSLParser.DeclaracaoContext):
        pass


    # Enter a parse tree produced by valyriaDSLParser#tipo.
    def enterTipo(self, ctx:valyriaDSLParser.TipoContext):
        pass

    # Exit a parse tree produced by valyriaDSLParser#tipo.
    def exitTipo(self, ctx:valyriaDSLParser.TipoContext):
        pass


    # Enter a parse tree produced by valyriaDSLParser#atribuicao.
    def enterAtribuicao(self, ctx:valyriaDSLParser.AtribuicaoContext):
        pass

    # Exit a parse tree produced by valyriaDSLParser#atribuicao.
    def exitAtribuicao(self, ctx:valyriaDSLParser.AtribuicaoContext):
        pass


    # Enter a parse tree produced by valyriaDSLParser#condicional.
    def enterCondicional(self, ctx:valyriaDSLParser.CondicionalContext):
        pass

    # Exit a parse tree produced by valyriaDSLParser#condicional.
    def exitCondicional(self, ctx:valyriaDSLParser.CondicionalContext):
        pass


    # Enter a parse tree produced by valyriaDSLParser#laco.
    def enterLaco(self, ctx:valyriaDSLParser.LacoContext):
        pass

    # Exit a parse tree produced by valyriaDSLParser#laco.
    def exitLaco(self, ctx:valyriaDSLParser.LacoContext):
        pass


    # Enter a parse tree produced by valyriaDSLParser#comandoCasa.
    def enterComandoCasa(self, ctx:valyriaDSLParser.ComandoCasaContext):
        pass

    # Exit a parse tree produced by valyriaDSLParser#comandoCasa.
    def exitComandoCasa(self, ctx:valyriaDSLParser.ComandoCasaContext):
        pass


    # Enter a parse tree produced by valyriaDSLParser#expr.
    def enterExpr(self, ctx:valyriaDSLParser.ExprContext):
        pass

    # Exit a parse tree produced by valyriaDSLParser#expr.
    def exitExpr(self, ctx:valyriaDSLParser.ExprContext):
        pass



del valyriaDSLParser
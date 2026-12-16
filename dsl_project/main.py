from pathlib import Path
import sys
from antlr4 import FileStream, CommonTokenStream

from valyriaDSLLexer import valyriaDSLLexer
from valyriaDSLParser import valyriaDSLParser
from erros import ErroLexico, LancadorErroSintatico
from semantico import AnalisadorSemantico
from interpretador import InterpretadorDSL

def executar_arquivo(caminho_arquivo: str):
    input_stream = FileStream(caminho_arquivo, encoding="utf-8")

    # 1. Análise Léxica
    lexer = valyriaDSLLexer(input_stream)
    token_stream = CommonTokenStream(lexer)
    token_stream.fill()

    for tok in token_stream.tokens:
        if tok.type == valyriaDSLLexer.STRING_NAO_FECHADA:
            raise ErroLexico(
                f"Erro léxico na linha {tok.line}, coluna {tok.column}: string não fechada '{tok.text}'."
            )
        if tok.type == valyriaDSLLexer.ERRO_CARACTERE:
            raise ErroLexico(
                f"Erro léxico na linha {tok.line}, coluna {tok.column}: caractere inválido '{tok.text}'."
            )

    # 2. Análise Sintática
    parser = valyriaDSLParser(token_stream)
    parser.removeErrorListeners()
    parser.addErrorListener(LancadorErroSintatico())
    arvore = parser.programa()

    # 3. Análise Semântica
    AnalisadorSemantico().visit(arvore)

    # 4. Interpretação
    InterpretadorDSL().visit(arvore)


def _resolver_caminho_padrao() -> Path:
    base_dir = Path(__file__).resolve().parent
    return base_dir / "test" / "valid.dsl"


if __name__ == "__main__":
    caminho = Path(sys.argv[1]) if len(sys.argv) >= 2 else _resolver_caminho_padrao()

    try:
        executar_arquivo(str(caminho))
    except Exception as erro:
        print(erro)
        sys.exit(1)

        
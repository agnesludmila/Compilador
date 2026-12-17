from pathlib import Path
import sys
from antlr4 import FileStream, CommonTokenStream
from antlr4.tree.Tree import TerminalNodeImpl

from valyriaDSLLexer import valyriaDSLLexer
from valyriaDSLParser import valyriaDSLParser
from erros import ErroLexico, LancadorErroSintatico
from semantico import AnalisadorSemantico
from interpretador import InterpretadorDSL


def formatar_arvore_sintatica(no, nomes_regras, prefixo: str = "", ultimo: bool = True, raiz: bool = True) -> str:
    """Formata a árvore sintática (Parse Tree / AST) em formato hierárquico legível."""
    if isinstance(no, TerminalNodeImpl):
        rotulo = repr(no.getText())
    else:
        rotulo = nomes_regras[no.getRuleIndex()]

    if raiz:
        linhas = [rotulo]
        novo_prefixo = ""
    else:
        conector = "`-- " if ultimo else "|-- "
        linhas = [f"{prefixo}{conector}{rotulo}"]
        novo_prefixo = prefixo + ("    " if ultimo else "|   ")

    total_filhos = no.getChildCount()
    for i in range(total_filhos):
        filho = no.getChild(i)
        eh_ultimo = i == total_filhos - 1
        linhas.append(
            formatar_arvore_sintatica(
                filho,
                nomes_regras,
                prefixo=novo_prefixo,
                ultimo=eh_ultimo,
                raiz=False,
            )
        )
    return "\n".join(linhas)


def executar_arquivo(caminho_arquivo: str, exibir_arvore: bool = True):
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

    if exibir_arvore:
        print("=== Árvore Sintática ===")
        print(formatar_arvore_sintatica(arvore, parser.ruleNames))
        print("\n=== Execução ===")

    # 4. Interpretação
    InterpretadorDSL().visit(arvore)


def _resolver_caminho_padrao() -> Path:
    base_dir = Path(__file__).resolve().parent
    return base_dir / "test" / "valid.dsl"


if __name__ == "__main__":
    args = sys.argv[1:]
    exibir_arvore = True

    if "--sem-arvore" in args:
        exibir_arvore = False
        args.remove("--sem-arvore")

    caminho = Path(args[0]) if args else _resolver_caminho_padrao()

    try:
        executar_arquivo(str(caminho), exibir_arvore=exibir_arvore)
    except Exception as erro:
        print(erro)
        sys.exit(1)

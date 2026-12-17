from pathlib import Path
import sys

from main import executar_arquivo
from erros import ErroLexico, ErroSintatico, ErroSemantico


CASOS_DE_TESTE = [
    ("valid.dsl", None, "Programa válido básico (condicional, laço e comandos de domínio)"),
    ("valid_completo.dsl", None, "Programa válido completo (tipos, operadores, escopo e 3 comandos)"),
    ("erro_lexico_caractere.dsl", ErroLexico, "Erro léxico: caractere inválido '@'"),
    ("erro_lexico_string.dsl", ErroLexico, "Erro léxico: string não fechada"),
    ("erro_sintatico.dsl", ErroSintatico, "Erro sintático: delimitador inválido no 'hen'"),
    ("erro_semantico_nao_declarada.dsl", ErroSemantico, "Erro semântico: variável não declarada"),
    ("erro_semantico_tipos.dsl", ErroSemantico, "Erro semântico: soma inválida de string com int"),
    ("erro_semantico_escopo.dsl", ErroSemantico, "Erro semântico: variável usada fora do escopo"),
    ("erro_semantico_comando.dsl", ErroSemantico, "Erro semântico: tipo inválido no comando BEVILZA"),
]


def main():
    exibir_arvore = "--com-arvore" in sys.argv[1:]
    pasta_testes = Path(__file__).resolve().parent / "test"

    passaram = 0
    total = len(CASOS_DE_TESTE)

    for arquivo, erro_esperado, descricao in CASOS_DE_TESTE:
        caminho = pasta_testes / arquivo
        print("=" * 70)
        print(f"TESTE: {arquivo} - {descricao}")
        print("-" * 70)

        try:
            executar_arquivo(str(caminho), exibir_arvore=exibir_arvore)
            if erro_esperado is None:
                print("[PASSOU] Executado sem erros.")
                passaram += 1
            else:
                print(f"[FALHOU] Esperava {erro_esperado.__name__}, mas não ocorreu erro.")
        except Exception as erro:
            if erro_esperado is not None and isinstance(erro, erro_esperado):
                print(f"Erro capturado: {erro}")
                print(f"[PASSOU] {erro_esperado.__name__} detectado corretamente.")
                passaram += 1
            else:
                esperado_nome = erro_esperado.__name__ if erro_esperado else "nenhum erro"
                print(f"[FALHOU] Esperava {esperado_nome}, mas recebeu {type(erro).__name__}: {erro}")

    print("=" * 70)
    print(f"RESUMO: {passaram}/{total} testes passaram.")
    if passaram != total:
        sys.exit(1)


if __name__ == "__main__":
    main()

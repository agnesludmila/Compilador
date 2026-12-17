# ValyriaDSL — Compilador / Interpretador de DSL para Automação Residencial

Projeto da disciplina de **Compiladores**: implementação de uma Linguagem de Domínio Específico (DSL) para automação residencial inspirada em vocabulário valiriano, desenvolvida com **ANTLR4** e **Python**.

---

## 1. Estrutura do Projeto

```text
Compilador/
├── README.md
└── dsl_project/
    ├── valyriaDSL.g4          # Gramática léxica e sintática (ANTLR4)
    ├── valyriaDSLLexer.py     # Analisador léxico gerado pelo ANTLR4
    ├── valyriaDSLParser.py    # Analisador sintático gerado pelo ANTLR4
    ├── valyriaDSLVisitor.py   # Visitor base gerado pelo ANTLR4
    ├── erros.py               # Exceções customizadas (léxico, sintático e semântico)
    ├── semantico.py           # Analisador semântico (tabela de símbolos, escopo e tipos)
    ├── interpretador.py       # Backend interpretador que executa a árvore sintática
    ├── main.py                # Ponto de entrada (executa as 4 fases e exibe a árvore sintática)
    ├── run_tests.py           # Script que executa todos os casos de teste preparados
    └── test/
        ├── valid.dsl
        ├── valid_completo.dsl
        ├── erro_lexico_caractere.dsl
        ├── erro_lexico_string.dsl
        ├── erro_sintatico.dsl
        ├── erro_semantico_nao_declarada.dsl
        ├── erro_semantico_tipos.dsl
        ├── erro_semantico_escopo.dsl
        └── erro_semantico_comando.dsl
```

---

## 2. Fases do Compilador

1. **Análise Léxica (`valyriaDSLLexer.py` + `main.py`):** tokeniza o código-fonte e reporta caracteres inválidos (`ERRO_CARACTERE`) e strings não fechadas (`STRING_NAO_FECHADA`) indicando linha e coluna.
2. **Análise Sintática (`valyriaDSLParser.py` + `erros.py`):** valida a estrutura gramatical, gera a árvore sintática (`programa`) e reporta erros sintáticos com linha e coluna via `LancadorErroSintatico`.
3. **Análise Semântica (`semantico.py`):** usa uma tabela de símbolos em pilha (`self.escopos`) para garantir escopo por bloco, impedir uso de variáveis não declaradas, bloquear redeclaração no mesmo escopo e validar tipos em declarações, atribuições, expressões, condições e comandos de domínio.
4. **Backend / Interpretação (`interpretador.py`):** percorre a árvore sintática validada via padrão Visitor e executa os comandos da automação residencial.

---

## 3. Especificação da Gramática (ValyriaDSL)

### Tipos Primitivos
| Palavra-chave | Tipo equivalente | Exemplo de literal |
| --- | --- | --- |
| `quptys` | `int` (inteiro) | `18`, `0`, `100` |
| `daor` | `float` (decimal) | `0.25`, `10.5` |
| `kessa` | `string` (texto) | `'sala'`, `"quarto"` |

### Variáveis e Escopo
- **Declaração:** `<tipo> <id> : <expr>;`  
  Exemplo: `quptys temp : 18;`
- **Atribuição:** `<id> : <expr>;`  
  Exemplo: `intensidade : intensidade + 0.25;`
- **Escopo:** cada bloco `{ ... }` cria um novo nível na tabela de símbolos; variáveis declaradas dentro de um bloco não são acessíveis fora dele.
- **Compatibilidade de tipos:**
  - `quptys` pode ser atribuído a `daor` (conversão implícita para decimal); o inverso (`daor` para `quptys`) é bloqueado.
  - Operador `+` concatena `kessa + kessa`, mas bloqueia soma entre `kessa` e tipos numéricos (`quptys` / `daor`).
  - Operador `/` entre valores numéricos sempre resulta em `daor`.

### Estruturas de Controle
- **Condicional (`if` / `else`):**
  ```text
  hen !<condicao>! {
      ...
  } ka {
      ...
  }
  ```
  (O bloco `ka { ... }` é opcional; a condição deve ter tipo booleano.)
- **Laço de repetição (`while`):**
  ```text
  mirro !<condicao>! {
      ...
  }
  ```

### Comandos Nativos de Domínio (Automação Residencial)
| Comando | Tipo do argumento | Ação |
| --- | --- | --- |
| `BEVILZA(<expr>);` | `kessa` | Liga o ar-condicionado no cômodo informado |
| `AEKSIO(<expr>);` | `kessa` | Desliga o ar-condicionado no cômodo informado |
| `RAPULI(<expr>);` | `quptys` ou `daor` | Ajusta o nível de iluminação (0.0 a 1.0 como percentual ou valor direto) |

### Operadores (em ordem de precedência)
1. Agrupamento: `( expr )`
2. Negação aritmética unária: `-- expr`
3. Multiplicação e divisão: `*`, `/`
4. Soma/concatenação e subtração: `+`, `-`
5. Relacionais (retornam booleano): `>`, `<`, `>=`, `<=`, `==`, `!=`
6. Lógicos (exigem operandos booleanos): `&&`, `||`

### Gramática Completa (`valyriaDSL.g4`)
```antlr
grammar valyriaDSL;

programa    : comando* EOF ;
bloco       : '{' comando* '}' ;
comando     : declaracao | atribuicao | condicional | laco | comandoCasa ;
declaracao  : tipo ID ':' expr ';' ;
tipo        : 'quptys' | 'daor' | 'kessa' ;
atribuicao  : ID ':' expr ';' ;
condicional : 'hen' '!' expr '!' bloco ('ka' bloco)? ;
laco        : 'mirro' '!' expr '!' bloco ;
comandoCasa : 'BEVILZA' '(' expr ')' ';'
            | 'AEKSIO' '(' expr ')' ';'
            | 'RAPULI' '(' expr ')' ';' ;

expr        : '(' expr ')'
            | '--' expr
            | expr op=('*' | '/') expr
            | expr op=('+' | '-') expr
            | expr op=('>' | '<' | '>=' | '<=' | '==' | '!=') expr
            | expr op=('&&' | '||') expr
            | INT | FLOAT | STRING | ID ;
```

---

## 4. Como Configurar e Executar

### Pré-requisitos
- Python 3.10+
- Dependências Python:
  ```powershell
  pip install antlr4-python3-runtime antlr4-tools
  ```

> **Obs.:** Os arquivos gerados pelo ANTLR4 (`valyriaDSLLexer.py`, `valyriaDSLParser.py`, `valyriaDSLVisitor.py`) já estão incluídos em `dsl_project/`. Caso altere `valyriaDSL.g4`, regenere-os dentro de `dsl_project/` com:
> ```powershell
> antlr4 -Dlanguage=Python3 -visitor valyriaDSL.g4
> ```

### Executando um programa individual (com árvore sintática)
Entre na pasta `dsl_project`:
```powershell
cd Compilador\dsl_project
```

Para executar o exemplo padrão (`test\valid.dsl`) exibindo a árvore sintática e a execução:
```powershell
python main.py
```

Para executar qualquer arquivo `.dsl` específico:
```powershell
python main.py test\valid_completo.dsl
```

Caso queira executar sem imprimir a árvore sintática:
```powershell
python main.py test\valid.dsl --sem-arvore
```

### Executando os testes de erro individualmente
```powershell
python main.py test\erro_lexico_caractere.dsl
python main.py test\erro_lexico_string.dsl
python main.py test\erro_sintatico.dsl
python main.py test\erro_semantico_nao_declarada.dsl
python main.py test\erro_semantico_tipos.dsl
python main.py test\erro_semantico_escopo.dsl
python main.py test\erro_semantico_comando.dsl
```

### Executando toda a suíte de testes de uma vez
```powershell
python run_tests.py
```
Para rodar toda a suíte também exibindo a árvore sintática dos programas válidos:
```powershell
python run_tests.py --com-arvore
```

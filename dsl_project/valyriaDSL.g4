grammar valyriaDSL;

// ==================== SINTÁTICO ====================
programa
    : comando* EOF
    ;

bloco
    : '{' comando* '}'
    ;

comando
    : declaracao
    | atribuicao
    | condicional
    | laco
    | comandoCasa
    ;

declaracao
    : tipo ID ':' expr ';'
    ;

tipo
    : 'quptys'   // inteiro
    | 'daor'     // decimal (float)
    | 'kessa'    // texto (string)
    ;

atribuicao
    : ID ':' expr ';'
    ;

condicional
    : 'hen' '!' expr '!' bloco ('ka' bloco)?
    ;

laco
    : 'mirro' '!' expr '!' bloco
    ;

comandoCasa
    : 'BEVILZA' '(' expr ')' ';'
    | 'AEKSIO' '(' expr ')' ';'
    | 'RAPULI' '(' expr ')' ';'
    ;

expr
    : '(' expr ')'
    | '--' expr                                     
    | expr op=('*' | '/') expr
    | expr op=('+' | '-') expr
    | expr op=('>' | '<' | '>=' | '<=' | '==' | '!=') expr
    | expr op=('&&' | '||') expr
    | INT
    | FLOAT
    | STRING
    | ID
    ;

// ==================== LÉXICO ====================
INT
    : [0-9]+
    ;

FLOAT
    : [0-9]+ '.' [0-9]+
    ;

STRING
    : '\'' (~['\r\n])* '\''
    | '"' (~["\r\n])* '"'
    ;

STRING_NAO_FECHADA
    : '\'' (~['\r\n])*
    | '"' (~["\r\n])*
    ;

ID
    : [a-zA-Z_][a-zA-Z0-9_]*
    ;

WS
    : [ \t\r\n]+ -> skip
    ;

ERRO_CARACTERE
    : .
    ;
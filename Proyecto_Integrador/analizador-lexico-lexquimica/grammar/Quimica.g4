grammar Quimica;

// ============================================================================
// REGLAS DEL PARSER (LexQuimica 2.0 - Compilador / Interprete Completo)
// ============================================================================

programa
    : declaracion* EOF
    ;

declaracion
    : func_decl
    | sentencia
    ;

func_decl
    : FUNC ID PAREN_IZQ parametros? PAREN_DER (DOS_PUNTOS tipo)? bloque
    ;

parametros
    : parametro (COMA parametro)*
    ;

parametro
    : tipo? ID
    ;

tipo
    : TYPE_INT
    | TYPE_FLOAT
    | TYPE_STRING
    | TYPE_BOOL
    | TYPE_COMPUESTO
    ;

bloque
    : LLAVE_IZQ sentencia* LLAVE_DER
    ;

sentencia
    : var_decl
    | asignacion
    | if_stmt
    | while_stmt
    | return_stmt
    | print_stmt
    | expr_stmt
    | bloque
    ;

var_decl
    : tipo ID (ASIGNACION expr)? PUNTO_COMA
    ;

asignacion
    : ID ASIGNACION expr PUNTO_COMA
    ;

if_stmt
    : IF expr bloque (ELSE (if_stmt | bloque))?
    ;

while_stmt
    : WHILE expr bloque
    ;

return_stmt
    : RETURN expr? PUNTO_COMA
    ;

print_stmt
    : PRINT PAREN_IZQ argumentos? PAREN_DER PUNTO_COMA
    ;

expr_stmt
    : expr PUNTO_COMA
    ;

expr
    : logical_or
    ;

logical_or
    : logical_and (OR logical_and)*
    ;

logical_and
    : equality (AND equality)*
    ;

equality
    : comparison ((IGUAL_IGUAL | DIFERENTE) comparison)*
    ;

comparison
    : addition ((MAYOR | MENOR | MAYOR_IGUAL | MENOR_IGUAL) addition)*
    ;

addition
    : multiplication ((MAS | MENOS) multiplication)*
    ;

multiplication
    : unary ((MULT | DIV) unary)*
    ;

unary
    : (NOT | MENOS) unary
    | call
    ;

call
    : primary (PAREN_IZQ argumentos? PAREN_DER)?
    ;

argumentos
    : expr (COMA expr)*
    ;

primary
    : compuesto
    | NUMERO_FLOAT
    | NUMERO_INT
    | STRING
    | BOOL_TRUE
    | BOOL_FALSE
    | ID
    | PAREN_IZQ expr PAREN_DER
    ;

// Nomenclatura quimica sistematica (IUPAC) de LexQuimica
compuesto
    : prefijo_opt FUNCION CONECTOR prefijo_opt ELEMENTO
    ;

prefijo_opt
    : prefijo
    |
    ;

prefijo
    : MONO | DI | TRI | TETRA | PENTA | HEXA | HEPTA
    ;


// ============================================================================
// REGLAS DEL LEXER
// ============================================================================

// Palabras reservadas del lenguaje
FUNC           : 'func' ;
IF             : 'if' ;
ELSE           : 'else' ;
WHILE          : 'while' ;
RETURN         : 'return' ;
PRINT          : 'print' ;

// Tipos de datos
TYPE_INT       : 'int' ;
TYPE_FLOAT     : 'float' ;
TYPE_STRING    : 'string' ;
TYPE_BOOL      : 'bool' ;
TYPE_COMPUESTO : 'compuesto' ;

// Literales booleanos y operadores logicos
BOOL_TRUE      : 'true' ;
BOOL_FALSE     : 'false' ;
AND            : 'and' | '&&' ;
OR             : 'or'  | '||' ;
NOT            : 'not' | '!' ;

// Funciones quimicas (incluye soporte UTF-8 para tildes)
FUNCION        : 'oxido' | '\u00f3xido' | 'xido' | 'hidruro' | 'hidroxido' | 'hidr\u00f3xido' ;
CONECTOR       : 'de' ;

// Prefijos numericos griegos
MONO           : 'mono' ;
DI             : 'di' ;
TRI            : 'tri' ;
TETRA          : 'tetra' ;
PENTA          : 'penta' ;
HEXA           : 'hexa' ;
HEPTA          : 'hepta' ;

// Elementos quimicos soportados
ELEMENTO       : 'hierro' | 'sodio' | 'calcio' | 'magnesio' | 'aluminio' | 'carbono' | 'cloro' ;

// Operadores relacionales, aritmeticos y de asignacion
IGUAL_IGUAL    : '==' ;
DIFERENTE      : '!=' ;
MAYOR_IGUAL    : '>=' ;
MENOR_IGUAL    : '<=' ;
MAYOR          : '>' ;
MENOR          : '<' ;
ASIGNACION     : '=' ;
MAS            : '+' ;
MENOS          : '-' ;
MULT           : '*' ;
DIV            : '/' ;

// Delimitadores
DOS_PUNTOS     : ':' ;
PUNTO_COMA     : ';' ;
COMA           : ',' ;
PAREN_IZQ      : '(' ;
PAREN_DER      : ')' ;
LLAVE_IZQ      : '{' ;
LLAVE_DER      : '}' ;

// Literales y patrones
STRING         : '"' (~["\\\r\n] | '\\' .)* '"' ;
NUMERO_FLOAT   : [0-9]+ '.' [0-9]+ ;
ID_INVALIDO    : [0-9]+ [a-zA-Z_] [a-zA-Z0-9_]* ;
NUMERO_INT     : [0-9]+ ;
ID             : [a-zA-Z_] [a-zA-Z0-9_]* ;

// Comentarios y espacios
COMMENT        : '//' ~[\r\n]* -> skip ;
WS             : [ \t\r\n]+ -> skip ;

// Comodin para captura de errores lexicos
ERROR          : . ;
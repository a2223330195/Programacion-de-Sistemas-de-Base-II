grammar Quimica;

// --- REGLAS DEL PARSER (Formato BNF estricto para cumplir LL(1)) ---
programa : instruccion lista_instrucciones EOF ;

lista_instrucciones : instruccion lista_instrucciones
                    | // Transición vacía (epsilon)
                    ;

instruccion : asignacion
            | compuesto PUNTO_COMA
            ;

asignacion : ID ASIGNACION compuesto PUNTO_COMA ;

compuesto : prefijo_opt FUNCION CONECTOR prefijo_opt ELEMENTO

prefijo_opt : prefijo
            | // Transición vacía (epsilon)
            ;

prefijo : MONO | DI | TRI | TETRA | PENTA | HEXA | HEPTA ;


// --- REGLAS DEL LEXER ---
// Funciones
FUNCION   : 'oxido' | 'óxido' | 'xido' | 'hidruro' | 'hidroxido' | 'hidróxido' ;
CONECTOR  : 'de' ;

// Prefijos numéricos
MONO      : 'mono' ;
DI        : 'di' ;
TRI       : 'tri' ;
TETRA     : 'tetra' ;
PENTA     : 'penta' ;
HEXA      : 'hexa' ;
HEPTA     : 'hepta' ;

// Elementos Químicos permitidos
ELEMENTO  : 'hierro' | 'sodio' | 'calcio' | 'magnesio' | 'aluminio' | 'carbono' | 'cloro' ;

// Operadores y Delimitadores
ASIGNACION : '=' ;
PUNTO_COMA : ';' ;
COMA       : ',' ;
PAREN_IZQ  : '(' ;
PAREN_DER  : ')' ;
LLAVE_IZQ  : '{' ;
LLAVE_DER  : '}' ;

// Expresiones regulares
ID : [a-zA-Z_][a-zA-Z0-9_]* ;
ID_INVALIDO : [0-9]+[a-zA-Z_][a-zA-Z0-9_]* ;

NUMERO_FLOAT : [0-9]+ '.' [0-9]+ ;
NUMERO_INT   : [0-9]+ ;

WS        : [ \t\r\n]+ -> skip ;
ERROR     : . ;
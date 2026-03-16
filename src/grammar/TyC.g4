grammar TyC;

@lexer::header {
from lexererr import *
}

@lexer::members {
def emit(self):
    tk = self.type
    if tk == self.UNCLOSE_STRING:       
        result = super().emit();
        raise UncloseString(result.text);
    elif tk == self.ILLEGAL_ESCAPE:
        result = super().emit();
        raise IllegalEscape(result.text);
    elif tk == self.ERROR_CHAR:
        result = super().emit();
        raise ErrorToken(result.text); 
    else:
        return super().emit();
}

options{
	language=Python3;
}
//no epsilon for left recursion
//expression (no semicolon), vardcl_statement (no semicolon), statement
//semantic later: case_expression, continue_statement, expression_statement, assignment_expression (postfix_expression must be ID or Member Access), ID in return_type must be STRUCT
// TODO: Define grammar rules here
//parser
program:
    declaration_list EOF;
declaration_list:
    declaration declaration_list | ;
declaration:
    struct_declaration | function;
struct_declaration:
    STRUCT ID LC struct_member_list RC SEMICOLON;
struct_member_list:
    type ID SEMICOLON struct_member_list | ;
expression:
    assignment_expression;
assignment_expression:
    postfix_expression ASSIGN assignment_expression | logical_or_expression;
logical_or_expression:
    logical_or_expression OR logical_and_expression | logical_and_expression;
logical_and_expression:
    logical_and_expression AND equality_expression | equality_expression;
equality_expression:
    equality_expression EQUAL relational_expression | relational_expression NOTEQUAL equality_expression | relational_expression;
relational_expression:
    relational_expression LESS additive_expression | additive_expression LESSOREQUAL relational_expression | additive_expression GREATER relational_expression | additive_expression GREATEROREQUAL relational_expression | additive_expression;
additive_expression:
    additive_expression ADDOP multiplicative_expression | additive_expression SUBOP multiplicative_expression | multiplicative_expression;
multiplicative_expression:
    multiplicative_expression MULOP unary_expression | multiplicative_expression DIVOP unary_expression | multiplicative_expression MODOP additive_expression | unary_expression;    
unary_expression:
    NOT unary_expression | SUBOP unary_expression | ADDOP unary_expression | INCOP unary_expression | DECOP unary_expression | postfix_expression ; //Member_access, func call here
postfix_expression:
    primary_expression | postfix_expression DOT ID | postfix_expression '(' argument_list ')' | postfix_expression INCOP | postfix_expression DECOP;
function:
    return_type ID LB parameter_list RB LC statement_list RC;
return_type:
    INT | FLOAT | STRING | VOID | STRUCT ID |; //epsilon for inferred return type
parameter_list:
    non_empty_parameter_list | ;
non_empty_parameter_list:
    parameter COMMA non_empty_parameter_list | parameter ;
parameter:
    type ID;
type:
    INT | FLOAT | STRING | STRUCT ID;
statement_list:
    statement statement_list | ;
vardcl_statement:
    AUTO ID ASSIGN expression | AUTO ID | type ID ASSIGN expression | type ID ;
block_statement:
    LC statement_list RC;
if_statement:
    IF LB expression RB statement | IF LB expression RB statement ELSE statement;
while_statement:
    WHILE LB expression RB statement ;
for_statement:
    FOR LB init condition update RB statement;
init:
    vardcl_statement SEMICOLON | assignment_expression SEMICOLON | SEMICOLON;
condition:
    expression SEMICOLON| SEMICOLON ;
update:
    assignment_expression | increment_decrement_only | ;
increment_decrement_only:
    postfix_expression INCOP | postfix_expression DECOP | INCOP unary_expression | DECOP unary_expression;
switch_statement:
    SWITCH LB expression RB LC switch_body RC;
switch_body:
    case_list default_clause case_list | case_list ;
case_list:
    case_clause case_list | ;
case_clause: 
    CASE case_expression COLON statement_list ;
default_clause:
    DEFAULT COLON statement_list ;
case_expression:
    expression ;
break_statement:
    BREAK SEMICOLON ;
continue_statement:
    CONTINUE SEMICOLON ;
expression_statement:
    expression SEMICOLON ;
primary_expression:
    ID | literal | '(' expression ')' | struct_literal ;
struct_literal:
    LC argument_list RC;
literal:
    INTLIT | FLOATLIT | STRINGLIT;
argument_list:
    non_empty_argument_list | ;
non_empty_argument_list:
    expression COMMA non_empty_argument_list | expression;
return_statement:
    RETURN expression SEMICOLON | RETURN SEMICOLON;
statement:
    vardcl_statement SEMICOLON | if_statement | while_statement | for_statement | switch_statement | break_statement | continue_statement | return_statement | block_statement | expression_statement;

// lexer
DEFAULT: 'default';
// Operators
EQUAL : '==';
ASSIGN : '=';
NOTEQUAL : '!=';
NOT : '!';
GREATEROREQUAL : '>=';
GREATER : '>';
LESSOREQUAL : '<=';
LESS : '<';
INCOP : '++';
DECOP : '--';
ADDOP : '+';
SUBOP : '-';
MULOP : '*';
DIVOP : '/';
MODOP : '%';
AND : '&&';
OR : '||';
DOT: '.';
// literals
FLOATLIT : ([0-9]+ '.' [0-9]* | '.' [0-9]+) ([eE] [+-]? [0-9]+)? | [0-9]+ [eE] [+-]? [0-9]+ ;
INTLIT : [0-9]+;
ILLEGAL_ESCAPE: '"' (ESC_SEQ | ~["\\\r\n])* '\\' ~[btnfr"'\\] { self.text = self.text[1:] };
STRINGLIT: '"' (ESC_SEQ | ~["\\\r\n])* '"' { self.text = self.text[1:-1] };
fragment ESC_SEQ:  '\\' [btnfr"\\];
//keywords
RETURN: 'return';
INT : 'int';
FLOAT : 'float';
STRING : 'string';
VOID: 'void';
STRUCT : 'struct' ;
AUTO : 'auto';
CONTINUE: 'continue';
BREAK: 'break';
CASE: 'case';
COLON: ':' ;
SWITCH: 'switch';
FOR: 'for';
WHILE: 'while';
IF: 'if' ;
ELSE: 'else' ;
SEMICOLON: ';';
// others
LB: '(' ;
RB: ')' ;
LC: '{' ;
RC: '}' ;
COMMA: ',';
LINE_COMMENT : '//' ~[\r\n]* -> skip;
BLOCK_COMMENT : '/*' .*? '*/' -> skip;

WS : [ \t\r\n\f]+ -> skip ; // skip spaces, tabs
ID : [a-zA-Z_][a-zA-Z0-9_]*;

UNCLOSE_STRING: '"' (ESC_SEQ | ~["\\\r\n])* { self.text = self.text[1:] };
ERROR_CHAR: .;

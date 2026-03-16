"""
Lexer test cases for TyC compiler
TODO: Implement 100 test cases for lexer
"""

import pytest
from tests.utils import Tokenizer

# ============================================================================
# BASIC TOKENS (KEYWORDS, OPERATORS, SEPARATORS) - 45 Scenarios
# ============================================================================
@pytest.mark.parametrize("source, expected", [
    # --- Keywords (16 cases) ---
    ("auto", "auto,<EOF>"), ("break", "break,<EOF>"), ("case", "case,<EOF>"),
    ("continue", "continue,<EOF>"), ("default", "default,<EOF>"), ("else", "else,<EOF>"),
    ("float", "float,<EOF>"), ("for", "for,<EOF>"), ("if", "if,<EOF>"),
    ("int", "int,<EOF>"), ("return", "return,<EOF>"), ("string", "string,<EOF>"),
    ("struct", "struct,<EOF>"), ("switch", "switch,<EOF>"), ("void", "void,<EOF>"),
    ("while", "while,<EOF>"),
    
    # --- Operators (18 cases) ---
    ("+", "+,<EOF>"), ("-", "-,<EOF>"), ("*", "*,<EOF>"), ("/", "/,<EOF>"), ("%", "%,<EOF>"),
    ("==", "==,<EOF>"), ("!=", "!=,<EOF>"), ("<", "<,<EOF>"), (">", ">,<EOF>"),
    ("<=", "<=,<EOF>"), (">=", ">=,<EOF>"), ("&&", "&&,<EOF>"), ("||", "||,<EOF>"),
    ("!", "!,<EOF>"), ("++", "++,<EOF>"), ("--", "--,<EOF>"), ("=", "=,<EOF>"), (".", ".,<EOF>"),

    # --- Separators (7 cases) ---
    ("{", "{,<EOF>"), ("}", "},<EOF>"), ("(", "(,<EOF>"), (")", "),<EOF>"),
    (";", ";,<EOF>"), (",", ",,<EOF>"), (":", ":,<EOF>"),
    
    # --- Mixed Spacing (4 cases) ---
    ("  int  ", "int,<EOF>"), ("\nreturn\t", "return,<EOF>"),
    ("a+b", "a,+,b,<EOF>"), ("x<=10", "x,<=,10,<EOF>"),
])
def test_lex_basic_tokens(source, expected):
    assert Tokenizer(source).get_tokens_as_string() == expected


# ============================================================================
# LITERALS & IDENTIFIERS - 35 Scenarios
# ============================================================================
@pytest.mark.parametrize("source, expected", [
    # --- Identifiers (10 cases) ---
    ("heroName", "heroName,<EOF>"), ("_privateVar", "_privateVar,<EOF>"),
    ("level_01", "level_01,<EOF>"), ("MAX_HP", "MAX_HP,<EOF>"),
    ("x", "x,<EOF>"), ("y1", "y1,<EOF>"), ("z_Coordinate", "z_Coordinate,<EOF>"),
    ("CamelCase", "CamelCase,<EOF>"), ("snake_case", "snake_case,<EOF>"),
    ("__init__", "__init__,<EOF>"), # Valid identifier start with _

    # --- Integers (8 cases) ---
    ("0", "0,<EOF>"), ("1999", "1999,<EOF>"), ("9999999", "9999999,<EOF>"),
    ("007", "007,<EOF>"), # Leading zeros valid as decimal digits sequence
    ("-1", "-,1,<EOF>"), # Parsed as operator MINUS then INT
    ("1 2 3", "1,2,3,<EOF>"), 
    ("42", "42,<EOF>"), ("100", "100,<EOF>"),

    # --- Floats (10 cases) ---
    ("3.14", "3.14,<EOF>"), ("0.0", "0.0,<EOF>"), ("1.", "1.,<EOF>"), (".5", ".5,<EOF>"),
    ("1.23e4", "1.23e4,<EOF>"), ("5.67E-2", "5.67E-2,<EOF>"), ("1e4", "1e4,<EOF>"),
    ("2E-3", "2E-3,<EOF>"), ("0.1e+5", "0.1e+5,<EOF>"), ("99.9", "99.9,<EOF>"),

    # --- Strings (7 cases) ---
    ('"Hello"', "Hello,<EOF>"), ('""', ",<EOF>"), ('" "', " ,<EOF>"),
    ('"Name: TyC"', "Name: TyC,<EOF>"), ('"123"', "123,<EOF>"),
    ('"x + y"', "x + y,<EOF>"), ('"return"', "return,<EOF>"),
])
def test_lex_literals_identifiers(source, expected):
    assert Tokenizer(source).get_tokens_as_string() == expected


# ============================================================================
# ESCAPE SEQUENCES & STRINGS - 10 Scenarios
# ============================================================================
@pytest.mark.parametrize("source, expected", [
    ('"Line\\nBreak"', 'Line\\nBreak,<EOF>'),
    ('"Tab\\tSpace"', 'Tab\\tSpace,<EOF>'),
    ('"Quote\\"Inside"', 'Quote\\"Inside,<EOF>'),
    ('"Back\\\\Slash"', 'Back\\\\Slash,<EOF>'),
    ('"Form\\fFeed"', 'Form\\fFeed,<EOF>'),
    ('"Carriage\\rRet"', 'Carriage\\rRet,<EOF>'),
    ('"Back\\bSpace"', 'Back\\bSpace,<EOF>'),
    ('"Mixed\\n\\tTest"', 'Mixed\\n\\tTest,<EOF>'),
    ('"Start\\""', 'Start\\",<EOF>'),
    ('"End\\\\"', 'End\\\\,<EOF>'),
])
def test_lex_valid_escapes(source, expected):
    assert Tokenizer(source).get_tokens_as_string() == expected


# ============================================================================
# ERROR HANDLING (STRICT SPEC) - 10 Scenarios
# ============================================================================
@pytest.mark.parametrize("source, expected_lexeme", [
    ('"Unclosed string', "Unclosed String: Unclosed string"), # UNCLOSE_STRING
    ('"Line1\nLine2"', "Unclosed String: Line1"),   # UNCLOSE_STRING due to newline (tokenized partly)
    ('"Illegal \\q escape"', "Illegal Escape In String: Illegal \\q"), # ILLEGAL_ESCAPE
    ('"Wrong \\x hex"', "Illegal Escape In String: Wrong \\x"),        # ILLEGAL_ESCAPE
    ('"Ends with slash \\"', "Unclosed String: Ends with slash \\\""), # Might be ILLEGAL or UNCLOSED depending on impl
    ('"', "Unclosed String: "), # Empty unclosed
    ('"Bad \\.', "Illegal Escape In String: Bad \\."),
    ('"Unknown \\@"', "Illegal Escape In String: Unknown \\@"),
    ('#', "Error Token #"), # ErrorToken char
    ('$', "Error Token $"), # ErrorToken char
])
def test_lex_errors(source, expected_lexeme):
    # Assertion matches the expected token stream for error cases
    assert Tokenizer(source).get_tokens_as_string() == expected_lexeme


# ============================================================================
# COMMENTS & COMPLEX MIX - 10 Scenarios
# ============================================================================
def test_lex_comment_line(): assert Tokenizer("// single line").get_tokens_as_string() == "<EOF>"
def test_lex_comment_block(): assert Tokenizer("/* multi \n line */").get_tokens_as_string() == "<EOF>"
def test_lex_comment_nested_fake(): assert Tokenizer("// /* inside */").get_tokens_as_string() == "<EOF>"
def test_lex_comment_string_mix(): 
    assert Tokenizer('s = "// not comment"').get_tokens_as_string() == "s,=,// not comment,<EOF>"

@pytest.mark.parametrize("source, expected", [
    ("int x = 5; // assign", "int,x,=,5,;,<EOF>"),
    ("/* header */ float y;", "float,y,;,<EOF>"),
    ("x /* mid */ + y", "x,+,y,<EOF>"),
    ("return /* 1 */ 0;", "return,0,;,<EOF>"),
    ("a // + b \n - c", "a,-,c,<EOF>"), # Newline ends comment
    ("p.x /* member */ = 1", "p,.,x,=,1,<EOF>"),
])
def test_lex_comments_mixed_code(source, expected):
    assert Tokenizer(source).get_tokens_as_string() == expected
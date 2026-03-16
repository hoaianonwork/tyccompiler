"""
AST Generation test cases for TyC compiler.
TODO: Implement 100 test cases for AST generation
"""

import pytest
from tests.utils import ASTGenerator

# ==========================================
# G1: Top-level & Program (- 10 scenarios
# ==========================================
def test_ast_gen_001():
    source = ""
    expected = "Program([])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_002():
    source = "void main() {}"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_003():
    source = "int main() {}"
    expected = "Program([FuncDecl(IntType(), main, [], BlockStmt([]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_004():
    source = "float main() {}"
    expected = "Program([FuncDecl(FloatType(), main, [], BlockStmt([]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_005():
    source = "string main() {}"
    expected = "Program([FuncDecl(StringType(), main, [], BlockStmt([]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_006():
    source = "main() {}"
    expected = "Program([FuncDecl(auto, main, [], BlockStmt([]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_007():
    source = "void f(int a) {}"
    expected = "Program([FuncDecl(VoidType(), f, [Param(IntType(), a)], BlockStmt([]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_008():
    source = "void f(int a, float b) {}"
    expected = "Program([FuncDecl(VoidType(), f, [Param(IntType(), a), Param(FloatType(), b)], BlockStmt([]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_009():
    source = "struct A f() {}"
    expected = "Program([FuncDecl(StructType(A), f, [], BlockStmt([]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_010():
    source = "void f(struct A a) {}"
    expected = "Program([FuncDecl(VoidType(), f, [Param(StructType(A), a)], BlockStmt([]))])"
    assert str(ASTGenerator(source).generate()) == expected


# ==========================================
# G2: Struct Declarations - 10 scenarios
# ==========================================

def test_ast_gen_011():
    source = "struct A {};"
    expected = "Program([StructDecl(A, [])])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_012():
    source = "struct A { int x; };"
    expected = "Program([StructDecl(A, [MemberDecl(IntType(), x)])])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_013():
    source = "struct A { int x; float y; };"
    expected = "Program([StructDecl(A, [MemberDecl(IntType(), x), MemberDecl(FloatType(), y)])])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_014():
    source = "struct A { string name; };"
    expected = "Program([StructDecl(A, [MemberDecl(StringType(), name)])])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_015():
    source = "struct A { struct B b_obj; };"
    expected = "Program([StructDecl(A, [MemberDecl(StructType(B), b_obj)])])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_016():
    source = "struct A { int x; }; struct B { int y; };"
    expected = "Program([StructDecl(A, [MemberDecl(IntType(), x)]), StructDecl(B, [MemberDecl(IntType(), y)])])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_017():
    source = "struct Empty { }; void main() {}"
    expected = "Program([StructDecl(Empty, []), FuncDecl(VoidType(), main, [], BlockStmt([]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_018():
    source = "struct Player { string name; int hp; float speed; };"
    expected = "Program([StructDecl(Player, [MemberDecl(StringType(), name), MemberDecl(IntType(), hp), MemberDecl(FloatType(), speed)])])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_019():
    source = "struct Node { struct Node next; };"
    expected = "Program([StructDecl(Node, [MemberDecl(StructType(Node), next)])])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_020():
    source = "struct X { int a; int b; int c; };"
    expected = "Program([StructDecl(X, [MemberDecl(IntType(), a), MemberDecl(IntType(), b), MemberDecl(IntType(), c)])])"
    assert str(ASTGenerator(source).generate()) == expected


# ==========================================
# G3: Variable Declarations 10 scenarios
# ==========================================

def test_ast_gen_021():
    source = "void main() { int x; }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([VarDecl(IntType(), x)]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_022():
    source = "void main() { int x = 5; }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([VarDecl(IntType(), x = IntLiteral(5))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_023():
    source = "void main() { float y = 3.14; }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([VarDecl(FloatType(), y = FloatLiteral(3.14))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_024():
    source = "void main() { string s = \"hello\"; }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([VarDecl(StringType(), s = StringLiteral('hello'))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_025():
    source = "void main() { auto x; }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([VarDecl(auto, x)]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_026():
    source = "void main() { auto x = 10; }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([VarDecl(auto, x = IntLiteral(10))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_027():
    source = "void main() { struct A obj; }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([VarDecl(StructType(A), obj)]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_028():
    source = "void main() { struct Point p = {1, 2}; }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([VarDecl(StructType(Point), p = StructLiteral({IntLiteral(1), IntLiteral(2)}))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_029():
    source = "void main() { auto obj = {1.5}; }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([VarDecl(auto, obj = StructLiteral({FloatLiteral(1.5)}))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_030():
    source = "void main() { int a = b; }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([VarDecl(IntType(), a = Identifier(b))]))])"
    assert str(ASTGenerator(source).generate()) == expected


# ==========================================
# G4: Statements & Assignments - 10 scenarios
# ==========================================

def test_ast_gen_031():
    source = "void main() { x = 5; }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(AssignExpr(Identifier(x) = IntLiteral(5)))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_032():
    source = "void main() { x = y = 5; }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(AssignExpr(Identifier(x) = AssignExpr(Identifier(y) = IntLiteral(5))))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_033():
    source = "void main() { x.y = 10; }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(AssignExpr(MemberAccess(Identifier(x).y) = IntLiteral(10)))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_034():
    source = "void main() { obj.a.b = 0; }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(AssignExpr(MemberAccess(MemberAccess(Identifier(obj).a).b) = IntLiteral(0)))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_035():
    source = "void main() { f(); }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(FuncCall(f, []))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_036():
    source = "void main() { f(1); }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(FuncCall(f, [IntLiteral(1)]))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_037():
    source = "void main() { f(1, 2.5, \"a\"); }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(FuncCall(f, [IntLiteral(1), FloatLiteral(2.5), StringLiteral('a')]))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_038():
    source = "void main() { { x = 1; } }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([BlockStmt([ExprStmt(AssignExpr(Identifier(x) = IntLiteral(1)))])]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_039():
    source = "void main() { ; }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([]))])"

    # statement_list ko bọc e-semicolon, thay bằng return statement cho an toàn

    source = "void main() { return; }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ReturnStmt(return)]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_040():
    source = "void main() { return 0; }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ReturnStmt(return IntLiteral(0))]))])"
    assert str(ASTGenerator(source).generate()) == expected


# ==========================================
# G5: Math Operators & Precedence - 10 scenarios
# ==========================================

def test_ast_gen_041():
    source = "void main() { x = 1 + 2; }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(AssignExpr(Identifier(x) = BinaryOp(IntLiteral(1), +, IntLiteral(2))))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_042():
    source = "void main() { x = 1 - 2; }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(AssignExpr(Identifier(x) = BinaryOp(IntLiteral(1), -, IntLiteral(2))))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_043():
    source = "void main() { x = 1 * 2; }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(AssignExpr(Identifier(x) = BinaryOp(IntLiteral(1), *, IntLiteral(2))))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_044():
    source = "void main() { x = 1 / 2; }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(AssignExpr(Identifier(x) = BinaryOp(IntLiteral(1), /, IntLiteral(2))))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_045():
    source = "void main() { x = 1 % 2; }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(AssignExpr(Identifier(x) = BinaryOp(IntLiteral(1), %, IntLiteral(2))))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_046():
    source = "void main() { x = 1 + 2 * 3; }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(AssignExpr(Identifier(x) = BinaryOp(IntLiteral(1), +, BinaryOp(IntLiteral(2), *, IntLiteral(3)))))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_047():
    source = "void main() { x = 1 * 2 + 3; }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(AssignExpr(Identifier(x) = BinaryOp(BinaryOp(IntLiteral(1), *, IntLiteral(2)), +, IntLiteral(3))))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_048():
    source = "void main() { x = (1 + 2) * 3; }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(AssignExpr(Identifier(x) = BinaryOp(BinaryOp(IntLiteral(1), +, IntLiteral(2)), *, IntLiteral(3))))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_049():
    source = "void main() { x = 1 - 2 - 3; }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(AssignExpr(Identifier(x) = BinaryOp(BinaryOp(IntLiteral(1), -, IntLiteral(2)), -, IntLiteral(3))))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_050():
    source = "void main() { x = 1 * 2 / 3; }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(AssignExpr(Identifier(x) = BinaryOp(BinaryOp(IntLiteral(1), *, IntLiteral(2)), /, IntLiteral(3))))]))])"
    assert str(ASTGenerator(source).generate()) == expected


# ==========================================
# G6: Logical & Relational Ops - 10 scenarios
# ==========================================

def test_ast_gen_051():
    source = "void main() { x = a == b; }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(AssignExpr(Identifier(x) = BinaryOp(Identifier(a), ==, Identifier(b))))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_052():
    source = "void main() { x = a != b; }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(AssignExpr(Identifier(x) = BinaryOp(Identifier(a), !=, Identifier(b))))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_053():
    source = "void main() { x = a < b; }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(AssignExpr(Identifier(x) = BinaryOp(Identifier(a), <, Identifier(b))))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_054():
    source = "void main() { x = a > b; }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(AssignExpr(Identifier(x) = BinaryOp(Identifier(a), >, Identifier(b))))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_055():
    source = "void main() { x = a <= b; }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(AssignExpr(Identifier(x) = BinaryOp(Identifier(a), <=, Identifier(b))))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_056():
    source = "void main() { x = a >= b; }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(AssignExpr(Identifier(x) = BinaryOp(Identifier(a), >=, Identifier(b))))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_057():
    source = "void main() { x = a && b; }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(AssignExpr(Identifier(x) = BinaryOp(Identifier(a), &&, Identifier(b))))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_058():
    source = "void main() { x = a || b; }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(AssignExpr(Identifier(x) = BinaryOp(Identifier(a), ||, Identifier(b))))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_059():
    source = "void main() { x = a || b && c; }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(AssignExpr(Identifier(x) = BinaryOp(Identifier(a), ||, BinaryOp(Identifier(b), &&, Identifier(c)))))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_060():
    source = "void main() { x = a && b || c; }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(AssignExpr(Identifier(x) = BinaryOp(BinaryOp(Identifier(a), &&, Identifier(b)), ||, Identifier(c))))]))])"
    assert str(ASTGenerator(source).generate()) == expected


# ==========================================
# G7: Unary, Prefix, Postfix - 10 scenarios
# ==========================================

def test_ast_gen_061():
    source = "void main() { !x; }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(PrefixOp(!Identifier(x)))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_062():
    source = "void main() { -x; }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(PrefixOp(-Identifier(x)))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_063():
    source = "void main() { +x; }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(PrefixOp(+Identifier(x)))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_064():
    source = "void main() { ++x; }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(PrefixOp(++Identifier(x)))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_065():
    source = "void main() { --x; }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(PrefixOp(--Identifier(x)))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_066():
    source = "void main() { x++; }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(PostfixOp(Identifier(x)++))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_067():
    source = "void main() { x--; }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(PostfixOp(Identifier(x)--))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_068():
    source = "void main() { -x++; }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(PrefixOp(-PostfixOp(Identifier(x)++)))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_069():
    source = "void main() { ++x.y; }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(PrefixOp(++MemberAccess(Identifier(x).y)))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_070():
    source = "void main() { obj.val--; }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ExprStmt(PostfixOp(MemberAccess(Identifier(obj).val)--))]))])"
    assert str(ASTGenerator(source).generate()) == expected


# ==========================================
# G8: Control Flow - If/Else - 10 scenarios
# ==========================================

def test_ast_gen_071():
    source = "void main() { if (x) x=1; }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([IfStmt(if Identifier(x) then ExprStmt(AssignExpr(Identifier(x) = IntLiteral(1))))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_072():
    source = "void main() { if (x) { x=1; } }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([IfStmt(if Identifier(x) then BlockStmt([ExprStmt(AssignExpr(Identifier(x) = IntLiteral(1)))]))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_073():
    source = "void main() { if (x) x=1; else y=2; }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([IfStmt(if Identifier(x) then ExprStmt(AssignExpr(Identifier(x) = IntLiteral(1))), else ExprStmt(AssignExpr(Identifier(y) = IntLiteral(2))))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_074():
    source = "void main() { if (x) { x=1; } else { y=2; } }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([IfStmt(if Identifier(x) then BlockStmt([ExprStmt(AssignExpr(Identifier(x) = IntLiteral(1)))]), else BlockStmt([ExprStmt(AssignExpr(Identifier(y) = IntLiteral(2)))]))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_075():
    source = "void main() { if (a) if (b) x=1; }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([IfStmt(if Identifier(a) then IfStmt(if Identifier(b) then ExprStmt(AssignExpr(Identifier(x) = IntLiteral(1)))))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_076():
    source = "void main() { if (a) if (b) x=1; else y=1; }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([IfStmt(if Identifier(a) then IfStmt(if Identifier(b) then ExprStmt(AssignExpr(Identifier(x) = IntLiteral(1))), else ExprStmt(AssignExpr(Identifier(y) = IntLiteral(1)))))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_077():
    source = "void main() { if (a) { x=1; } else if (b) { y=1; } }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([IfStmt(if Identifier(a) then BlockStmt([ExprStmt(AssignExpr(Identifier(x) = IntLiteral(1)))]), else IfStmt(if Identifier(b) then BlockStmt([ExprStmt(AssignExpr(Identifier(y) = IntLiteral(1)))])))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_078():
    source = "void main() { if (1 > 0) return 1; }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([IfStmt(if BinaryOp(IntLiteral(1), >, IntLiteral(0)) then ReturnStmt(return IntLiteral(1)))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_079():
    source = "void main() { if (x == y && z != 0) { return; } }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([IfStmt(if BinaryOp(BinaryOp(Identifier(x), ==, Identifier(y)), &&, BinaryOp(Identifier(z), !=, IntLiteral(0))) then BlockStmt([ReturnStmt(return)]))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_080():
    source = "void main() { if (!flag) x++; }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([IfStmt(if PrefixOp(!Identifier(flag)) then ExprStmt(PostfixOp(Identifier(x)++)))]))])"
    assert str(ASTGenerator(source).generate()) == expected


# ==========================================
# G9: Loops (While, For) - 10 scenarios
# ==========================================

def test_ast_gen_081():
    source = "void main() { while (1) {} }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([WhileStmt(while IntLiteral(1) do BlockStmt([]))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_082():
    source = "void main() { while (x < 10) x++; }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([WhileStmt(while BinaryOp(Identifier(x), <, IntLiteral(10)) do ExprStmt(PostfixOp(Identifier(x)++)))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_083():
    source = "void main() { for (;;) {} }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ForStmt(for None; None; None do BlockStmt([]))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_084():
    source = "void main() { for (int i=0;;) {} }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ForStmt(for VarDecl(IntType(), i = IntLiteral(0)); None; None do BlockStmt([]))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_085():
    source = "void main() { for (;i<10;) {} }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ForStmt(for None; BinaryOp(Identifier(i), <, IntLiteral(10)); None do BlockStmt([]))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_086():
    source = "void main() { for (;;i++) {} }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ForStmt(for None; None; PostfixOp(Identifier(i)++) do BlockStmt([]))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_087():
    source = "void main() { for (int i=0; i<10; i++) {} }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ForStmt(for VarDecl(IntType(), i = IntLiteral(0)); BinaryOp(Identifier(i), <, IntLiteral(10)); PostfixOp(Identifier(i)++) do BlockStmt([]))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_088():
    source = "void main() { for (i=0; i<10; i++) {} }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([ForStmt(for ExprStmt(AssignExpr(Identifier(i) = IntLiteral(0))); BinaryOp(Identifier(i), <, IntLiteral(10)); PostfixOp(Identifier(i)++) do BlockStmt([]))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_089():
    source = "void main() { while(1) { break; } }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([WhileStmt(while IntLiteral(1) do BlockStmt([BreakStmt()]))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_090():
    source = "void main() { while(1) { continue; } }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([WhileStmt(while IntLiteral(1) do BlockStmt([ContinueStmt()]))]))])"
    assert str(ASTGenerator(source).generate()) == expected


# ==========================================
# G10: Switch Case & Mix - 10 scenarios
# ==========================================

def test_ast_gen_091():
    source = "void main() { switch(x) {} }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([SwitchStmt(switch Identifier(x) cases [])]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_092():
    source = "void main() { switch(x) { case 1: } }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([SwitchStmt(switch Identifier(x) cases [CaseStmt(case IntLiteral(1): [])])]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_093():
    source = "void main() { switch(x) { default: } }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([SwitchStmt(switch Identifier(x) cases [], default DefaultStmt(default: []))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_094():
    source = "void main() { switch(x) { case 1: x=2; break; } }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([SwitchStmt(switch Identifier(x) cases [CaseStmt(case IntLiteral(1): [ExprStmt(AssignExpr(Identifier(x) = IntLiteral(2))), BreakStmt()])])]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_095():
    source = "void main() { switch(x) { case 1: break; default: x=0; } }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([SwitchStmt(switch Identifier(x) cases [CaseStmt(case IntLiteral(1): [BreakStmt()])], default DefaultStmt(default: [ExprStmt(AssignExpr(Identifier(x) = IntLiteral(0)))]))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_096():
    source = "void main() { switch(x) { case 1: case 2: break; } }"
    expected = "Program([FuncDecl(VoidType(), main, [], BlockStmt([SwitchStmt(switch Identifier(x) cases [CaseStmt(case IntLiteral(1): []), CaseStmt(case IntLiteral(2): [BreakStmt()])])]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_097():
    source = "struct Pt { float x; float y; }; struct Pt make_pt() { return {0.0, 0.0}; }"
    expected = "Program([StructDecl(Pt, [MemberDecl(FloatType(), x), MemberDecl(FloatType(), y)]), FuncDecl(StructType(Pt), make_pt, [], BlockStmt([ReturnStmt(return StructLiteral({FloatLiteral(0.0), FloatLiteral(0.0)}))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_098():
    source = "void mix() { auto a = 1; if (a>0) return a; else return 0; }"
    expected = "Program([FuncDecl(VoidType(), mix, [], BlockStmt([VarDecl(auto, a = IntLiteral(1)), IfStmt(if BinaryOp(Identifier(a), >, IntLiteral(0)) then ReturnStmt(return Identifier(a)), else ReturnStmt(return IntLiteral(0)))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_099():
    source = "int fact(int n) { if (n<=1) return 1; return n * fact(n-1); }"
    expected = "Program([FuncDecl(IntType(), fact, [Param(IntType(), n)], BlockStmt([IfStmt(if BinaryOp(Identifier(n), <=, IntLiteral(1)) then ReturnStmt(return IntLiteral(1))), ReturnStmt(return BinaryOp(Identifier(n), *, FuncCall(fact, [BinaryOp(Identifier(n), -, IntLiteral(1))])))]))])"
    assert str(ASTGenerator(source).generate()) == expected

def test_ast_gen_100():
    source = "void complex_test() { struct Data d; for(int i=0; i<10; i++) { if (i%2==0) { d.x = i; } else { continue; } } }"
    expected = "Program([FuncDecl(VoidType(), complex_test, [], BlockStmt([VarDecl(StructType(Data), d), ForStmt(for VarDecl(IntType(), i = IntLiteral(0)); BinaryOp(Identifier(i), <, IntLiteral(10)); PostfixOp(Identifier(i)++) do BlockStmt([IfStmt(if BinaryOp(BinaryOp(Identifier(i), %, IntLiteral(2)), ==, IntLiteral(0)) then BlockStmt([ExprStmt(AssignExpr(MemberAccess(Identifier(d).x) = Identifier(i)))]), else BlockStmt([ContinueStmt()]))]))]))])"
    assert str(ASTGenerator(source).generate()) == expected
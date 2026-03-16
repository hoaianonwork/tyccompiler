"""
AST Generation module for TyC programming language.
This module contains the ASTGeneration class that converts parse trees
into Abstract Syntax Trees using the visitor pattern.
"""

from functools import reduce
from build.TyCVisitor import TyCVisitor
from build.TyCParser import TyCParser
from src.utils.nodes import *


class ASTGeneration(TyCVisitor):
    """AST Generation visitor for TyC language."""

    # Program n toplevel decl

    def visitProgram(self, ctx: TyCParser.ProgramContext):
        decls = self.visit(ctx.declaration_list())
        return Program(decls)

    def visitDeclaration_list(self, ctx: TyCParser.Declaration_listContext):
        if ctx.getChildCount() == 0:
            return []
        decl = self.visit(ctx.declaration())
        return [decl] + self.visit(ctx.declaration_list())

    def visitDeclaration(self, ctx: TyCParser.DeclarationContext):
        return self.visit(ctx.getChild(0))

    def visitStruct_declaration(self, ctx: TyCParser.Struct_declarationContext):
        name = ctx.ID().getText()
        members = self.visit(ctx.struct_member_list())
        return StructDecl(name, members)

    def visitStruct_member_list(self, ctx: TyCParser.Struct_member_listContext):
        if ctx.getChildCount() == 0:
            return []
        member_type = self.visit(ctx.getChild(0))  # Kích hoạt visitType
        name = ctx.ID().getText()
        return [MemberDecl(member_type, name)] + self.visit(ctx.struct_member_list())

    def visitFunction(self, ctx: TyCParser.FunctionContext):
        return_type = self.visit(ctx.return_type())
        name = ctx.ID().getText()
        params = self.visit(ctx.parameter_list())
        body = BlockStmt(self.visit(ctx.statement_list()))
        return FuncDecl(return_type, name, params, body)

    # type system n parameter
    def visitReturn_type(self, ctx: TyCParser.Return_typeContext):
        if ctx.getChildCount() == 0:
            return None  # Epsilon cho inferred return type
        if ctx.INT(): return IntType()
        if ctx.FLOAT(): return FloatType()
        if ctx.STRING(): return StringType()
        if ctx.VOID(): return VoidType()
        if ctx.STRUCT(): return StructType(ctx.ID().getText())
        return None

    def visitParameter_list(self, ctx: TyCParser.Parameter_listContext):
        if ctx.getChildCount() == 0:
            return []
        return self.visit(ctx.non_empty_parameter_list())

    def visitNon_empty_parameter_list(self, ctx: TyCParser.Non_empty_parameter_listContext):
        param = self.visit(ctx.parameter())
        if ctx.non_empty_parameter_list():
            return [param] + self.visit(ctx.non_empty_parameter_list())
        return [param]

    def visitParameter(self, ctx: TyCParser.ParameterContext):
        param_type = self.visit(ctx.getChild(0))
        name = ctx.ID().getText()
        return Param(param_type, name)

    def visitType(self, ctx: TyCParser.TypeContext):
        if ctx.INT(): return IntType()
        if ctx.FLOAT(): return FloatType()
        if ctx.STRING(): return StringType()
        if ctx.STRUCT(): return StructType(ctx.ID().getText())

    # statements

    def visitStatement_list(self, ctx: TyCParser.Statement_listContext):
        if ctx.getChildCount() == 0:
            return []
        return [self.visit(ctx.statement())] + self.visit(ctx.statement_list())

    def visitStatement(self, ctx: TyCParser.StatementContext):
        return self.visit(ctx.getChild(0))

    def visitVardcl_statement(self, ctx: TyCParser.Vardcl_statementContext):
        is_auto = ctx.AUTO() is not None
        name = ctx.ID().getText()
        var_type = None if is_auto else self.visit(ctx.getChild(0))
        
        init_value = None
        if ctx.ASSIGN():
            init_value = self.visit(ctx.expression())
            
        return VarDecl(var_type, name, init_value)

    def visitBlock_statement(self, ctx: TyCParser.Block_statementContext):
        return BlockStmt(self.visit(ctx.statement_list()))

    def visitIf_statement(self, ctx: TyCParser.If_statementContext):
        cond = self.visit(ctx.expression())
        then_stmt = self.visit(ctx.statement(0))
        else_stmt = self.visit(ctx.statement(1)) if ctx.statement(1) else None
        return IfStmt(cond, then_stmt, else_stmt)

    def visitWhile_statement(self, ctx: TyCParser.While_statementContext):
        cond = self.visit(ctx.expression())
        body = self.visit(ctx.statement())
        return WhileStmt(cond, body)

    def visitFor_statement(self, ctx: TyCParser.For_statementContext):
        init = self.visit(ctx.init())
        cond = self.visit(ctx.condition())
        update = self.visit(ctx.update())
        body = self.visit(ctx.statement())
        return ForStmt(init, cond, update, body)

    def visitInit(self, ctx: TyCParser.InitContext):
        if ctx.vardcl_statement():
            return self.visit(ctx.vardcl_statement())
        if ctx.assignment_expression():
            return ExprStmt(self.visit(ctx.assignment_expression()))
        return None

    def visitCondition(self, ctx: TyCParser.ConditionContext):
        if ctx.expression():
            return self.visit(ctx.expression())
        return None

    def visitUpdate(self, ctx: TyCParser.UpdateContext):
        if ctx.assignment_expression():
            return self.visit(ctx.assignment_expression())
        if ctx.increment_decrement_only():
            return self.visit(ctx.increment_decrement_only())
        return None

    def visitIncrement_decrement_only(self, ctx: TyCParser.Increment_decrement_onlyContext):
        if ctx.postfix_expression():
            op = ctx.INCOP().getText() if ctx.INCOP() else ctx.DECOP().getText()
            return PostfixOp(op, self.visit(ctx.postfix_expression()))
        if ctx.unary_expression():
            op = ctx.INCOP().getText() if ctx.INCOP() else ctx.DECOP().getText()
            return PrefixOp(op, self.visit(ctx.unary_expression()))

    def visitSwitch_statement(self, ctx: TyCParser.Switch_statementContext):
        expr = self.visit(ctx.expression())
        cases, default_case = self.visit(ctx.switch_body())
        return SwitchStmt(expr, cases, default_case)

    def visitSwitch_body(self, ctx: TyCParser.Switch_bodyContext):
        if ctx.default_clause():
            cases1 = self.visit(ctx.case_list(0))
            default_case = self.visit(ctx.default_clause())
            cases2 = self.visit(ctx.case_list(1))
            return cases1 + cases2, default_case
        else:
            cases = self.visit(ctx.case_list(0))
            return cases, None

    def visitCase_list(self, ctx: TyCParser.Case_listContext):
        if ctx.getChildCount() == 0:
            return []
        return [self.visit(ctx.case_clause())] + self.visit(ctx.case_list())

    def visitCase_clause(self, ctx: TyCParser.Case_clauseContext):
        expr = self.visit(ctx.case_expression())
        stmts = self.visit(ctx.statement_list())
        return CaseStmt(expr, stmts)

    def visitDefault_clause(self, ctx: TyCParser.Default_clauseContext):
        stmts = self.visit(ctx.statement_list())
        return DefaultStmt(stmts)

    def visitCase_expression(self, ctx: TyCParser.Case_expressionContext):
        return self.visit(ctx.expression())

    def visitBreak_statement(self, ctx: TyCParser.Break_statementContext):
        return BreakStmt()

    def visitContinue_statement(self, ctx: TyCParser.Continue_statementContext):
        return ContinueStmt()

    def visitExpression_statement(self, ctx: TyCParser.Expression_statementContext):
        return ExprStmt(self.visit(ctx.expression()))

    def visitReturn_statement(self, ctx: TyCParser.Return_statementContext):
        expr = self.visit(ctx.expression()) if ctx.expression() else None
        return ReturnStmt(expr)

    # expressions

    def visitExpression(self, ctx: TyCParser.ExpressionContext):
        return self.visit(ctx.assignment_expression())

    def visitAssignment_expression(self, ctx: TyCParser.Assignment_expressionContext):
        if ctx.ASSIGN():
            lhs = self.visit(ctx.postfix_expression())
            rhs = self.visit(ctx.assignment_expression())
            return AssignExpr(lhs, rhs)
        return self.visit(ctx.logical_or_expression())

    def _visitBinaryOp(self, ctx):
        if ctx.getChildCount() == 1:
            return self.visit(ctx.getChild(0))
        left = self.visit(ctx.getChild(0))
        op = ctx.getChild(1).getText()
        right = self.visit(ctx.getChild(2))
        return BinaryOp(left, op, right)

    # Map
    visitLogical_or_expression = _visitBinaryOp
    visitLogical_and_expression = _visitBinaryOp
    visitEquality_expression = _visitBinaryOp
    visitRelational_expression = _visitBinaryOp
    visitAdditive_expression = _visitBinaryOp
    visitMultiplicative_expression = _visitBinaryOp

    def visitUnary_expression(self, ctx: TyCParser.Unary_expressionContext):
        if ctx.getChildCount() == 1:
            return self.visit(ctx.postfix_expression())
        op = ctx.getChild(0).getText()
        expr = self.visit(ctx.unary_expression())
        return PrefixOp(op, expr)

    def visitPostfix_expression(self, ctx: TyCParser.Postfix_expressionContext):
        if ctx.getChildCount() == 1:
            return self.visit(ctx.primary_expression())
        
        # postfix_expression DOT ID
        if ctx.DOT():
            obj = self.visit(ctx.postfix_expression())
            member = ctx.ID().getText()
            return MemberAccess(obj, member)
        
        # postfix_expression '(' argument_list ')'
        if ctx.LB(): 
            func_expr = self.visit(ctx.postfix_expression())
            name = func_expr.name if isinstance(func_expr, Identifier) else ctx.postfix_expression().getText()
            args = self.visit(ctx.argument_list())
            return FuncCall(name, args)
            
        # postfix_expression INCOP | postfix_expression DECOP
        if ctx.INCOP() or ctx.DECOP():
            obj = self.visit(ctx.postfix_expression())
            op = ctx.INCOP().getText() if ctx.INCOP() else ctx.DECOP().getText()
            return PostfixOp(op, obj)

    def visitPrimary_expression(self, ctx: TyCParser.Primary_expressionContext):
        if ctx.ID():
            return Identifier(ctx.ID().getText())
        if ctx.literal():
            return self.visit(ctx.literal())
        if ctx.struct_literal():
            return self.visit(ctx.struct_literal())
        if ctx.expression():
            return self.visit(ctx.expression())

    def visitStruct_literal(self, ctx: TyCParser.Struct_literalContext):
        return StructLiteral(self.visit(ctx.argument_list()))

    def visitLiteral(self, ctx: TyCParser.LiteralContext):
        if ctx.INTLIT():
            return IntLiteral(int(ctx.INTLIT().getText()))
        if ctx.FLOATLIT():
            return FloatLiteral(float(ctx.FLOATLIT().getText()))
        if ctx.STRINGLIT():
            return StringLiteral(ctx.STRINGLIT().getText())

    def visitArgument_list(self, ctx: TyCParser.Argument_listContext):
        if ctx.getChildCount() == 0:
            return []
        return self.visit(ctx.non_empty_argument_list())

    def visitNon_empty_argument_list(self, ctx: TyCParser.Non_empty_argument_listContext):
        expr = self.visit(ctx.expression())
        if ctx.non_empty_argument_list():
            return [expr] + self.visit(ctx.non_empty_argument_list())
        return [expr]

from typing import List, Tuple, Any
from .ast_nodes import *

class Parser:
    def __init__(self, tokens: List[Tuple[str, Any, int]]):
        self.tokens = tokens
        self.pos = 0

    def current_token(self) -> Tuple[str, Any, int]:
        if self.pos < len(self.tokens):
            return self.tokens[self.pos]
        return self.tokens[-1]

    def consume(self, expected_type: str) -> Any:
        kind, value, line = self.current_token()
        if kind == expected_type:
            self.pos += 1
            return value
        raise SyntaxError(f"Expected '{expected_type}' but got '{kind}' at line {line}")

    def parse(self) -> ProgramNode:
        statements = []
        while self.current_token()[0] != 'EOF':
            stmt = self.parse_statement()
            if stmt:
                statements.append(stmt)
        return ProgramNode(statements)

    def parse_statement(self) -> ASTNode:
        kind, value, line = self.current_token()
        
        if kind == 'ID' and self._peek(1) == 'ASSIGN' and self._peek(2) == 'MLEBU':
            var_name = self.consume('ID')
            self.consume('ASSIGN')
            self.consume('MLEBU')
            self.consume('LPAREN')
            self.consume('RPAREN')
            return InputNode(var_name)
            
        elif kind == 'ID':
            var_name = self.consume('ID')
            self.consume('ASSIGN')
            expr = self.parse_expression()
            return AssignNode(var_name, expr)
            
        elif kind == 'TULIS':
            self.consume('TULIS')
            self.consume('LPAREN')
            expr = self.parse_expression()
            self.consume('RPAREN')
            return PrintNode(expr)
            
        elif kind == 'YEN':
            self.consume('YEN')
            condition = self.parse_expression()
            self.consume('LBRACE')
            body = []
            while self.current_token()[0] not in ('RBRACE', 'EOF'):
                body.append(self.parse_statement())
            self.consume('RBRACE')
            return IfNode(condition, body)
            
        raise SyntaxError(f"Unknown statement '{value}' at line {line}")

    def parse_expression(self) -> ASTNode:
        left = self.parse_primary()
        if self.current_token()[0] == 'OP':
            op = self.consume('OP')
            right = self.parse_primary()
            return BinOpNode(left, op, right)
        return left

    def parse_primary(self) -> ASTNode:
        kind, value, line = self.current_token()
        if kind == 'NUMBER':
            return LiteralNode(self.consume('NUMBER'))
        elif kind == 'ID':
            return VariableNode(self.consume('ID'))
        raise SyntaxError(f"Invalid expression '{value}' at line {line}")

    def _peek(self, offset: int) -> str:
        if self.pos + offset < len(self.tokens):
            return self.tokens[self.pos + offset][0]
        return 'EOF'
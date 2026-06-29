from .ast_nodes import *

class CodeGenerator:
    def __init__(self):
        self.indent_level = 0

    def generate(self, node: ASTNode) -> str:
        indent = "    " * self.indent_level
        if isinstance(node, ProgramNode):
            return "".join(self.generate(stmt) for stmt in node.statements)
            
        elif isinstance(node, AssignNode):
            return f"{indent}{node.var_name} = {self.generate_expr(node.value_node)}\n"
            
        elif isinstance(node, InputNode):
            return f"{indent}{node.var_name} = int(input('Mlebuake nilai kanggo {node.var_name}: '))\n"
            
        elif isinstance(node, PrintNode):
            return f"{indent}print({self.generate_expr(node.expression_node)})\n"
            
        elif isinstance(node, IfNode):
            code = f"{indent}if {self.generate_expr(node.condition_node)}:\n"
            self.indent_level += 1
            body_code = "".join(self.generate(stmt) for stmt in node.body_nodes)
            if not body_code:
                body_code = f"{indent}    pass\n"
            self.indent_level -= 1
            return code + body_code
            
    def generate_expr(self, node: ASTNode) -> str:
        if isinstance(node, LiteralNode):
            return str(node.value)
        elif isinstance(node, VariableNode):
            return node.name
        elif isinstance(node, BinOpNode):
            return f"{self.generate_expr(node.left)} {node.op} {self.generate_expr(node.right)}"
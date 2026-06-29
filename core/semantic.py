from .ast_nodes import *

class SemanticAnalyzer:
    def __init__(self):
        self.declared_variables = set()

    def analyze(self, node: ASTNode):
        if isinstance(node, ProgramNode):
            for stmt in node.statements:
                self.analyze(stmt)
        elif isinstance(node, AssignNode):
            self.analyze(node.value_node)
            self.declared_variables.add(node.var_name)
        elif isinstance(node, InputNode):
            self.declared_variables.add(node.var_name)
        elif isinstance(node, PrintNode):
            self.analyze(node.expression_node)
        elif isinstance(node, IfNode):
            self.analyze(node.condition_node)
            for stmt in node.body_nodes:
                self.analyze(stmt)
        elif isinstance(node, BinOpNode):
            self.analyze(node.left)
            self.analyze(node.right)
        elif isinstance(node, VariableNode):
            if node.name not in self.declared_variables:
                raise NameError(f"Semantic Error: Variable '{node.name}' is referenced before assignment.")
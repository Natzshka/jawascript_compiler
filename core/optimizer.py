from .ast_nodes import *

class Optimizer:
    def optimize(self, node: ASTNode) -> ASTNode:
        if isinstance(node, ProgramNode):
            return ProgramNode([self.optimize(stmt) for stmt in node.statements])
        elif isinstance(node, AssignNode):
            return AssignNode(node.var_name, self.optimize(node.value_node))
        elif isinstance(node, PrintNode):
            return PrintNode(self.optimize(node.expression_node))
        elif isinstance(node, IfNode):
            return IfNode(self.optimize(node.condition_node), [self.optimize(stmt) for stmt in node.body_nodes])
        elif isinstance(node, BinOpNode):
            left = self.optimize(node.left)
            right = self.optimize(node.right)
            
            if isinstance(left, LiteralNode) and isinstance(right, LiteralNode):
                if node.op == '+': return LiteralNode(left.value + right.value)
                if node.op == '-': return LiteralNode(left.value - right.value)
                if node.op == '*': return LiteralNode(left.value * right.value)
                if node.op == '/': return LiteralNode(left.value // right.value)
                
            return BinOpNode(left, node.op, right)
        return node
from dataclasses import dataclass
from typing import List, Any

class ASTNode:
    pass

@dataclass
class ProgramNode(ASTNode):
    statements: List[ASTNode]

@dataclass
class LiteralNode(ASTNode):
    value: int

@dataclass
class VariableNode(ASTNode):
    name: str

@dataclass
class AssignNode(ASTNode):
    var_name: str
    value_node: ASTNode

@dataclass
class InputNode(ASTNode):
    var_name: str

@dataclass
class PrintNode(ASTNode):
    expression_node: ASTNode

@dataclass
class BinOpNode(ASTNode):
    left: ASTNode
    op: str
    right: ASTNode

@dataclass
class IfNode(ASTNode):
    condition_node: ASTNode
    body_nodes: List[ASTNode]
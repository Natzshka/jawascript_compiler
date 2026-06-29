import re
from typing import List, Tuple

TOKEN_SPECIFICATION = [
    ('YEN',      r'\byen\b'),
    ('TULIS',    r'\btulis\b'),
    ('MLEBU',    r'\bmlebu\b'),
    ('NUMBER',   r'\d+'),
    ('ID',       r'[a-zA-Z_]\w*'),
    ('ASSIGN',   r'='),
    ('OP',       r'[><+\-*/]'),
    ('LBRACE',   r'\{'),
    ('RBRACE',   r'\}'),
    ('LPAREN',   r'\('),
    ('RPAREN',   r'\)'),
    ('NEWLINE',  r'\n'),
    ('SKIP',     r'[ \t]+'),
    ('MISMATCH', r'.'),
]

class Lexer:
    def __init__(self, source_code: str):
        self.source_code = source_code

    def tokenize(self) -> List[Tuple[str, Any, int]]:
        tokens = []
        line_num = 1
        line_start = 0
        tok_regex = '|'.join(f'(?P<{name}>{pattern})' for name, pattern in TOKEN_SPECIFICATION)
        
        for mo in re.finditer(tok_regex, self.source_code):
            kind = mo.lastgroup
            value = mo.group(kind)
            column = mo.start() - line_start
            
            if kind == 'NUMBER':
                value = int(value)
            elif kind == 'NEWLINE':
                line_start = mo.end()
                line_num += 1
                continue
            elif kind == 'SKIP':
                continue
            elif kind == 'MISMATCH':
                raise SyntaxError(f"Unexpected character '{value}' at line {line_num}, col {column}")
            
            tokens.append((kind, value, line_num))
        
        tokens.append(('EOF', None, line_num))
        return tokens
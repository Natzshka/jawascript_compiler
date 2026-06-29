import sys
import logging
from core.lexer import Lexer
from core.parser import Parser
from core.semantic import SemanticAnalyzer
from core.optimizer import Optimizer
from core.generator import CodeGenerator

logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')

def compile_source(source_code: str, execute: bool = True):
    try:
        logging.info("Starting Lexical Analysis...")
        lexer = Lexer(source_code)
        tokens = lexer.tokenize()

        logging.info("Starting Parsing...")
        parser = Parser(tokens)
        ast = parser.parse()

        logging.info("Starting Semantic Analysis...")
        semantic = SemanticAnalyzer()
        semantic.analyze(ast)

        logging.info("Starting Code Optimization...")
        optimizer = Optimizer()
        optimized_ast = optimizer.optimize(ast)

        logging.info("Generating Target Code...")
        generator = CodeGenerator()
        target_code = generator.generate(optimized_ast)

        print("\n--- COMPILED TARGET CODE ---")
        print(target_code)
        print("----------------------------\n")

        if execute:
            logging.info("Executing Target Code...\n")
            exec(target_code)

    except Exception as e:
        logging.error(f"Compilation Failed: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    sample_jawa = """
    angka = 10 + 20
    tulis(angka)
    
    pilihan = mlebu()
    yen pilihan > 5 {
        tulis(pilihan)
    }
    """
    compile_source(sample_jawa)
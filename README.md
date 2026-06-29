# Compiler Mini: JawaScript 

Proyek ini adalah implementasi *Mini Compiler* untuk bahasa pemrograman esoterik berbasis Bahasa Jawa ("JawaScript"). Proyek ini dirancang untuk memenuhi kriteria evaluasi mata kuliah Teknik Kompilasi, yang mencakup tahapan lengkap dari kode sumber hingga eksekusi (transpilasi ke Python).

**Penulis:** Jonathan Pramudita

---

## 📂 Struktur Direktori

```text
jawascript_compiler/
├── core/
│   ├── __init__.py
│   ├── ast_nodes.py      # Definisi struktur Abstract Syntax Tree (AST)
│   ├── lexer.py          # Tokenizer / Lexical Analyzer
│   ├── parser.py         # Syntax Analyzer (Grammar to AST)
│   ├── semantic.py       # Pengecekan aturan logika (undeclared variables)
│   ├── optimizer.py      # Optimasi kode (Constant Folding)
│   └── generator.py      # Transpilasi AST menjadi kode target (Python)
├── main.py               # Entry point untuk menjalankan kompilator
└── README.md             # Dokumentasi proyek
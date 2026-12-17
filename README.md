# DSL Compiler

Compilers course project: a DSL implemented with **ANTLR4** and **Python**.

## Language requirements
- **Primitive types:** `int`, `float`, `string`
- **Variables:** declaration, assignment, storage, and block scope
- **Control flow:** `if` / `else` and `while` loop
- **Domain-native commands:** `(...)` and `(...)`

## How to set up and run
1. **Install Python dependencies:**
   ```bash
   pip install antlr4-python3-runtime antlr4-tools

# How to Run

## Prerequisites
- **Python 3** (with `pip`)
- **Java** (required for ANTLR4)

## Step by Step
Inside the `dsl_project` folder, run:

```bash
pip install antlr4-python3-runtime
antlr4 -Dlanguage=Python3 -visitor valyriaDSL.g4
python main.py test/valid.dsl
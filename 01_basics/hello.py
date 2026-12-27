from hello_world import say_hello

say_hello("arijit")

"""
Python inner working

>>> python hello.py (for windows)
>>> python3 hello.py (for Linux and macOS)

++++++++++++++                      ++++++++++
+ py script  + ===> Byte Codes ===> + py vm  + (python virtual machine)
++++++++++++++                      ++++++++++

1. Compile to byte code. (low level & platform independent)
- Byte code runs faster
- .pyc file is compiled python

__pycache__  (Source changes & python version)
    hello_world.cpython-314.pyc (standard cpython with version 3.14)

    works only for imported files
    not top level files

    hello.py (top level)
        |__ hello_world.py (imporded in top level)
  
Python virtual machine (PVM)
- Code loop to iterate byte code
- Python runtime engine
- Also known as python interpreter
"""

"""
Byte code is not machine code
- Python specific interpretotion
- cpython (standard implementation), jython, iron python, stackless, pypy
"""

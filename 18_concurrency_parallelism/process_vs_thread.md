# Process vs Thread

A process is an instance of a running program. 
When you execute a Python file, the operating system creates a process to run it.

```python
python app.py
python worker.py
```

Here OS create two process to run this two py script

Each process has its own memory space and Python interpreter.

OS

- Process 1 (memory)
- Process 2 (memory)

### A thread is a unit of execution inside a process (A single process can have multiple threads).

For example, your Python application might use:

- Thread 1: Download a file.
- Thread 2: Process a user request.
- Thread 3: Write data to a file.

All these threads belong to the same process.

---

Process

Process memory

Thread 1, Thread 2, Thread 3

Threads share the process's memory and resources, but each thread has its own execution stack.

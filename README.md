# 🐍 Learning Python — From Basics to Advanced

A hands-on, practice-driven Python learning repository that walks through the language from **first principles** to **modern, production-style Python**.

Every topic is paired with runnable examples, practice problems, or mini projects, organized in the order a beginner should learn them.

![Python](https://img.shields.io/badge/Python-3.14%2B-3776AB?logo=python&logoColor=white)
![uv](https://img.shields.io/badge/managed%20with-uv-DE5FE9)
![Status](https://img.shields.io/badge/progress-23%2F23%20topics%20covered-brightgreen)

---

## 📖 Overview

- **23 structured topic folders** (`00` → `21`, with `04` split into iterators and generators) following a logical progression.
- **Practice-first**: 40+ coding exercises with solutions (`questions.md` / `solution.md`).
- **3 mini projects**: trivia game, password generator, and JSON-backed todo list.
- **Real-world libraries**: SQLite, REST APIs, MongoDB, Pydantic, standard-library concurrency, and more.
- **No fluff**: short, focused scripts that demonstrate one concept at a time.

---

## 🗺️ Learning Roadmap

| # | Module | What You'll Learn | Key Files |
|---|--------|-------------------|-----------|
| 00 | [Virtual Environment](00_virtual_env) | Isolated environments, `pip`, dependency pinning with `requirements.txt` | `app.py`, `requirements.txt` |
| 01 | [Basics](01_basics) | Variables, numbers, strings, lists, tuples, sets, dicts, data types, first programs & imports | `1_chapter.py` – `6_chapter.py`, `datatypes.md`, `hello_world.py` |
| 02 | [Conditionals](02_conditionals) | `if` / `elif` / `else`, nested conditions, ternary expressions, walrus operator `:=` | [questions.md](02_conditionals/questions.md), `01_solution.py` – `10_solution.py` |
| 03 | [Loops](03_loops) | `for`, `while`, `break` / `continue`, `range`, `enumerate`, `zip` | [question.md](03_loops/question.md), `enumerate.py`, `zip.py` |
| 04a | [Iterators](04_iterators) | Iteration protocol, `__iter__` / `__next__`, custom iterators (custom `range`) | `iter.py`, `custom_range.py` |
| 04b | [Generators](04_generators) | `yield`, lazy evaluation, infinite generators, `.send()` into generators | `generators_and_yield.py`, `infinite_generator.py`, `send_value_to_generator.py` |
| 05 | [Functions](05_functions) | Parameters, return values, defaults, lambdas, `*args`, `**kwargs`, recursion, generators | [questions.md](05_functions/questions.md), `01_solution.py` – `10_solution.py` |
| 06 | [Scope](06_scope) | LEGB rule, global vs local, closures and lexical scoping | `index.py`, `closer.py` |
| 07 | [OOP](07_oop) | Classes & objects, `self`, class/static methods, encapsulation, inheritance, composition, polymorphism, properties, MRO, attribute shadowing | [questions.md](07_oop/questions.md), `solutions.py`, `mro.py`, `class_method.py`, `inheritance_composition.py` |
| 08 | [Decorators](08_decorators) | Function wrappers, `functools.wraps`, timing, debugging, caching, retry decorators | [solution.md](08_decorators/solution.md), `practice.py`, `retry_decorator.py` |
| 09 | [Error Handling](09_error_handling) | `try` / `except` / `finally`, file I/O, JSON persistence, building a CLI manager | `file_error_handling.py`, `youtube_manager.py` |
| 10 | [Database](10_database) | SQLite connections, tables, CRUD operations, parameterized queries | `youtube_videos_manager.py` |
| 11 | [API Handling](11_api_handling) | HTTP requests with `requests`, consuming JSON APIs, error handling | `main.py` |
| 12 | [PyMongo](12_pymongo) | MongoDB CRUD with `pymongo`, documents, `ObjectId` | `main.py` |
| 13 | [`__name__`](13__name__) | Modules vs scripts, `if __name__ == "__main__":`, import behavior | `app.py`, `calculator.py` |
| 14 | [Dunder Methods](14_dunder_methods) | `__str__`, `__repr__`, operator overloading, protocol methods, linked list implementation | `str_repr.py`, `inventory_items.py`, `linked_list.py` |
| 15 | [Context Managers](15_context_managers) | `with` statement, `__enter__` / `__exit__`, `@contextmanager` | `basic.py`, `custom.py`, `contextmanager.py` |
| 16 | [Projects](16_projects) | Applying everything to build small real applications | `01_trivia_game.py`, `02_random_password_generator.py`, `03_todo_list.py` |
| 17 | [Comprehensions](17_comprehensions) | List & set comprehensions, filtering and transforming data declaratively | `list.py`, `set.py` |
| 18 | [Concurrency & Parallelism](18_concurrency_parallelism) | Threads vs processes, the GIL, locks, race conditions, `Queue` for inter-process communication | [process_vs_thread.md](18_concurrency_parallelism/process_vs_thread.md), `01_threading.py` – `06_process_queue.py` |
| 19 | [Asyncio](19_asyncio) | `async` / `await`, coroutines, concurrent tasks, `aiohttp`, mixing threads/processes with asyncio, daemon threads, deadlocks | `01_basics.py` – `08_daedlock.py` |
| 20 | [Pydantic](20_pydantic) | Data validation with `BaseModel`, `Field`, `EmailStr`, field/model validators, computed fields | `base_model.py`, `field.py`, `field_validation.py`, `computed_property.py` |
| 21 | [Dependency Injection](21_dependency_injection) | Loose coupling, injecting dependencies, swapping real DB for test doubles, testability | `problem.py`, `solutation.py` |

### Suggested Phases

1. **Foundations** — `00` → `03`: environment setup, data types, conditionals, loops.
2. **Core Python** — `04` → `06`: iterators, generators, functions, scope & closures.
3. **Object-Oriented & Advanced Patterns** — `07`, `08`, `09`, `13`, `14`, `15`: OOP, decorators, errors, modules, magic methods, context managers.
4. **Data, APIs & Storage** — `10`, `11`, `12`: databases, REST APIs, MongoDB.
5. **Real Projects & Modern Python** — `16` → `21`: projects, comprehensions, concurrency, asyncio, Pydantic, dependency injection.

---

## 🧩 Practice Problem Sets

Each set contains problems in collapsible `<details>` blocks with matching solutions:

| Topic | Problems | Solutions |
|-------|----------|-----------|
| Conditionals | [questions.md](02_conditionals/questions.md) | `01_solution.py` – `10_solution.py` |
| Loops | [question.md](03_loops/question.md) | `01_solution.py` – `10_solution.py` |
| Functions | [questions.md](05_functions/questions.md) | `01_solution.py` – `10_solution.py` |
| OOP | [questions.md](07_oop/questions.md) | `solutions.py`, `10_solution.py` |
| Decorators | [solution.md](08_decorators/solution.md) | `01_solution.py` – `03_solution.py`, `retry_decorator.py` |

> Try solving each problem yourself before opening the solution file.

---

## 🚀 Mini Projects

| Project | Concepts Used | File |
|---------|---------------|------|
| 🎯 Trivia Game | Dictionaries, `random`, loops, conditionals, user input | [01_trivia_game.py](16_projects/01_trivia_game.py) |
| 🔐 Random Password Generator | `random`, `string`, functions, CLI interaction | [02_random_password_generator.py](16_projects/02_random_password_generator.py) |
| ✅ Todo List (CLI) | File I/O, `json`, CRUD operations, filtering, `enumerate` | [03_todo_list.py](16_projects/03_todo_list.py) |

Two larger practice builds also appear earlier in the flow:

- **YouTube Video Manager (file-based)** — JSON + exception handling → [09_error_handling/youtube_manager.py](09_error_handling/youtube_manager.py)
- **YouTube Video Manager (SQLite)** — database CRUD → [10_database/youtube_videos_manager.py](10_database/youtube_videos_manager.py)

---

## ⚙️ Setup

**Prerequisite:** Python **3.14+** (pinned in `.python-version`).

### Option 1 — Using `uv` (recommended)

```bash
uv sync
uv run python 01_basics/hello_world.py
```

### Option 2 — Using `venv` + `pip`

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

pip install -r 00_virtual_env/requirements.txt
```

### Module-specific dependencies

Install only what a module needs before running its scripts:

```bash
pip install -r 00_virtual_env/requirements.txt     # Flask demo
pip install -r 11_api_handling/requirements.txt    # requests
pip install -r 12_pymongo/requirements.txt         # pymongo
pip install -r 20_pydantic/requirements.txt        # pydantic
pip install aiohttp                                # 19_asyncio/03_web_request.py
```

---

## ▶️ How to Run Examples

Run any script from the repository root:

```bash
python 01_basics/hello_world.py
python 02_conditionals/01_solution.py
python 03_loops/06_solution.py
python 07_oop/solutions.py
python 08_decorators/01_solution.py
python 16_projects/03_todo_list.py
```

Some scripts are interactive and read from `input()`, while others are standalone demonstrations that print their output directly.

---

## 📁 Repository Structure

```text
learning-python/
├── 00_virtual_env/          # Environment & dependency management
├── 01_basics/               # Core data types and first programs
├── 02_conditionals/         # Decision making + 10 exercises
├── 03_loops/                # Iteration + 10 exercises
├── 04_iterators/            # Custom iterators and iteration protocol
├── 04_generators/           # Generators, yield, send()
├── 05_functions/            # Functions + 10 exercises
├── 06_scope/                # LEGB and closures
├── 07_oop/                  # OOP concepts + exercises
├── 08_decorators/           # Decorator patterns + exercises
├── 09_error_handling/       # Exceptions and file-based JSON manager
├── 10_database/             # SQLite CRUD manager
├── 11_api_handling/         # REST API consumption
├── 12_pymongo/              # MongoDB with PyMongo
├── 13__name__/              # Module execution semantics
├── 14_dunder_methods/       # Magic methods and operator overloading
├── 15_context_managers/     # Custom context managers
├── 16_projects/             # Trivia game, password generator, todo list
├── 17_comprehensions/       # List and set comprehensions
├── 18_concurrency_parallelism/  # Threads, processes, GIL, locks
├── 19_asyncio/              # Async programming and concurrency
├── 20_pydantic/             # Data validation and models
├── 21_dependency_injection/ # Dependency injection pattern
├── pyproject.toml
└── README.md
```

---

## ✅ Progress Tracker

- [x] `00` Virtual Environment
- [x] `01` Basics
- [x] `02` Conditionals
- [x] `03` Loops
- [x] `04` Iterators & Generators
- [x] `05` Functions
- [x] `06` Scope & Closures
- [x] `07` OOP
- [x] `08` Decorators
- [x] `09` Error Handling
- [x] `10` Database (SQLite)
- [x] `11` API Handling
- [x] `12` PyMongo
- [x] `13` `__name__` & Modules
- [x] `14` Dunder Methods
- [x] `15` Context Managers
- [x] `16` Mini Projects
- [x] `17` Comprehensions
- [x] `18` Concurrency & Parallelism
- [x] `19` Asyncio
- [x] `20` Pydantic
- [x] `21` Dependency Injection

---

## 👤 Author

**Arijit Mondal**
- Email: [arijitm717@gmail.com](mailto:arijitm717@gmail.com)

---

⭐ If you find this learning path useful, consider giving the repository a star!

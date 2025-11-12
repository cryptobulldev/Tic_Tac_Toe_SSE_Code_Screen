# 🎮 Tic Tac Toe SSE Code Screen

A **single-player Tic-Tac-Toe** implementation in **Python 3.9+**, designed to demonstrate **senior-level software engineering principles** — including **OOP**, **SOLID**, **DRY**, **KISS**, and **Clean Architecture**.

This project provides both a console-based interface and a scalable, extensible backend core that can be reused for **APIs, WebSockets, or GUI frontends** without refactoring.

---

## 🧱 Architecture Overview

```
tic_tac_toe_sse/
│
├── README.md
├── DESIGN_DECISION.md
├── pyproject.toml
├── main.py                                      # CLI entry point (imperative shell)
│
├── tic_tac_toe/
│   ├── __init__.py
│
│   ├── domain/                                 # Core logic — pure, framework-free
│   │   ├── __init__.py
│   │   ├── board.py                            # Board entity and validation
│   │   ├── player.py                           # Abstract + concrete players
│   │   ├── rules.py                            # Win/draw logic
│   │   └── game.py                             # Encapsulated Game class
│
│   ├── application/                            # Orchestration and services
│   │   ├── __init__.py
│   │   ├── factory.py                          # GameFactory (Factory pattern)
│   │   └── services/
│   │       ├── __init__.py
│   │       └── game_service.py                 # GameService (Facade pattern)
│
│   ├── infrastructure/                         # AI, utilities, enums
│   │   ├── __init__.py
│   │   ├── utils/
│   │   │   ├── __init__.py
│   │   │   └── enums.py
│   │   └── ai/
│   │       ├── __init__.py
│   │       ├── strategy_base.py                # Strategy pattern interface
│   │       └── minimax_strategy.py             # Perfect AI
│
└── tests/                                      # Unit + functional tests
    ├── __init__.py
    ├── test_ai.py
    ├── test_board.py
    ├── test_game.py
    ├── test_rules.py
    └── test_service.py
```


## 🧩 Core Principles

| Principle              | Application                                                                                                    |
|------------------------|----------------------------------------------------------------------------------------------------------------|
| **OOP**                | Encapsulation (Game, Board, Player), Abstraction (MoveStrategy), Polymorphism (AI/Human), Inheritance (Player).|
| **SOLID**              | Each class has a single responsibility and depends on abstractions rather than concretions.                    |
| **DRY**                | Move validation and rule logic centralized in domain layer — no duplication across controller/service.         |
| **KISS**               | Straightforward control flow — minimal abstractions, readable code.                                            |
| **Clean Architecture** | Domain is pure and framework-independent; Application orchestrates; Infrastructure provides external logic.    |


## 🧠 Design Patterns

| Pattern                   | Role                                                                                         |
|---------------------------|----------------------------------------------------------------------------------------------|
| **Factory**               | `GameFactory` creates preconfigured games (single- or multiplayer).                          |
| **Strategy**              | `MoveStrategy` enables interchangeable AI logic (`MinimaxStrategy`, `RandomStrategy`, etc.). |
| **Facade**                | `GameService` exposes a simple API for CLI or REST controllers.                              |
| **Dependency Inversion**  | High-level layers depend on abstractions (`Player`, `MoveStrategy`), not implementations.    |


## 🚀 Run the Console Game

```bash

python main.py

```
Example:

```markdown

🎮 Tic Tac Toe — Human (X) vs AI (O)
Enter row col (0–2). Type 'q' to quit.

  |   |  
---------
  |   |  
---------
  |   |  

Your move: 0 0
🤖 AI thinking...

X |   |  
---------
  | O |  
---------
  |   |  

```

## 🧪 Run Tests

```bash

pytest -v

```

You should see:

```diff

================ 12 passed in 1.0s ================

```

To check coverage

```bash

pytest --cov=tic_tac_toe --cov-report=term-missing

```

## 🌐 Ready for Extensions

- ✅ FastAPI / Flask → REST endpoints using GameService
- ✅ WebSocket / Socket.IO → live real-time games
- ✅ React / Vue / Tkinter GUI → plug-in frontends
- ✅ Alternative AIs → implement new MoveStrategy subclasses
- ✅ Persistence → integrate Redis / DB storage via repository pattern

## 🧑‍💻 Requirements
- Python 3.9+
- pytest ≥ 7.0 (for testing)
- No external runtime dependencies (standard library only)

## 🏗 Future Enhancements

- Multiple AI levels (Random / Heuristic / Minimax)
- Leaderboards & player profiles
- WebSocket multiplayer
- Dockerfile + CI/CD pipeline

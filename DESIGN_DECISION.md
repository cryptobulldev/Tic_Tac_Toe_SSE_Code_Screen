# 🧠 Design Decisions — Tic Tac Toe SSE Code Screen

## 1. Goal

Build a maintainable, extensible Tic-Tac-Toe engine demonstrating:
- Object-oriented and SOLID principles
- Clean separation of concerns
- Future extensibility for APIs, WebSockets, and GUIs
- Demonstrable testability for senior-level code review

## 2. Architectural Overview

The system follows **Clean Architecture**, organized into four concentric layers:

| Layer              | Responsibility                                          | Depends On               |
|--------------------|---------------------------------------------------------|--------------------------|
| **Domain**         | Business logic — board, rules, players, game state.     | Nothing (pure).          |
| **Infrastructure** | External utilities — AI strategies, enums, storage.     | Domain.                  |
| **Application**    | Orchestration logic — factories, services, controllers. | Domain + Infrastructure. |
| **Interface**      | Console, API, or GUI adapters.                          | Application.             |

All dependencies point *inward* toward the domain layer.


## 3. Key Design Patterns

### 3.1 Factory Pattern
`GameFactory` creates game instances (`singleplayer`, `multiplayer`).  
→ **Benefits:** easy configuration, avoids direct object construction in service layer.

### 3.2 Strategy Pattern
`MoveStrategy` defines a common interface for AI decision algorithms.  
`MinimaxStrategy` implements a perfect AI.  
→ **Benefits:** new AIs can be plugged in without touching domain logic.

### 3.3 Facade Pattern
`GameService` provides a simplified API (`create_game`, `make_move`, `get_state`).  
→ **Benefits:** consistent interface for CLI, REST, or WebSocket layers.

### 3.4 Dependency Inversion
High-level modules (`GameService`) depend on abstractions (`Player`, `MoveStrategy`), not concrete classes.

## 4. SOLID + OOP Alignment

| Principle                  | Implementation                                                                  |
|----------------------------|---------------------------------------------------------------------------------|
| **S**ingle Responsibility  | Each class has one purpose (Board handles moves; RulesEngine validates wins).   |
| **O**pen/Closed            | New players or AI strategies can be added without modifying core classes.       |
| **L**iskov Substitution    | `AIPlayer` and `HumanPlayer` are interchangeable wherever `Player` is expected. |
| **I**nterface Segregation  | Strategies and players define minimal, focused interfaces.                      |
| **D**ependency Inversion   | High-level code depends only on interfaces, not concrete details.               |


## 5. DRY & KISS

- **DRY:** Move validation, winner detection, and rule logic appear only in `Board` and `RulesEngine`.
- **KISS:** Readable, top-down control flow; no unnecessary metaprogramming or deep inheritance.

## 6. Extensibility Scenarios

| Extension               | Approach                                    | Change Required    |
|-------------------------|---------------------------------------------|--------------------|
| **REST API**            | Add FastAPI layer calling `GameService`     | None to core       | 
| **WebSocket Game**      | Broadcast `GameService.make_move()` updates | None to core       |
| **Persistent Storage**  | Inject a `GameRepository` into service      | None to domain     |
| **New AI Level**        | Implement new `MoveStrategy` subclass       | None to service/UI |
| **GUI Frontend**        | Call same API via HTTP or WebSocket         | None to backend    |


## 7. Testing Strategy

- **Unit Tests:** Validate domain logic (`Board`, `RulesEngine`, `AI`).
- **Integration Tests:** Validate `Game` flow and player turn handling.
- **Functional Tests:** Validate `GameService` orchestration and end-to-end state.

All tests are framework-independent and run with `pytest`.


## 8. Trade-Offs

| Decision               | Rationale |
|------------------------|------------|
| **OOP over FP**        | OOP better communicates domain structure and SOLID concepts. |
| **Pure Python**        | No web frameworks to keep review focus on architecture quality. |
| **In-memory service**  | Simpler, avoids DB complexity - easily replaceable later. |
| **3×3 board only**     | Simplicity for code screen - can scale to variable board sizes. |


## 9. Future Improvements

- Introduce `Repository` interface for persistence.
- Add async API layer for multiplayer or WebSocket play.
- Implement heuristic or Monte-Carlo AI strategies.
- Add Dockerfile and CI/CD pipelines.
- Extend to N x N boards and AI difficulty settings.


## 10. Summary

This project is designed to **scale horizontally across interfaces** (CLI → API → WebSocket) and **vertically in complexity** (new rules, AI, persistence) with minimal refactoring.  

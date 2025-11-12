import time
from tic_tac_toe.application.services.game_service import GameService
from tic_tac_toe.infrastructure.utils.enums import PlayerSymbol


def print_board(state):
    grid = state["board"]["grid"]
    print("\n---------\n".join(" | ".join(c or " " for c in r) for r in grid))
    print()


def main():
    print("🎮 Tic Tac Toe — Human (X) vs AI (O)")
    print("Enter row col (0–2). Type 'q' to quit.\n")

    service = GameService()
    gid = service.create_game()

    while True:
        state = service.get_state(gid)
        print_board(state)

        if state["status"] == "FINISHED":
            print(f"🏁 Winner: {state.get('winner') or 'Draw!'}")
            break

        move = input("Your move: ").strip()
        if move.lower() in {"q", "quit", "exit"}:
            print("👋 Goodbye!")
            break

        try:
            r, c = map(int, move.split())
        except ValueError:
            print("❌ Enter two numbers (row col).")
            continue

        print("\n🤖 AI thinking...\n")
        time.sleep(0.5)
        res = service.make_move(gid, PlayerSymbol.X, r, c)

        if "error" in res:
            print("⚠️", res["error"])


# 👇 THIS IS THE MISSING PART 👇
if __name__ == "__main__":
    main()

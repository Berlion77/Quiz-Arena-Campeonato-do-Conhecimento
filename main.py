"""Quiz Arena - ponto de arranque do jogo (Acacio)."""
from ui.matches.match_manager import run_match


def main():
    print("=== QUIZ ARENA - Campeonato do Conhecimento ===")
    try:
        run_match()
    except NotImplementedError:
        print("O jogo ainda esta em desenvolvimento (run_match() por implementar).")


if __name__ == "__main__":
    main()

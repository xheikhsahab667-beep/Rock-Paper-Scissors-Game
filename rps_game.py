"""
Rock Paper Scissors — Enhanced Edition
Features: colored output, input validation, win streaks,
          round history, replay, and a clean summary table.
"""

import random
import os

# ── ANSI colour helpers ──────────────────────────────────────────────────────

RESET = "\033[0m"
BOLD = "\033[1m"
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
DIM = "\033[2m"


def colored(text, *codes):
    return "".join(codes) + text + RESET


def clear():
    os.system("cls" if os.name == "nt" else "clear")


# ── Emoji maps ───────────────────────────────────────────────────────────────

EMOJI = {"rock": "🪨", "paper": "📄", "scissors": "✂️"}
CHOICES = ["rock", "paper", "scissors"]

# ── Game logic ───────────────────────────────────────────────────────────────

BEATS = {"rock": "scissors", "paper": "rock", "scissors": "paper"}


def get_winner(user: str, comp: str) -> str:
    if user == comp:
        return "draw"
    return "user" if BEATS[user] == comp else "computer"


def fmt_choice(choice: str) -> str:
    return f"{EMOJI[choice]} {choice.capitalize()}"


# ── Input helpers ────────────────────────────────────────────────────────────


def prompt_mode() -> int:
    """Ask for game mode; return total rounds (3 or 5)."""
    print(colored("\n╔══════════════════════════╗", CYAN, BOLD))
    print(colored("║   ROCK  PAPER  SCISSORS   ║", CYAN, BOLD))
    print(colored("╚══════════════════════════╝", CYAN, BOLD))
    print(colored("\n  1. Best of 3", YELLOW))
    print(colored("  2. Best of 5", YELLOW))
    while True:
        mode = input(colored("\n  Choose game mode [1/2]: ", BOLD)).strip()
        if mode == "1":
            return 3
        if mode == "2":
            return 5
        print(colored("  ⚠  Please enter 1 or 2.", RED))


def prompt_choice() -> str:
    """Ask for rock / paper / scissors; accept abbreviations."""
    aliases = {"r": "rock", "p": "paper", "s": "scissors"}
    while True:
        raw = (
            input(colored("  Your move [r]ock / [p]aper / [s]cissors: ", BOLD))
            .lower()
            .strip()
        )
        choice = aliases.get(raw, raw)
        if choice in CHOICES:
            return choice
        print(colored("  ⚠  Invalid. Type rock, paper, scissors (or r/p/s).", RED))


def prompt_replay() -> bool:
    while True:
        ans = input(colored("\nPlay again? [y/n]: ", BOLD)).lower().strip()
        if ans in ("y", "yes"):
            return True
        if ans in ("n", "no"):
            return False
        print(colored("  ⚠  Please enter y or n.", RED))


# ── Display helpers ──────────────────────────────────────────────────────────


def print_scoreboard(user_score, comp_score, draws, streak_holder, streak):
    streak_info = ""
    if streak >= 2:
        who = (
            colored("YOU", GREEN, BOLD)
            if streak_holder == "user"
            else colored("CPU", RED, BOLD)
        )
        streak_info = f"  🔥 {who} on a {streak}-win streak!"
    print(
        colored(
            f"\n  Scoreboard  ─  You {user_score}  :  {comp_score} CPU  (draws: {draws}){streak_info}",
            DIM,
        )
    )


def print_history(history):
    print(colored("\n  ── Round history ──────────────────────────────", DIM))
    for entry in history:
        r, u, c, res = entry
        if res == "user":
            icon, label = "✅", colored("You win", GREEN)
        elif res == "computer":
            icon, label = "❌", colored("CPU wins", RED)
        else:
            icon, label = "🤝", colored("Draw", YELLOW)
        print(
            colored(
                f"  Rd {r:>2}  {fmt_choice(u):20}  vs  {fmt_choice(c):20}  {icon} {label}",
                DIM,
            )
        )


def print_final(user_score, comp_score, draws, history, total_rounds):
    print(colored("\n╔══════════════════════════╗", CYAN, BOLD))
    if user_score > comp_score:
        print(colored("║   🏆  YOU WIN THE GAME!   ║", GREEN, BOLD))
    elif comp_score > user_score:
        print(colored("║   💻  COMPUTER WINS!      ║", RED, BOLD))
    else:
        print(colored("║        IT'S A TIE!        ║", YELLOW, BOLD))
    print(colored("╚══════════════════════════╝", CYAN, BOLD))

    print(
        colored(
            f"\n  Final score  ─  You {user_score}  :  {comp_score} CPU  (draws: {draws})",
            BOLD,
        )
    )
    print_history(history)


# ── Main game loop ───────────────────────────────────────────────────────────


def play_game():
    total_rounds = prompt_mode()
    wins_needed = total_rounds // 2 + 1

    user_score = comp_score = draws = round_number = 0
    streak_holder = None
    streak = 0
    history = []

    print(colored(f"\n  First to {wins_needed} wins! (Best of {total_rounds})\n", DIM))

    while user_score < wins_needed and comp_score < wins_needed:
        round_number += 1
        print(
            colored(
                f"\n  ── Round {round_number} ──────────────────────────────────", CYAN
            )
        )

        user_choice = prompt_choice()
        comp_choice = random.choice(CHOICES)

        print(colored(f"  Computer chose: {fmt_choice(comp_choice)}", DIM))

        result = get_winner(user_choice, comp_choice)
        history.append((round_number, user_choice, comp_choice, result))

        if result == "draw":
            print(colored("  🤝  It's a draw — no points awarded.", YELLOW))
            draws += 1
            streak = 0
            streak_holder = None
        elif result == "user":
            print(colored("  ✅  You win this round!", GREEN, BOLD))
            user_score += 1
            if streak_holder == "user":
                streak += 1
            else:
                streak_holder = "user"
                streak = 1
        else:
            print(colored("  ❌  Computer wins this round!", RED, BOLD))
            comp_score += 1
            if streak_holder == "computer":
                streak += 1
            else:
                streak_holder = "computer"
                streak = 1

        print_scoreboard(user_score, comp_score, draws, streak_holder, streak)

    print_final(user_score, comp_score, draws, history, total_rounds)


# ── Entry point ──────────────────────────────────────────────────────────────


def main():
    clear()
    while True:
        play_game()
        if not prompt_replay():
            print(colored("\n  Thanks for playing! 👋\n", CYAN, BOLD))
            break
        clear()


if __name__ == "__main__":
    main()

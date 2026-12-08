import random

from constants import RPS_MAP


#######################################################
# TERMINAL COLORS
#######################################################

RESET = "\033[0m"
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
PURPLE = "\033[95m"
CYAN = "\033[96m"


#######################################################
# GAMBLER APPEARANCE
#######################################################

GAMBLE_CHANCE = 30


def display_gambler():

    print(f"{PURPLE}")

    print(r"""
             ___________
            /           \
           /_____________\
              | o   o |
              |   ^   |
              | \___/ |
               \_____/
              /|     |\
             / |  $  | \
            /  |_____|  \
               |     |
               |_____|

          THE MYSTERIOUS GAMBLER
    """)

    print(RESET)


#######################################################
# ROCK PAPER SCISSORS CHALLENGE
#######################################################

def gambling_round():

    while True:

        print("\nChoose your move:")

        print("[1] Rock")
        print("[2] Paper")
        print("[3] Scissors")

        choice = input("\nYour choice: ")

        while choice not in ["1", "2", "3"]:

            choice = input(
                "Invalid choice. Choose 1, 2, or 3: "
            )

        player_choice = int(choice)

        gambler_choice = random.randint(1, 3)

        print(f"\nYou chose: {RPS_MAP[player_choice]}")

        print(
            f"The gambler chose: "
            f"{RPS_MAP[gambler_choice]}"
        )

        # Draw results in a rematch.
        if player_choice == gambler_choice:

            print(f"{YELLOW}It's a draw!{RESET}")
            print("The gambler demands a rematch.")

            continue

        # Player wins.
        elif (
            (player_choice == 1 and gambler_choice == 3)
            or
            (player_choice == 2 and gambler_choice == 1)
            or
            (player_choice == 3 and gambler_choice == 2)
        ):

            return True

        # Player loses.
        else:

            return False


#######################################################
# DOUBLE OR NOTHING EVENT
#######################################################

def double_or_nothing(player, battle_reward, force=False):

    """
    Randomly offer a gambling challenge after a victory.

    Winning awards an additional battle reward.
    Losing deducts twice the original battle reward.
    The player's balance can become negative.

    The force parameter allows guaranteed appearances
    during testing.
    """

    if not force:

        if random.randint(1, 100) > GAMBLE_CHANCE:

            return

    display_gambler()

    print(f"{PURPLE}{'=' * 55}{RESET}")
    print(f"{PURPLE}{'DOUBLE OR NOTHING'.center(55)}{RESET}")
    print(f"{PURPLE}{'=' * 55}{RESET}")

    print("\nA mysterious gambler approaches you.")

    print('"Congratulations on your victory, traveler."')

    print('"But why settle for such a small reward?"')

    print('"Care to test your luck?"')

    win_reward = battle_reward

    loss_penalty = battle_reward * 2

    print()

    print(
        f"Original battle reward: "
        f"{YELLOW}{battle_reward} gold{RESET}"
    )

    print(
        f"Current balance: "
        f"{YELLOW}{player.money} gold{RESET}"
    )

    print(
        f"{GREEN}If you win: "
        f"+{win_reward} gold{RESET}"
    )

    print(
        f"{RED}If you lose: "
        f"-{loss_penalty} gold{RESET}"
    )

    print(
        f"\nBalance if you win: "
        f"{player.money + win_reward} gold"
    )

    print(
        f"Balance if you lose: "
        f"{player.money - loss_penalty} gold"
    )

    if player.money - loss_penalty < 0:

        print(
            f"\n{RED}WARNING: Losing this challenge "
            f"will put you into debt!{RESET}"
        )

    print("\n[1] Accept the challenge")
    print("[2] Decline the challenge")

    choice = input("\nYour choice: ")

    while choice not in ["1", "2"]:

        choice = input("Please choose 1 or 2: ")

    if choice == "2":

        print('\n"Perhaps another time, traveler."')

        print("The gambler disappears into the shadows.")

        return

    print('\n"Excellent! Let fate decide your fortune."')

    won = gambling_round()

    ###################################################
    # WINNING THE CHALLENGE
    ###################################################

    if won:

        player.money += win_reward

        print(f"\n{GREEN}{'=' * 45}{RESET}")
        print(f"{GREEN}          GAMBLING VICTORY!{RESET}")
        print(f"{GREEN}{'=' * 45}{RESET}")

        print(
            f"{GREEN}You earned an additional "
            f"{win_reward} gold!{RESET}"
        )

        print(
            f"Total reward from battle: "
            f"{battle_reward * 2} gold"
        )

        print('"Impressive! Fortune favors you today."')

    ###################################################
    # LOSING THE CHALLENGE
    ###################################################

    else:

        player.money -= loss_penalty

        print(f"\n{RED}{'=' * 45}{RESET}")
        print(f"{RED}          GAMBLING DEFEAT!{RESET}")
        print(f"{RED}{'=' * 45}{RESET}")

        print(
            f"{RED}You lost "
            f"{loss_penalty} gold!{RESET}"
        )

        print('"It appears fortune has abandoned you."')

    ###################################################
    # DEBT SYSTEM
    ###################################################

    if player.money < 0:

        debt = abs(player.money)

        print(f"\n{RED}YOU ARE IN DEBT!{RESET}")

        print(
            f"{RED}Outstanding debt: "
            f"{debt} gold{RESET}"
        )

        print(
            "Future battle rewards will reduce your debt."
        )

        print(
            "You cannot purchase items until you "
            "have enough gold again."
        )

    else:

        print(
            f"\nCurrent balance: "
            f"{YELLOW}{player.money} gold{RESET}"
        )

    print("\nThe mysterious gambler disappears.")

    input("Press Enter to continue...")
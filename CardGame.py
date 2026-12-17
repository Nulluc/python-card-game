import os # will be used to wipe the terminal until the game has UI

# will add extra cards with extra effects
otter = {"name": "otter", "damage": 1, "health": 1, "max_health": 1}

player_board = [None, None, None, None]
npc_board = [otter.copy(), None, None, None]


def display_board():

    print("     --NPC Board--")
    print(*[f"{card['name']:^12}" if card is not None else f"{"Empty":^12}" for card in npc_board])
    print(*[f"{f'HP {card['health']}/{card['max_health']}':^12}" if card is not None else f"{"":^12}" for card in npc_board])
    print(*[f"{f'DMG {card['damage']}':^12}" if card is not None else f"{"":^12}" for card in npc_board])

    print()

    print("     --Player Board--")
    print(*[f"{card['name']:^12}" if card is not None else f"{"Empty":^12}" for card in player_board])
    print(*[f"{f'HP {card['health']}/{card['max_health']}':^12}" if card is not None else f"{"":^12}" for card in player_board])
    print(*[f"{f'DMG {card['damage']}':^12}" if card is not None else f"{"":^12}" for card in player_board])


def play():
    current_turn = "player"

    for player_card, npc_card in zip(player_board, npc_board):
        if current_turn == "player":
            if player_card is None:
                continue
            elif npc_card is not None:
                npc_card['health'] -= player_card['damage']
            else:
                print("")
                # this will damage the NPC scale directly, future implementation

        elif current_turn == "npc":
            if npc_card is None:
                continue
            elif player_card is not None:
                player_card['health'] -= npc_card['damage']
            else:
                print("")
                # this will damage the Player scale directly, future implementation

''' eventually player's will have start decks and randomised pulling will be added
    and players will be able to of course pick which slot they want to place their card
    
card_pull = otter
print(f"you pulled: {otter['name']}\nDamage: {otter['damage']}\nHealth: {otter['health']}")
display_board()
choice = int(input("\n-Where will you place your card?-\n   1       2       3       4"))

player_board[choice - 1] = card_pull.copy()
'''

player_board[0] = otter.copy()
display_board()

print()

for i in range(1): # 1 just for testing the initial interaction whilst playing
    play()
    display_board()
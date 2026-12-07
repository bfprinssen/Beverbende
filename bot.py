from spel import *


def bot():
    # Start the game
    spel = Spel()
    spel.start_spel()

    # Main game loop
    while not spel.is_game_over():
        # Bot's turn
        if spel.is_bot_turn():
            bot_zet = spel.bepaal_bot_zet()
            spel.voer_zet_uit(bot_zet)

        # Update the game state and check for game over
        spel.update_game_state()

    # Game over, display results
    spel.toon_resultaten()

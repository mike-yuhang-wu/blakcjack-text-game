
#
# @author Yuhang Wu
#

# Import necessary modules.
import time                                                                     # Useful functions related to time.
import Poker                                                                    # Includes poker class and functions.
import Judge                                                                    # Determines the result of each round.
import Character                                                                # Stores house's and player's data.
import ConsoleGraphic                                                           # Manipulates texts shown in console.
import Dialogue                                                                 # Stores strings containing in-game dialogues.

# Execute the following if this file is ran as a script (not being the one imported by another file).
if __name__ == "__main__":

    print("\n" + Dialogue.WELCOME, end = "\n\n")                                # Welcome the user or player.

    if input(Dialogue.BEGIN + "\n").upper() != Dialogue.CONFIRM:                # Ask if player wants to play.
        exit(0)                                                                 # If not, program exits with 0.
        
    # The most outer loop. This loop should not exit, and the program will eventually exit by calling exit(0) inside this loop.
    while True:

        # Game's ending condition are detected when an exception is raised.
        try:

            # Preparation before game begins.
            poker = Poker.PokerDeck(False)                                      # Create a standard 52-card deck.
            poker.shuffle(27)                                                   # Shuffle this deck.
            house = Character.Character(Dialogue.HOUSE_NAME)                    # The house of this game.
            player = Character.Character(Dialogue.PLAYER_NAME)                  # The player of this game.
            HOUSE_REVEAL_POKER_NUMBER = 2                                       # Number of house's poker visible to player.
            MAXIMUM_POKER_POSSIBLE = 21                                         # Maximum number of poker a character could have.

            ConsoleGraphic.clearConsole()                                       # Clear all text in console and print a gambling table.
            ConsoleGraphic.drawGamblingTable(house.pokerPossession, player.pokerPossession, HOUSE_REVEAL_POKER_NUMBER)
            print(f"{Dialogue.HOUSE_HANDS} {house.revealPokerValue()}")         # Print house's total poker value.
            print(f"{Dialogue.PLAYER_HANDS} {player.revealPokerValue()}")       # Print player's total poker value.
            time.sleep(0.73)                                                    # Wait 0.73 seconds before continue to next step.

            # Player and the house will each get 3 pokers. This loop will repeat 3 times, unless an exception indicating game end is raised.
            for repeat in range(3):
                
                house.receivePoker(poker.grabOnePoker())                        # Grab a ramdom poker and give it to the house.
                ConsoleGraphic.clearConsole()                                   # Update game information in console.
                ConsoleGraphic.drawGamblingTable(house.pokerPossession, player.pokerPossession, HOUSE_REVEAL_POKER_NUMBER)
                print(f"{Dialogue.HOUSE_HANDS} {house.revealPokerValue(HOUSE_REVEAL_POKER_NUMBER)}")# Print part of house's poker value.
                print(f"{Dialogue.PLAYER_HANDS} {player.revealPokerValue()}")                       # Print player's total poker value.
                time.sleep(0.35)                                                # Wait 0.35 seconds before continue to next step. Pretend that house need time to draw a poker.
                house.checkPoker()                                              # If house's poker value >= 21, an exception will raise.

                player.receivePoker(poker.grabOnePoker())                       # Grab a ramdom poker and give it to the player.
                ConsoleGraphic.clearConsole()                                   # Update game information in console.
                ConsoleGraphic.drawGamblingTable(house.pokerPossession, player.pokerPossession, HOUSE_REVEAL_POKER_NUMBER)
                print(f"{Dialogue.HOUSE_HANDS} {house.revealPokerValue(HOUSE_REVEAL_POKER_NUMBER)}")# Print part of house's poker value.
                print(f"{Dialogue.PLAYER_HANDS} {player.revealPokerValue()}")                       # Print player's total poker value.
                time.sleep(0.55)                                                # Wait 0.55 seconds before continue to next step. Pretend that house need time to draw a poker.
                player.checkPoker()                                             # If player's poker value >= 21, an exception will raise.
                
            # Ask if player will choose to hit or stand.
            if input("\n" + Dialogue.HIT_OR_STAND + "\n").upper() != Dialogue.CONFIRM:
                ConsoleGraphic.clearConsole()                                   # Update game information in console.
                ConsoleGraphic.drawGamblingTable(house.pokerPossession, player.pokerPossession, MAXIMUM_POKER_POSSIBLE)
                print(f"\n{Dialogue.CHOSEN_STAND}")                             # Tell player that they chose to stand.        
                time.sleep(1.2)                                                 # Display the message for 1.2 seconds before refresh.
                raise Judge.PlayerChoseToStandException(house.pokerValue, player.pokerValue)        # Player chose to stand.

            # The player and the house will each get 1 poker until player choose to stand or an exception indicating game end is raised.
            while True:

                player.receivePoker(poker.grabOnePoker())                       # Grab a ramdom poker and give it to the player.
                ConsoleGraphic.clearConsole()                                   # Update game information in console.
                ConsoleGraphic.drawGamblingTable(house.pokerPossession, player.pokerPossession, HOUSE_REVEAL_POKER_NUMBER)
                print(f"{Dialogue.HOUSE_HANDS} {house.revealPokerValue(HOUSE_REVEAL_POKER_NUMBER)}")# Print part of house's poker value.
                print(f"{Dialogue.PLAYER_HANDS} {player.revealPokerValue()}")                       # Print player's total poker value.
                time.sleep(0.35)                                                # Wait 0.35 seconds before continue to next step. Pretend that house need time to draw a poker.
                player.checkPoker()                                             # If player's poker value >= 21, an exception will raise.

                house.receivePoker(poker.grabOnePoker())                        # Grab a ramdom poker and give it to the house.
                ConsoleGraphic.clearConsole()                                   # Update game information in console.
                ConsoleGraphic.drawGamblingTable(house.pokerPossession, player.pokerPossession, HOUSE_REVEAL_POKER_NUMBER)
                print(f"{Dialogue.HOUSE_HANDS} {house.revealPokerValue(HOUSE_REVEAL_POKER_NUMBER)}")# Print part of house's poker value.
                print(f"{Dialogue.PLAYER_HANDS} {player.revealPokerValue()}")                       # Print player's total poker value.
                time.sleep(0.55)                                                # Wait 0.55 seconds before continue to next step. Pretend that house need time to draw a poker.
                house.checkPoker()                                              # If house's poker value >= 21, an exception will raise.

                # Ask if player will choose to hit or stand.
                if input("\n" + Dialogue.HIT_OR_STAND + "\n").upper() != Dialogue.CONFIRM:
                    ConsoleGraphic.clearConsole()                               # Update game information in console.
                    ConsoleGraphic.drawGamblingTable(house.pokerPossession, player.pokerPossession, MAXIMUM_POKER_POSSIBLE)
                    print(f"\n{Dialogue.CHOSEN_STAND}")                         # Tell player that they chose to stand.
                    time.sleep(1.2)                                             # Display the message for 1.2 seconds before refresh.
                    raise Judge.PlayerChoseToStandException(house.pokerValue, player.pokerValue)    # Player chose to stand.
        
        # For case that either the player or the house got exactly 21 hands. The person who got exactly 21 hands wins.
        except Judge.TwentyOneHandsReachedException as result:
            ConsoleGraphic.clearConsole()                                       # Update game information in console.
            ConsoleGraphic.drawGamblingTable(house.pokerPossession, player.pokerPossession, MAXIMUM_POKER_POSSIBLE)
            print("\n" + result.__str__(), end = "\n\n")                        # Print the game result.
            print(f"{Dialogue.HOUSE_HANDS} {house.revealPokerValue()}")         # Print house's total poker value.
            print(f"{Dialogue.PLAYER_HANDS} {player.revealPokerValue()}")       # Print player's total poker value.

        # For case that either the player or the house got more than 21 hands. The person who did not got more than 21 hands wins.
        except Judge.TwentyOneHandsExceededException as result:
            ConsoleGraphic.clearConsole()                                       # Update game information in console.
            ConsoleGraphic.drawGamblingTable(house.pokerPossession, player.pokerPossession, MAXIMUM_POKER_POSSIBLE)
            print("\n" + result.__str__(), end = "\n\n")                        # Print the game result.
            print(f"{Dialogue.HOUSE_HANDS} {house.revealPokerValue()}")         # Print house's total poker value.
            print(f"{Dialogue.PLAYER_HANDS} {player.revealPokerValue()}")       # Print player's total poker value.

        # For case that player chose to stand. Whoever has higher hands wins. If they have same hands, then it is a tie.
        except Judge.PlayerChoseToStandException as result:
            ConsoleGraphic.clearConsole()                                      # Update game information in console.
            ConsoleGraphic.drawGamblingTable(house.pokerPossession, player.pokerPossession, MAXIMUM_POKER_POSSIBLE)
            print("\n" + result.__str__(), end = "\n\n")                        # Print the game result.
            print(f"{Dialogue.HOUSE_HANDS} {house.revealPokerValue()}")         # Print house's total poker value.
            print(f"{Dialogue.PLAYER_HANDS} {player.revealPokerValue()}")       # Print player's total poker value.
        
        # Last step of the game. Ask if player would like to replay. If the player reject, exit the program with 0.
        finally:
            if input("\n" + Dialogue.REPLAY + "\n").upper() != Dialogue.CONFIRM:
                exit(0)

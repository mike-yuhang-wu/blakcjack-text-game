
#
# @author Yuhang Wu
#

# Import necessary modules.
import platform                                                         # Tells what operating system is this program running on.
import os                                                               # Provides access to manipulate text in console.

# Deletes all texts in the console.
# @raise Since different operating system have different command for clearing console,
#      this program will raise EnvironmentError if it is running on an operating
#      system it does not recognize.
def clearConsole():
    if platform.system() == "Windows":                                  # Clear console on a Windows operating system.
        os.system("clr")
    elif platform.system() == "Darwin":                                 # Clear console on a Macintosh operating system.
        os.system("clear")
    else:                                                               # Type of operating system not recognized.
        raise EnvironmentError("Operating system not recognized. Use a Windows or a Macintosh computer to play this game.")

# Prints a gambling-table-like thing using different characters on a keyboard.
# @param housePokers A list of house's pokers.
# @param playerPokers A list of player's pokers.
# @param housePokerVisibility Number of house's poker visible to player.
def drawGamblingTable(housePokers, playerPokers, housePokerVisibility):

    # Dimensions and detail informations of this gambling table. Suitable for future adjustments on this table.
    tableWidth = 25                                                     # Number of characters this table use. Not including the outer edge of this table.
    pokerWidth = 4                                                      # Number of characters a poker will use. Including padding of one side.
    sidePadding = 3                                                     # Number of characters between table's inner edge and the pokers.
    columnAvailable = (tableWidth - 2 * sidePadding + 1) // pokerWidth  # Number of pokers able to display in one row on this table.
    spaceOccupied = 0                                                   # Keep track of space used on this table.
    housePokerCount = len(housePokers)                                  # Number of poker that the house has.
    housePokerDisplayed = 0                                             # Number of house's poker displayed. Including these of not displaying value to the player.
    playerPokerCount = len(playerPokers)                                # Number of poker that the player has.
    playerPokerDisplayed = 0                                            # Number of player's poker displayed.

    # Print the top part of the table.
    print()
    print( " " + "_" * (tableWidth + 4))
    print("| ." + "-" * tableWidth + ". |")
    print("| |" + " " * tableWidth + "| |")

    # Print house's pokers.
    print("| |" + " " * (sidePadding - 1), end = "")                    # Print the outer edge of the table and the space between the inner edge and the pokers.
    spaceOccupied += sidePadding - 1                                    # Increase the space occupied by the space between inner edge of the table and the pokers.
    for poker in housePokers:                                           # Print house's pokers until there is no space for a whole poker on table.
        if housePokerDisplayed >= columnAvailable:
            break
        elif housePokerDisplayed < housePokerVisibility:                # For house's poker that is visible to player, print its value.
            print(" [" + poker.name + "]", end = "")                    # Each poker will be displayed as, for example, [2] for a poker with value 2.
            housePokerDisplayed += 1
            spaceOccupied += pokerWidth
        else:                                                           # For house's poker that is not visible to player, only print its outline.
            print(" [#]", end = "")                                     # All of such poker will be displayed as [#].
            housePokerDisplayed += 1
            spaceOccupied += pokerWidth

    if housePokerCount > housePokerDisplayed:                           # For the rest of the house's poker, which has no space to print them in whole on the table,
        for n in range(0, tableWidth - spaceOccupied):                  # print them as ] after the last poker displayed, until all space on table is occupied.
            if (housePokerCount - housePokerDisplayed > n):             # For example, [#]]]], where [#] is the last poker.
                print("]", end = "")
                spaceOccupied += 1                                      # Increase the space occupied by one.
            else:
                break
    
    print(" " * (tableWidth - spaceOccupied) + "| |")                   # Print the rest part of the table, including the outer edge of the table.

    spaceOccupied = 0                                                   # Reset the space occupied to 0.

    # Print player's side of the table.
    print("| |" + " " * tableWidth + "| |")
    print("| |" + "_" * tableWidth + "| |")                             # Print a horizontal line at the middle of the table, separating house's and player's side.
    print("| |" + " " * tableWidth + "| |")
    print("| |" + " " * tableWidth + "| |")

    print("| |" + " " * (sidePadding - 1), end = "")                    # Print the outer edge of the table and the space between the inner edge and the pokers.
    spaceOccupied += sidePadding - 1                                    # Increase the space occupied by the space between inner edge of the table and the pokers.
    for poker in playerPokers:                                          # Print player's pokers until there is no space for a whole poker on table.
        if playerPokerDisplayed >= columnAvailable:
            break
        else:                                                           # Print player's poker.
            print(" [" + poker.name + "]", end = "")                    # Each poker will be displayed as, for example, [3] for a poker with value 3.
            playerPokerDisplayed += 1
            spaceOccupied += pokerWidth

    if playerPokerCount > playerPokerDisplayed:                         # For the rest of the house's poker, which has no space to print them in whole on the table,
        for n in range(0, tableWidth - spaceOccupied):                  # print them as ] after the last poker displayed, until all space on table is occupied.
            if (playerPokerCount - playerPokerDisplayed > n):           # For example, [8]]]], where [8] is the last poker.
                print("]", end = "")
                spaceOccupied += 1                                      # Increase the space occupied by one.
            else:
                break
    
    print(" " * (tableWidth - spaceOccupied) + "| |")                   # Finish printing the table.
    
    print("| |" + " " * tableWidth + "| |")
    print("| |" + "_" * tableWidth + "| |")
    print("|" + "_" * (tableWidth + 4) + "|")
    print(" \\ \\\\" + " " * (tableWidth - 4) + "// /")
    print()

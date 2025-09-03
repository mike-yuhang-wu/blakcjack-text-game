
import Dialogue

# Super class of exceptions raised in game to indicate end of game. Subclass of class Exception.
class GameEndConditionMetException(Exception):
    
    # Constructor.
    # @param protagonist The Character object that raised an exception while executing its checkPoker method.
    #      In other words, protagonist is the character who raised an exception.
    def __init__(self, protagonist):
        self.protagonist = protagonist

# Exception to raise when either the player or the house has exactly 21 in poker value.
class TwentyOneHandsReachedException(GameEndConditionMetException):
    
    # Constructor.
    # @param protagonist The Character object that raised an exception while executing its checkPoker method.
    #      In other words, protagonist is the character who raised an exception.
    def __init__(self, protagonist):
        super().__init__(protagonist)                                                   # Call super class' constructor.
    
    # Returns a string specifying whom won this game.
    # @return A string specifying whom won this game.
    def __str__(self):
        if self.protagonist.name == Dialogue.HOUSE_NAME:                                # House got exactly 21 hands: player loses.
            return f"{Dialogue.PLAYER_NAME} lose"
        else:                                                                           # Player got exactly 21 hands: player wins.
            return f"Twennie-one! {Dialogue.PLAYER_NAME} win!"

# Exception to raise when either the player or the house has more than 21 in poker value.
class TwentyOneHandsExceededException(GameEndConditionMetException):

    # Constructor.
    # @param protagonist The Character object that raised an exception while executing its checkPoker method.
    #      In other words, protagonist is the character who raised an exception.
    def __init__(self, protagonist):
        super().__init__(protagonist)                                                   # Call super class' constructor.
    
    # Returns a string specifying whom won this game.
    # @return A string specifying whom won this game.
    def __str__(self):
        if self.protagonist.name == Dialogue.HOUSE_NAME:                                # House got more than 21 hands: player wins.
            return f"{Dialogue.HOUSE_NAME} busts, {Dialogue.PLAYER_NAME.lower()} win!"
        else:                                                                           # Player got more than 21 hands: player loses.
            return f"{Dialogue.PLAYER_NAME} bust"

# Exception to raise when the player chooses to stand.
class PlayerChoseToStandException(GameEndConditionMetException):
    
    # Constructor.
    # @param houseHands House's total poker value.
    # @param playerHands Player's total poker value.
    def __init__(self, houseHands, playerHands):
        self.houseHands = houseHands
        self.playerHands = playerHands
    
    # Returns a string specifying whom won this game.
    # @return A string specifying whom won this game.
    def __str__(self):
        
        if self.houseHands != self.playerHands:                                         # Check if the player and the house has different total poker value.
            if self.houseHands > self.playerHands:                                      # House's total poker value is higher than the player's. Player lose.
                return f"{Dialogue.PLAYER_NAME} lose"
            else:                                                                       # Player's total poker value is higher than the house's. Player win.
                return f"{Dialogue.PLAYER_NAME} win!"

        else:                                                                           # The player and the house has same total poker value. It is a tie.
            return f"Tied! No one loses."

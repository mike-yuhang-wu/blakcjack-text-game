
#
# @author Yuhang Wu
#

# Import necessary modules.
import Judge

# Creates an object with attribute name, a list of poker it has, and the total value of the pokers.
class Character:
    
    # Constructor
    # @param name A string storing the name of this object.
    def __init__(self, name):
        self.name = name                                            # Name in string.
        self.pokerPossession = list()                               # A list of poker.
        self.pokerValue = 0                                         # Total value of poker.
    
    # Checks if the total value of poker is equal or greater than 21. If it does, raise the corresponding exception.
    # @raise TwentyOneHandsReachedException When the total value of poker is equal to 21.
    # @raise TwentyOneHandsExceededException When the total value of poker is greater than 21.
    def checkPoker(self):
        if self.pokerValue == 21:
            raise Judge.TwentyOneHandsReachedException(self)
        elif self.pokerValue > 21:
            raise Judge.TwentyOneHandsExceededException(self)
    
    # Appends a poker to pokerPossession and increase pokerValue by value of this poker.
    def receivePoker(self, poker):
        self.pokerPossession.append(poker)                          # New poker will be at the end of the list.
        self.pokerValue += poker.value
    
    # Get the value of specified number of poker from beginning of list pokerPossession.
    # @param quantity Number of poker from beginning of pokerPossession to calculate value.
    # @return Total value of specified number of poker from beginning of pokerPossession.
    def revealPokerValue(self, quantity = 21):
        if len(self.pokerPossession) <= quantity:                   # If quantity is less or equal to number of poker in
            return f"{self.pokerValue}"                             # pokerPossession, simply return pokerValue.
        else:
            partialPokerValue = 0                                   # Value in the string to return.
            for n in range(quantity):                               # Iterate first quantity pokers in pokerPossession.
                partialPokerValue += self.pokerPossession[n].value  # Add value of these pokers to partialPokerValue.
            return f"{partialPokerValue} + ?"                       # Concatenate partialPokerValue with a question mark and return it.

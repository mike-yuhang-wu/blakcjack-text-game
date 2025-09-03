
#
# @author Yuhang Wu
#

# Import necessary modules.
import random                                                           # Used by functions like shuffle that require randomness.

random.seed()                                                           # Initialize random number generator with current system time.

# Creates an object of a standard 52-card deck. Whether or not to include jokers is optional.
class PokerDeck:

    # Creates a poker object that has attribute name and value, such as "Q" and 10.
    class PokerCard:
        
        # The value that each poker corresponds to.
        valueDictionary = {
            "A": 1,                                                     # A is Ace.
            "2": 2,
            "3": 3,
            "4": 4,
            "5": 5,
            "6": 6,
            "7": 7,
            "8": 8,
            "9": 9,
            "T": 10,                                                    # T is ten.
            "J": 10,
            "Q": 10,
            "K": 10,
            "e": 0,                                                     # Joker.
            "E": 999,                                                   # Another joker.
        }

        # Constructor.
        def __init__(self, name):
            self.name = name                                            # One-character string representation of
            self.value = PokerDeck.PokerCard.valueDictionary[name]      # Get value from valueDictionary.

    # Constructor.
    # @param includeJoker A boolean value specifying whether or not to include joker poker in this poker deck.
    def __init__(self, includeJoker):
        self.content = list()                                           # Pokers in this poker deck.
        self.quantity = 52                                              # Keep track of number of pokers in this deck.

        for name in PokerDeck.PokerCard.valueDictionary:                # Iterate every type of poker in valueDictionary.
            if name == "e":                                             # Except jokers.
                break
            for repeat in range(4):                                     # Append 4 of each type of poker to content.
                self.content.append(PokerDeck.PokerCard(name))

        if includeJoker:                                                # If include joker, append joker poker to content.
            self.content.append(PokerDeck.PokerCard("e"))
            self.content.append(PokerDeck.PokerCard("E"))
            self.quantity += 2                                          # Increase number of poker in this deck by 2.

    # Shuffles a deck with a specified time of repeat.
    def shuffle(self, repeat):
        for r in range(repeat):
            split1 = random.randrange(0, int(self.quantity >> 1))       # Choose two random points in the deck. One from the first
            split2 = random.randrange(split1, self.quantity)            # half of the deck and the other from the range after it.

            portion1 = self.content[:split1]                            # With these two points, split the entire deck into 3
            portion2 = self.content[split1:split2]                      # parts.
            portion3 = self.content[split2:]

            self.content = portion1 + portion3 + portion2               # Switch the order of these parts and combine them.
    
    # Returns and removes the poker at the beginning of the deck.
    def grabOnePoker(self):
        if self.quantity <= 0:                                          # Check if there is poker in this deck.
            raise IndexError("No pokers were inside this poker deck.")  # No poker is in this deck, raise an exception.
        else:
            self.quantity -= 1                                          # Decrease number of poker in this deck by 1.
            return self.content.pop(0)                                  # Get the first poker, remove it from content, then return it.

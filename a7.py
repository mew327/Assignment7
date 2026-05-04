# a7.py
# PUT YOUR NETID(S) HERE
# Sources/people consulted: FILL IN OR WRITE "NONE"
# PUT DATE YOU COMPLETED THIS HERE
# Skeleton by Tharushi Jayasekara, Leah Perlmutter, Anne Bracy, April 26, 2026

import dice

class Rules():
    """ A class to store some of the basic assumptions and rules of the game. """

    NUM_DICE = 5

    # Numbers for each of the 13 categories
    CHANCE = 0
    ONES = 1
    TWOS = 2
    THREES = 3
    FOURS = 4
    FIVES = 5
    SIXES = 6
    THREE_OF_A_KIND = 7
    FOUR_OF_A_KIND = 8
    FULL_HOUSE = 9
    SM_STRAIGHT = 10
    LG_STRAIGHT = 11
    YAHTZEE = 12
    NUM_CATEGORIES = 13

    # STUDENTS: Remember it is bad form to have `magic numbers` in your code.
    # You can create a variable whose name offers a meaningful description of
    # what that number is. Here are some constants below that we want you to use.

    FULL_HOUSE_PTS = 25
    SM_STRAIGHT_PTS = 30
    LG_STRAIGHT_PTS = 40
    YAHTZEE_PTS = 50

    # STUDENTS: if you want to make your own constants/variables, create
    # your new class attributes here:
    THREE_OF_A_KIND_STREAK = 3
    FOUR_OF_A_KIND_STREAK = 4
    YAHTZEE_STREAK = 5
    SM_STRAIGHT_SETS = [{1,2,3,4},{2,3,4,5},{3,4,5,6}]
    LG_STRAIGHT_SETS = [{1,2,3,4,5},{2,3,4,5,6}]
    # STUDENTS: Notice that
    # CHANCE has the value 0 above, and CHANCE  goes in location [0]
    # ...
    # YAHTZEE has the value 12 above, and YAHTZEE goes in location [12]
    names = ["Chance", "Ones", "Twos", "Threes", "Fours", "Fives", "Sixes",\
             "3 of a kind", "4 of a kind", "Full House", "Small Straight",\
             "Large Straight", "Yahtzee (5x!)"]

    descriptions = [" -- sum all 5 dice ",
                    "   -- sum 1s only    ",
                    "   -- sum 2s only    ",
                    " -- sum 3s only    ",
                    "  -- sum 4s only    ",
                    "  -- sum 5s only    ",
                    "  -- sum 6s only    ",
                    " -- sum all 5 ",
                    " -- sum all 5 ",
                    "      -- "+str(FULL_HOUSE_PTS)+" pts",
                    " -- "+str(SM_STRAIGHT_PTS)+" pts",
                    " -- "+str(LG_STRAIGHT_PTS)+" pts",
                    "  -- "+str(YAHTZEE_PTS)+" pts"]


# STUDENTS: do not modify Category and Chance!

class Category():
    """
    This is the Category class. You will need to create its subclasses to
    represent the different categories in Yahtzee. The Chance class is an
    example of one way to implement a category. You may choose to implement
    the categories differently, but you must have a way to represent each
    category and its associated score.
    """

    def __init__(self, index):
        """
        Creates an instance of a Category with the following attributes:

        index:      [int] which scorecard entry this is associated with
        is_filled:  [bool] whether a hand has been assigned to this category
                    (this is always False in the beginning)
        points:     [int] once a hand as been associated with this category,
                    the points attribute will reflect the score
        max_points: [int] the best score one can get with this category. this
                    field will be used for the scoreboard to let users know
                    how many points they stand to earn under this category

        Precondition: index is a valid category index (0-12)
        """
        assert index >= 0, "index must be a positive integer"
        assert index <= Rules.YAHTZEE, \
            "index must be no larger than "+str(Rules.YAHTZEE)
        self.index = index
        self.is_filled = False
        self.points = 0
        self.max_points = Rules.NUM_DICE * dice.Die.NUM_SIDES

    def score(self, hand):
        """
        Default score implementation that can be overridden by subclasses.

        This method does the following:
        1. Set the `is_filled` attribute to True
        2. Set the `points` attribute to the appropriate number of points,
            given the hand and category

        Returns None

        Default behavior: set points to 0.
        Subclasses must override this method for category-specific scoring.

        Precondition: hand is a Hand object
        """
        # STUDENTS: Don't return the score. Set the points attribute instead.
        self.is_filled = True
        self.points = 0

    def __str__(self):
        """ Returns a human-readable string representation of the Category. """
        # STUDENTS: This method should be sufficient for this class and any of its
        # subclasses.
        end = "/"+str(self.max_points)+"]"
        if not self.is_filled:
            scoretext = " [ "+end
        else:
            scoretext = " ["+str(self.points)+end
        return str(self.index) + ": "+ Rules.names[self.index]+\
            Rules.descriptions[self.index] + scoretext


class Chance(Category):
    """
    Chance is the simplest category in Yahtzee. Any 5-dice hand meets the
    criteria to count for Chance. The score is the sum of the values of all
    the dice in the hand.
    """

    def __init__(self, index):
        assert index == Rules.CHANCE, "index must be " + str(Rules.CHANCE)
        super().__init__(index)

    def score(self, hand):
        """
        When Chance is scored, simply sum the value of all dice in the hand.
        Also mark the category as filled. Each category can only be used once.
        """
        self.points = hand.score()
        self.is_filled = True

class Ones(Category):
    """
    Any hand that contains at least 1 dice roll of 1 meets the criteria to count
    for Ones. The score is the sum of the values of all the dices that are
    rolled as ones in the hand.
    """

    def __init__(self, index, ruleNum = Rules.ONES):
        assert index == ruleNum, "index must be " + str(ruleNum)
        super().__init__(index)
    '''maybe turn this into a subclass of Chance???'''

    def score(self, hand, num = Rules.ONES):
        """
        When Ones is scored, sum the value of all the ones rolled in the hand.
        Also mark the category as filled. Each cateogry can only be used once.
        """
        numRolls = 0
        for x in hand.get_dice():
            if(x.value == num):
                numRolls += 1
        self.points = numRolls * num
        self.is_filled = True

class Twos(Ones):
    """
    Any hand that contains at least 1 dice roll of 2 meets the criteria to count
    for Twos. The score is the sum of the values of all the dices that are
    rolled as twos in the hand.
    """

    def __init__(self, index):
        super().__init__(index, Rules.TWOS)

    def score(self, hand):
        """
        When Twos is scored, sum the value of all the twos rolled in the hand.
        Also mark the category as filled. Each cateogry can only be used once.
        """
        super().score(hand, Rules.TWOS)

class Threes(Ones):
    """
    Any hand that contains at least 1 dice roll of 3 meets the criteria to count
    for Threes. The score is the sum of the values of all the dices that are
    rolled as threes in the hand.
    """

    def __init__(self, index):
        super().__init__(index, Rules.THREES)

    def score(self, hand):
        """
        When Threes is scored, sum the value of all the threes rolled in the
        hand. Also mark the category as filled. Each cateogry can only be used
        once.
        """
        super().score(hand, Rules.THREES)

class Fours(Ones):
    """
    Any hand that contains at least 1 dice roll of 4 meets the criteria to count
    for Fours. The score is the sum of the values of all the dices that are
    rolled as fours in the hand.
    """

    def __init__(self, index):
        super().__init__(index, Rules.FOURS)

    def score(self, hand):
        """
        When Fours is scored, sum the value of all the fours rolled in the hand.
        Also mark the category as filled. Each cateogry can only be used once.
        """
        super().score(hand, Rules.FOURS)

class Fives(Ones):
    """
    Any hand that contains at least 1 dice roll of 5 meets the criteria to count
    for Fives. The score is the sum of the values of all the dices that are
    rolled as fives in the hand.
    """

    def __init__(self, index):
        super().__init__(index, Rules.FIVES)

    def score(self, hand):
        """
        When Fives is scored, sum the value of all the fives rolled in the hand.
        Also mark the category as filled. Each cateogry can only be used once.
        """
        super().score(hand, Rules.FIVES)

class Sixes(Ones):
    """
    Any hand that contains at least 1 dice roll of 6 meets the criteria to count
    for Sixes. The score is the sum of the values of all the dices that are
    rolled as sixes in the hand.
    """

    def __init__(self, index):
        super().__init__(index, Rules.SIXES)

    def score(self, hand):
        """
        When Sixes is scored, sum the value of all the sixes rolled in the hand.
        Also mark the category as filled. Each cateogry can only be used once.
        """
        super().score(hand, Rules.SIXES)

class Three_Of_A_Kind(Chance):
    """
    Any hand that contains at least 3 dice rolls of the same number meets the
    criteria to count for Three of a Kind. The score is the sum of all values in
    the hand.
    """
    def __init__(self, index, ruleNum = Rules.THREE_OF_A_KIND):
        assert index == ruleNum, "index must be " + str(ruleNum)
        super(Chance, self).__init__(index)

    def track(self, hand):
        """
        Keeps count of every possible rolled value in the hand. Each index
        represents a roll value, and the value at the index represents the
        number of times that value has been rolled.
        """
        tracker = [0,0,0,0,0,0]
        dice = hand.get_dice()
        for x in dice:
            tracker[x.value - 1] += 1
        return tracker

    def score(self, hand, streak = Rules.THREE_OF_A_KIND_STREAK):
        """
        When Three of a Kind is scored, the score will be 0 if there is
        no three of a kind value in the hand, or the the score will be the sum
        of all the values in the hand. The method will check if the hand has
        three of a kind and score accordingly.
        """
        streakFound = False
        values = self.track(hand)
        for x in values:
            if(x >= streak):
                streakFound = True
        if(streakFound == True):
            super().score(hand)
        else:
            self.points = 0
            self.is_filled = True

class Four_Of_A_Kind(Three_Of_A_Kind):
    """
    Any hand that contains at least 4 dice rolls of the same number meets the
    criteria to count for Four of a Kind. The score is the sum of all values in
    the hand.
    """
    def __init__(self, index):
        super().__init__(index, Rules.FOUR_OF_A_KIND)

    def score(self, hand):
        """
        When Four of a Kind is scored, the score will be 0 if there is
        no four of a kind value in the hand, or the the score will be the sum
        of all the values in the hand. The method will check if the hand has
        four of a kind and score accordingly.
        """
        super().score(hand, Rules.FOUR_OF_A_KIND_STREAK)

class Full_House(Three_Of_A_Kind):
    """
    Any hand that contains 3 dice rolls of the same number and 2 of another same
    number meets the criteria to count for Full House. The score is 25 points.
    """
    def __init__(self, index):
        super().__init__(index, Rules.FULL_HOUSE)

    def score(self, hand):
        """
        When Full House is scored, the score will be 0 if there is 3 of
        a kind of one value and two of a kind of another, the score will be 25.
        If not, the score will be 0. The method will check if the conditions
        are met for the hand and act accordingly.
        """
        values = super().track(hand)
        if(3 in values and 2 in values):
            self.points = Rules.FULL_HOUSE_PTS
            self.is_filled = True
        else:
            self.points = 0
            self.is_filled = True

class Sm_Straight(Category):
    """
    Any hand that contains a sequence of 4 dice values meets the criteria to
    count for Small Straight. The score for this is 30 points.
    """
    def __init__(self, index, ruleNum = Rules.SM_STRAIGHT):
        assert index == ruleNum, "index must be " + str(ruleNum)
        super().__init__(index)

    def getUniqueNum(self, hand):
        """
        Keeps track of every unique number rolled in the hand in a set.
        """
        numSet = set()
        dice = hand.get_dice()
        for x in dice:
            numSet.add(x.value)
        return numSet

    def score(self, hand, possibleSets = Rules.SM_STRAIGHT_SETS +
        Rules.LG_STRAIGHT_SETS, pts = Rules.SM_STRAIGHT_PTS):
        """
        When Small Straight is scored, the score will be 0 if there is
        not a sequence of 4 dice values or 30 if there exists a sequence of 4
        dice values in the hand. The method will check if the conditions are met
        and score section accordingly.
        """
        values = self.getUniqueNum(hand)
        for set in possibleSets:
            found = True
            for num in set:
                if num not in values:
                    found = False
                    break

            if(found == True):
                self.points = pts
                self.is_filled = True
                return None
        self.points = 0
        self.is_filled = True

class Lg_Straight(Sm_Straight):
    """
    Any hand that contains a sequence of 5 dice values meets the criteria to
    count for Large Straight. The score for this is 40 points.
    """
    def __init__(self, index):
        super().__init__(index, Rules.LG_STRAIGHT)

    def score(self, hand):
        """
        When a Large Straight is scored, the score will be 0 if ther eis not a
        sequence of 5 dice values or 30 if there eixsts a sequence of 5 dice
        values in the hand. The method will check if the conditions are met
        and award points accordingly.
        """
        super().score(hand, Rules.LG_STRAIGHT_SETS, Rules.LG_STRAIGHT_PTS)

class Yahtzee(Three_Of_A_Kind):
    """
    Any hand that contains 5 dice rolls of the same number qualifies as a
    Yahtzee. The score is equal to 50 points.
    """
    def __init__(self, index):
        super().__init__(index, Rules.YAHTZEE)

    def score(self, hand):
        super().score(hand, Rules.YAHTZEE_STREAK)
        if self.points > 0:
            self.points = 50

# STUDENTS: If you create any new classes, add them here.

class Scorecard():
    """
    The scorecard tells you what categories there are, what points can be
    earned, which ones have been filled, and what your total score is so far.
    """

    def __init__(self):
        """
        Instance attributes:
          total_score: [int] tells you how  many points have been earned
          categories: [list of Category] there are 13 categories in the game
                  and this list keeps track of each of them
        """
        self.total_score = 0
        self.categories = [None]*Rules.NUM_CATEGORIES
        self.categories[Rules.CHANCE] = Chance(Rules.CHANCE)
        # STUDENTS: does the Chance class meet the needs of the Chance Category?
        # if so, categories[0] is complete.
        # You will need to append 12 more categories to this scorecard.
        # If you wanted 12 more Chances you would do this:
        self.categories[Rules.ONES] = Ones(Rules.ONES)
        self.categories[Rules.TWOS] = Twos(Rules.TWOS)
        self.categories[Rules.THREES] = Threes(Rules.THREES)
        self.categories[Rules.FOURS]  = Fours(Rules.FOURS)
        self.categories[Rules.FIVES]  = Fives(Rules.FIVES)
        self.categories[Rules.SIXES]  = Sixes(Rules.SIXES)
        self.categories[Rules.THREE_OF_A_KIND]  = Three_Of_A_Kind(
            Rules.THREE_OF_A_KIND)
        self.categories[Rules.FOUR_OF_A_KIND]  = Four_Of_A_Kind(
            Rules.FOUR_OF_A_KIND)
        self.categories[Rules.FULL_HOUSE] = Full_House(Rules.FULL_HOUSE)
        self.categories[Rules.SM_STRAIGHT] = Sm_Straight(Rules.SM_STRAIGHT)
        self.categories[Rules.LG_STRAIGHT] = Lg_Straight(Rules.LG_STRAIGHT)
        self.categories[Rules.YAHTZEE] = Yahtzee(Rules.YAHTZEE)
        # ...
        # self.categories[Rules.YAHTZEE] = Chance(Rules.YAHTZEE)
        # You can change the class that you create, but do not change
        # the index or your game will not function properly.
        # The next 12 lines of code should be the ONLY lines you need to add
        # to the Scorecard class. Everything else has been done for you.


    # --------- STUDENTS: Do not modify any of the code below ---------

    def cat_prompt(self):
        print(self)
        print("How would you like to categorize these dice?")

    def set_hand(self, hand, choice):
        """ Associates a hand with one of the game categories. """
        self.categories[choice].score(hand)
        s = self.categories[choice].points
        print("You just earned "+str(s)+" points!\n")
        self.total_score += s

    def __str__(self):
        """ Prints out the scorecard, one category (row) at a time. """
        result = ""
        for c in self.categories:
            result += str(c)+"\n"
        return result

    def choice_okay(self, choice):
        """
        Makes the game more usable by not letting the user select a category
        that has already been chosen or that is not valid.
        """
        if not choice.isnumeric():
            print("Please enter a number.")
            return False
        choice = int(choice)
        if (choice < 0):
            print("category index must be a positive integer.")
            return False
        if (choice > Rules.YAHTZEE):
            print("The largest category index in Yahtzee is "+str(Rules.YAHTZEE))
            return False
        if (self.categories[choice] == None):
            print("This category has not been implemented yet.")
            return False
        if (self.categories[choice].is_filled):
            print("That category has already been filled.")
            return False
        return True

    def get_choice(self):
        """
        Prompts the user to pick a category that they wish apply
        their current hand to.
        """
        choice = input("Your choice: ")
        while(not self.choice_okay(choice)):
            choice = input("Your choice: ")
        return int(choice)

def get_hand():
    """ Rolls the dice and allows the user to re-roll up to 2 more times. """
    print("Rolling the dice...")
    hand = dice.Hand(Rules.NUM_DICE)
    if hand.initiate_reroll():
        hand.initiate_reroll()
    return hand

if __name__=='__main__':
    sc = Scorecard()
    print("Welcome to Yahtzee!")
    print(sc)
    n_turns = Rules.NUM_CATEGORIES - sc.categories.count(None)

    while (n_turns > 0):
        print("You have "+str(n_turns)+" turns left.")
        hand = get_hand()
        sc.cat_prompt()
        choice = sc.get_choice()
        sc.set_hand(hand, choice)
        print(sc)
        print("Current score = "+str(sc.total_score))
        print("--------------------------------------------")
        n_turns -= 1

    print("FINAL SCORE = "+str(sc.total_score)+"\nThanks for playing!")

class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0:
            return False

        count = Counter(hand)

        for card in count:
            # If card - 1 is present, this card can't be the very start of the whole sequence
            if card - 1 in count:
                continue
            
            # Now we are at the very start of a sequence of numbers
            # Move forward and resolve groups
            while card in count:
                start_count = count[card]
                if start_count > 0:
                    for i in range(card, card + groupSize):
                        if count[i] < start_count:
                            return False
                        count[i] -= start_count
                card += 1

        return True
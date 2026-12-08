class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize != 0:
            return False
        
        freqMap = {}

        for card in hand:
            freqMap[card] = 1 + freqMap.get(card, 0)
        
        for card in sorted(freqMap.keys()):
            count = freqMap[card]
            
            if count > 0:
                # Every card from `card` to `card + groupSize - 1` 
                # must have at least `count` copies available
                for i in range(card, card + groupSize):
                    if freqMap.get(i, 0) < count:
                        return False
                    freqMap[i] -= count
        
        return True



            
        

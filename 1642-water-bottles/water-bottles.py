class Solution(object):
    def numWaterBottles(self, numBottles, numExchange):
        final=numBottles
        while numBottles>=numExchange:
              newBottles = numBottles/numExchange
              remBottles = numBottles % numExchange
              final = final + newBottles
              numBottles = newBottles + remBottles 
        return final                       
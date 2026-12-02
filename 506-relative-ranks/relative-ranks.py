class Solution(object):
  def findRelativeRanks(self, score):
   
    sorted_scores = sorted(score, reverse=True)
    rank_map = {}
    medals = ["Gold Medal", "Silver Medal", "Bronze Medal"]
    
    for i, s in enumerate(sorted_scores):
        if i < 3:
            rank_map[s] = medals[i]
        else:
            rank_map[s] = str(i + 1)
            
    return [rank_map[s] for s in score]

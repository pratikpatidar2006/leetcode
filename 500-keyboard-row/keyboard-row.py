class Solution(object):
 def findWords(self, words):
        row1 = set("qwertyuiop")
        row2 = set("asdfghjkl")
        row3 = set("zxcvbnm")
    
        x = []
        for word in words:
            w_set = set(word.lower())
            if w_set <= row1 or w_set <= row2 or w_set <= row3:
                x.append(word)
            
        return x
 
                    
                    
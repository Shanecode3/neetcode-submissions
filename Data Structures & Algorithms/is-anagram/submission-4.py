class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        count={}
        for c in t:
            count[c]=count.get(c,0)+1
        for c in s:
            if count.get(c,0)==0:
                return False
            count[c]-=1
        return True
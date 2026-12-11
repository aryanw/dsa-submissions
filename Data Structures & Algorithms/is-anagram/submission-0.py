class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        store = {}
        for i in s:
            if i in store:
                store[i]+=1
            else:
                store[i] = 1
        for i in t:
            if i in store:
                store[i]-=1
                if store[i]<1:
                    del store[i]
            else:
                return False
        if len(store)>0:
            return False
        return True
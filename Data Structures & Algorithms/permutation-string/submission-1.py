class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        def check( d1, d2) -> bool:
            print(d1,d2)
            for k,v in d1.items():
                if d2.get(k, 0) != v:
                    return False
            return True

        if len(s1) > len(s2):
            return False

        l = 0
        r = len(s1)
        counter_s1 = {}
        counter_s2 = {}
        for i in range(len(s1)):
            counter_s1[s1[i]] = counter_s1.get(s1[i], 0) + 1
            counter_s2[s2[i]] = counter_s2.get(s2[i], 0) + 1
        if check(counter_s1, counter_s2):
            return True
        for j in range(r, len(s2)):
            counter_s2[s2[l]] -= 1
            counter_s2[s2[j]] = counter_s2.get(s2[j], 0) + 1
            l += 1

            if check(counter_s1, counter_s2):
                return True
        return False
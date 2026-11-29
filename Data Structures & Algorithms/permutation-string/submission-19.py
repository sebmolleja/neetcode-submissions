class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        l = 0
        s1_freq, s2_freq = {}, {}

        for char in s1:
            s1_freq[char] = s1_freq.get(char, 0) + 1

        for r in range(len(s2)):
            while (r - l + 1) > len(s1):
                s2_freq[s2[l]] -= 1
                if s2_freq[s2[l]] == 0:
                    del s2_freq[s2[l]]
                l += 1

            s2_freq[s2[r]] = s2_freq.get(s2[r], 0) + 1
            if s1_freq == s2_freq:
                return True
        
        return False
            




    """
     s1 = "abc", s2 = "lecabee"

     s1_freq = {
        a : 1
        b : 1
        c : 1
     }

     lecabee
       l
         r

    """
        
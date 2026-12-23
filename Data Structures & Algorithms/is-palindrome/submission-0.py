class Solution:
    def isPalindrome(self, s: str) -> bool:
        i,j = 0, len(s)-1
        while i<j:
            print ("s[i] = ", s[i], " s[j] = ", s[j])
            if not s[i].isalnum():
                i += 1
                continue
            if not s[j].isalnum():
                j-=1
                continue
            if s[i].upper() != s[j].upper():
                return False
            i += 1
            j -= 1
        return True
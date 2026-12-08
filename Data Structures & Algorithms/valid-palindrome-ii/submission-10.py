class Solution:
    def validPalindrome(self, s: str) -> bool:
        l = 0
        r = len(s)-1
        count = 1
        while (r>=l):
            if (s[l]!=s[r]):
                if (count==0):
                    print ("here")
                    return False
                else:
                    skipL = s[l+1:r+1]
                    skipR = s[l:r]
                    if (skipL == skipL[::-1]):
                        return True
                    return (skipL == skipL[::-1]) or (skipR == skipR[::-1])

            l = l+1
            r = r -1
        return True
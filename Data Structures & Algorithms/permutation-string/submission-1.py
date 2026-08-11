class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1)> len(s2):
            return False
        freq ={}
        win ={}

        l=0

        for i in s1:
            freq[i] = freq.get(i,0) + 1
        
        # First window
        for r in range(len(s1)):
            char = s2[r]
            win[char] = win.get(char,0)+1

        if win == freq:
            return True

        # Slide window
        for r in range(len(s1), len(s2)):
            char = s2[r]
            win[char] = win.get(char,0)+1

            # Remove left character
            left_char = s2[l]
            win[left_char] -=1

            if win[left_char]==0:
                del  win[left_char]
            
            l+=1
            # check current window
            if win == freq:
                return True

        

        return False



   

        

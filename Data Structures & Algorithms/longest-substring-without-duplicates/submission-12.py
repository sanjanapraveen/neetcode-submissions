class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l=0
        dict= {}
        if len(s)==0:
            return 0
        dict[s[l]]=1
        res=1
        r=l+1

        while(r<len(s)):
            if s[r] in dict:
                res= max(res, r-l)
                while(s[r] in dict):
                    del dict[s[l]] 
                    l+=1
                #keep incrementing l till s[l] is not in dict
            dict[s[r]]=1
            
            res= max(res,r-l+1)
            r+=1
        
        return res
class Solution:
    def trap(self, height: List[int]) -> int:
        cap=0
        leftHighest = [0] * len(height)
        rightHighest = [0] * len(height)        
        for i in range (0,len(height)):
                l=i-1
                if (l>=0):
                    if leftHighest[l] >height[l]:
                        leftHighest[i]= leftHighest[l]
                    else:
                        leftHighest[i]= height[l]

        for i in range (len(height)-1,-1,-1):
            r=i+1
            if (r < len(height) ):
                if  rightHighest[r] >height[r]:
                    rightHighest[i]= rightHighest[r]
                else:
                    rightHighest[i]= height[r]

        for i in range (len(height)):
            if (rightHighest[i]>0 and leftHighest[i]>0):
                if min(rightHighest[i],leftHighest[i])- height[i] >0:
                    cap+=min(rightHighest[i],leftHighest[i])- height[i]

        return cap 


        
class Solution {
    public int climbStairs(int n) {
        int n1=0,n2=1;
        int t=0;

        for(int i=0;i<n;i++){
            t = n2+n1;
            n1=n2;
            n2=t;

        }
        return t;
        
    }
}

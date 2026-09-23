class Solution {
    public int[] topKFrequent(int[] nums, int k) {

        Map<Integer,Integer> map= new HashMap<>();

        for(int n:nums){
            map.putIfAbsent(n,0);
            map.put(n,map.get(n)+1);
        }
        PriorityQueue<int[]> heap = new PriorityQueue<>((a,b)->a[0]-b[0]);
        //map sjould contains lowest no.on top, the nums with highest frequencies must be protected

        for(var entry: map.entrySet()){
            heap.add(new int[]{entry.getValue(),entry.getKey()});
            if(heap.size()>k){
                heap.poll();
            }
        }
        int[] res= new int[k];
        for(int i=0;i<k;i++){
            res[i]= heap.poll()[1];
        }
        return res;

        
    }
}

class Solution {
    public List<List<String>> groupAnagrams(String[] strs) {
        Map<String, List<String>> map= new HashMap<>();
        List<List<String>> res = new ArrayList<>();
        for(String s : strs){
            char[] c= s.toCharArray();
            Arrays.sort(c);
            String key = new String(c);
            if(map.containsKey(key)){
                map.get(key).add(s);
            }else{
                map.put(key,new ArrayList<>());
                map.get(key).add(s);
            }
        }
        for(var entry : map.entrySet()){
            res.add(entry.getValue());
        }
        return res;

        
    //for each word in the string of words
    //sort the word, if the sorted word exists in the map
    //append tomap
    
    
    }
}

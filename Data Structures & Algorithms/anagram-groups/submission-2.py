class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        dict = collections.defaultdict(list)

        for s in strs:
            dict[''.join(sorted(s))].append(s)

        res = []
        for s in dict:
            res.append(dict[s])

        return res
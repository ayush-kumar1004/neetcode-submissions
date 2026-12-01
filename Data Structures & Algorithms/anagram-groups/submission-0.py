class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = {}
        ans=[]
        for s in strs:
            val = "".join(sorted(s))
            if val not in d:
                d[val]=[]
            d[val].append(s)
        
        for key,values in d.items():
            ans.append(values)
        return ans

        
        
        


        
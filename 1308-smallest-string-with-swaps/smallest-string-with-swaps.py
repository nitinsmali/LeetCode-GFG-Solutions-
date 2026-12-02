class Solution(object):
    def smallestStringWithSwaps(self, s, pairs):
        """
        :type s: str
        :type pairs: List[List[int]]
        :rtype: str
        """
        n = len(s)
        parent = list(range(n))
        
        def find(i):
            if parent[i] != i:
                parent[i] = find(parent[i])
            return parent[i]
            
        def union(i, j):
            root_i = find(i)
            root_j = find(j)
            if root_i != root_j:
                parent[root_i] = root_j
                
        # Group connected indices together
        for u, v in pairs:
            union(u, v)
            
        groups = defaultdict(list)
        for i in range(n):
            groups[find(i)].append(i)
            
        # Sort characters within each connected component
        res = list(s)
        for indices in groups.values():
            chars = sorted(res[i] for i in indices)
            for idx, char in zip(indices, chars):
                res[idx] = char
                
        return "".join(res)
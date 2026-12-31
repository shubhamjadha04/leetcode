class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        count ={}

        for edge in edges:
            count[edge[0]] = count.get(edge[0],1)+1
            count[edge[1]] = count.get(edge[1],1)+1

        
        res = res = sorted(count.items(), key=lambda x: x[1], reverse=True)
        

        return res[0][0]
        
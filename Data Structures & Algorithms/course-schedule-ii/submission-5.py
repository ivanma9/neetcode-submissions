class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        graph = defaultdict(list)
        indegree= [0] * numCourses

        for c, pre in prerequisites:
            graph[pre].append(c)
            indegree[c] +=1

        q=deque()
        for i in range(numCourses):
            if indegree[i] == 0:
                q.append(i)

        res = []
        while(q):
            cur=q.popleft()
            res.append(cur)
            for nei in graph[cur]:
                indegree[nei]-=1
                if indegree[nei] == 0:
                    q.append(nei)
        
        return res if len(res) == numCourses else []
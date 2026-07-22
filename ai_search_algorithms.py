from collections import deque
import heapq

graph = {
    "Home": [("Gundavali Cross Road", 200)],
    "Gundavali Cross Road": [
        ("Home", 200),
        ("Dr. Sarvapalli Radhakrishnan Cross Road", 250)
    ],
    "Dr. Sarvapalli Radhakrishnan Cross Road": [
        ("Gundavali Cross Road", 250),
        ("Old Nagardas Road", 200)
    ],
    "Old Nagardas Road": [
        ("Dr. Sarvapalli Radhakrishnan Cross Road", 200),
        ("MVLU College", 200)
    ],
    "MVLU College": []
}

heuristic = {
    "Home": 850,
    "Gundavali Cross Road": 650,
    "Dr. Sarvapalli Radhakrishnan Cross Road": 400,
    "Old Nagardas Road": 200,
    "MVLU College": 0
}

# ---------------- BFS ----------------

def bfs(start, goal):
    queue = deque([(start,[start],0)])
    visited = set()
    explored = 0

    while queue:
        node,path,cost = queue.popleft()
        explored += 1

        if node==goal:
            return path,cost,explored

        if node not in visited:
            visited.add(node)

            for neigh,w in graph[node]:
                if neigh not in visited:
                    queue.append((neigh,path+[neigh],cost+w))

# ---------------- DFS ----------------

def dfs(start, goal):
    stack=[(start,[start],0)]
    visited=set()
    explored=0

    while stack:
        node,path,cost=stack.pop()
        explored+=1

        if node==goal:
            return path,cost,explored

        if node not in visited:
            visited.add(node)

            for neigh,w in reversed(graph[node]):
                if neigh not in visited:
                    stack.append((neigh,path+[neigh],cost+w))

# ---------------- UCS ----------------

def ucs(start,goal):
    pq=[]
    heapq.heappush(pq,(0,start,[start]))
    visited=set()
    explored=0

    while pq:
        cost,node,path=heapq.heappop(pq)
        explored+=1

        if node==goal:
            return path,cost,explored

        if node not in visited:
            visited.add(node)

            for neigh,w in graph[node]:
                heapq.heappush(pq,(cost+w,neigh,path+[neigh]))

# ------------ Greedy -----------------

def greedy(start,goal):
    pq=[]
    heapq.heappush(pq,(heuristic[start],start,[start],0))
    visited=set()
    explored=0

    while pq:
        h,node,path,cost=heapq.heappop(pq)
        explored+=1

        if node==goal:
            return path,cost,explored

        if node not in visited:
            visited.add(node)

            for neigh,w in graph[node]:
                heapq.heappush(pq,(heuristic[neigh],neigh,path+[neigh],cost+w))

# ---------------- A* ------------------

def astar(start,goal):
    pq=[]
    heapq.heappush(pq,(heuristic[start],0,start,[start]))
    visited=set()
    explored=0

    while pq:
        f,g,node,path=heapq.heappop(pq)
        explored+=1

        if node==goal:
            return path,g,explored

        if node not in visited:
            visited.add(node)

            for neigh,w in graph[node]:
                newg=g+w
                newf=newg+heuristic[neigh]
                heapq.heappush(pq,(newf,newg,neigh,path+[neigh]))

start = "Home"
goal = "MVLU College"

algorithms=[
    ("Breadth First Search",bfs),
    ("Depth First Search",dfs),
    ("Uniform Cost Search",ucs),
    ("Greedy Best First Search",greedy),
    ("A* Search",astar)
]

for name,algo in algorithms:
    path,cost,nodes=algo(start,goal)
    print("\n",name)
    print("Path :"," -> ".join(path))
    print("Total Cost :",cost)
    print("Nodes Explored :",nodes)
print("Pranay T003")
    

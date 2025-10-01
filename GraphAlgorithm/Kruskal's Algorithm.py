import heapq

def Kruskal(graph):
    edges = [] #간선들의 집합
    vertices = [i for i in graph.keys()] #정점들의 집합
    parent = {v : v for v in vertices} #parent의 초기값은 자기자신. / 간선 그룹의 부모(루트노드)를 확인하기 위해서 딕셔너리 형태로 저장.
    total_cost = 0

    def find(parent, x): #간선 그룹의 부모(루트노드)를 찾는 함수
        if parent[x] != x: #부모가 자기자신이 아니라면
            parent[x] = find(parent, parent[x]) #간선을 타고 부모노드를 찾음
        return parent[x] #자기자신과 부모의 값이 같다면 루트노드이므로 반환.

    def union(parent, x, y): #루트노드가 같다면 이어지는 간선이므로 합쳐주는 함수
        x_root = find(parent, x) #x그룹의 루트노드
        y_root = find(parent, y) #y그룹의 루트노드
        if x_root != y_root: #x와 y의 루트노드가 다르다면
            parent[y_root] = x_root # y그룹을 x그룹에 이어붙임.
            return True #이후 True 반환
        return False #합칠 필요가 없다면 False 반환

    for v in graph: #그래프를 순회하여 모든 간선들을 edges에 저장하기 위함.
        for u, weight in graph[v]:
            heapq.heappush(edges, (weight, v, u))


    
    """    while edges:
        w, v, u = heapq.heappop(edges)
        if v in vertexs and u in vertexs: #이 부분 수정 필요. (A B와 C D를 비교한 후 B C를 추가하려고 하면 무시되는 문제 발생.)
            continue
        total_cost += w
        if v not in vertexs:
            vertexs.append(v)
        if u not in vertexs:
            vertexs.append(u)
    """

    while edges: #간선 전체를 순회하며 비교 진행.
        weight, u, v = heapq.heappop(edges) #가중치가 최소인 간선들부터 진행.
        if union(parent, u, v): # u그룹과 v그룹을 합쳤다면
            total_cost += weight #가중치를 더해줌.
            print(f"간선 추가: {u}-{v} (가중치 {weight})") #확인

    return total_cost #전체 가중치의 합을 반환함.


# 예시 그래프 (인접 리스트)
graph = {
    'A': [('B', 1), ('C', 3), ('F', 3)],
    'B': [('A', 1), ('C', 1), ('D', 6)],
    'C': [('A', 3), ('B', 1), ('D', 5), ('E', 2)],
    'D': [('B', 6), ('C', 5), ('F', 2)],
    'E': [('C', 2)],
    'F': [('A', 3), ('D', 2)]
}

print(graph)

print("Kruskal's MST cost : ", Kruskal(graph))

import heapq

def Dijkstra(graph, start):
    result = {node: float('inf') for node in graph} #아직 아무데도 도착하지 않았음 -> 무한대로 시작
    result[start] = 0 #자기자신까지의 거리는 0

    min_heap = [(0, start)] # 최소힙: (start에서 노드까지의 거리, 목적지 노드)

    while min_heap:
        dist, node = heapq.heappop(min_heap) #dist는 start에서부터 node까지의 가중치, node는 현재노드

        if dist > result[node]: #현재 거리보다 작은값이 result에 들어가있다면 무시하고 진행
            continue

        for u, weight in graph[node]: # u: 주변 노드(연결되어있는 정점) / weight: 현재 정점에서 주변노드의 가중지
            distance = dist + weight # distance = 현재노드의 가중치 + 주변노드의 가중치

            if distance < result[u]: #총 도착지점 까지의 가중치가 result에 저장된 값보다 작다면 갱신함.
                result[u] = distance
                heapq.heappush(min_heap, (distance, u)) #이후 min_heap에 추가.

    return result

"""
위의 코드는 알고리즘 수업에서 했던 다익스트라 알고리즘 코드.
위 코드를 참고하여 휴리스틱을 추가하여 A*알고리즘 시도.
"""

def A_Star(graph, start, goal, h) :
    print("A* 알고리즘 실행")
     # f(n) 기준으로 최소값 갱신용
    f = {node: float('inf') for node in graph}  # f(n) = g(n) + h(n)
    g = {node: float('inf') for node in graph}  # g(n) = 실제 거리(start->node)
    
    g[start] = 0
    f[start] = h[start]  # 시작 노드 f(n) = 0 + h[start]

    min_heap = [(f[start], start)]  # 최소힙: (f(n), node)
    came_from = {}  # 경로 추적용

    while min_heap:
        print("현재 최소힙 :", min_heap)
        print("현재 f(n)값 :", f)
        
        current_f, node = heapq.heappop(min_heap) 
        #heappop을 통해 갱신한 경로는 heap에서 삭제 (이후 삭제된 노드에서 이어지는 노드들(인접노드)이 추가됨)
        print("현재 f값, 현재 노드 :", current_f, node)

        if node == goal:
            # 목표 도착 시 경로 복원
            path = [node]
            while node in came_from:
                node = came_from[node]
                path.append(node)
            path.reverse()
            #node == goal 이므로, came_from에서 goal -> start 순서로 path에 추가했기 때문에 reverse()
            return path, g[goal]  # g_score[goal] = 실제 거리

        for neighbor, weight in graph[node]:
            #인접 노드 순회
            print("인접 노드 :", neighbor)
            new_g = g[node] + weight #지금까지의 가중치 + 이웃한 노드의 가중치 (이웃한 노드 까지의 가중치 합)
            print("g(n) =", new_g)
            new_f = new_g + h[neighbor] #위의 값에 휴리스틱을 더한 값
            print("f(n) =", new_f)

            # f(n) 기준으로 갱신
            if new_f < f[neighbor]: #현재 f(n)값에 저장된 값보다 새로운 f(n)값이 작다면 교체. (새로운 최적의 값)
                came_from[neighbor] = node
                print("추적용 리스트 :", came_from)
                g[neighbor] = new_g
                print("시작지점에서 각 노드 까지의 실제 가중치 합 :", g)
                f[neighbor] = new_f
                print("시작지점에서 각 노드 까지의 f(n) 값 :", f)
                heapq.heappush(min_heap, (new_f, neighbor)) #최소힙에 추가 -> f(n)값에 따라 자동으로 오름차순 정렬

    return None, float('inf') #min_heap이 비정상적인 경우(인자가 잘못된 경우 등)에는 리턴


#제시된 그래프 (양방향 그래프)
graph = {
    'A': [('B', 6), ('F', 3)],
    'B': [('A', 6), ('C', 3), ('D', 2)],
    'C': [('B', 3), ('D', 1), ('E', 5)],
    'D': [('B', 2), ('C', 1), ('E', 8)],
    'E': [('C', 5), ('D', 8), ('I', 5), ('J', 5)],
    'F': [('A', 3), ('G', 1), ('H', 7)],
    'G': [('F', 1), ('I', 3)],
    'H': [('F', 7), ('I', 2)],
    'I': [('E', 5), ('G', 3), ('H', 2), ('J', 3)],
    'J': [('E', 5), ('I', 3)]
}

#각 노드에서 J노드(목표노드) 까지의 직선 거리
heuristic = {
    'A': 10,
    'B': 8,
    'C': 5,
    'D': 7,
    'E': 3,
    'F': 6,
    'G': 5,
    'H': 3,
    'I': 1,
    'J': 0
}

print("f(n)을 기준으로 노드를 선택한 경우 :", A_Star(graph, 'A', 'J', heuristic))

import heapq

def prim(graph, start):
    visited = set() #방문한 노드들 (중복 체크)
    min_heap = [(0, start)] #현재 방문한 노드에서 새로운 노드로 이어지는 가중치 비교
    total_cost = 0 #전체 가중치의 합

    while min_heap: #방문한 노드들 순회
        cost, u = heapq.heappop(min_heap) #cost = 가중치 u = 현재 노드
        if u in visited: #이미 방문한 노드는 MST에 포함되었으므로, 중복 연결 방지를 위해 무시
            continue #continue의 경우, 현재 반복을 중단하고 다음 반복으로 넘어감. (Break의 경우에는 반복문을 벗어나게 됨)
        visited.add(u) # 아니라면 visited에 추가.
        total_cost += cost #가중치 추가

        for v, weight in graph[u]: #현재 노드와 인접한 모든 노드를 확인하여, 아직 방문하지 않은 노드만 힙에 추가
            if v not in visited: #v(해당 노드)가 visited에 없다면
                heapq.heappush(min_heap, (weight, v)) #min_heap에 추가.
     
    return total_cost #전체 가중치를 반환

"""
heapq.heapify()가 필요없는 이유 :
    start값만 가지고 시작한 뒤, heapq.heappush()를 사용했기 때문에 이미 최소힙인 상태임.
    -> 새로 구성할 필요가 없음.


    따로 가중치를 계산 할 필요가 없는 이유:
    heapq.heappush()를 통해 최소힙으로 구성했기 때문에 heappop()에서 나오는 값은 항상 가중치가 최소임.
    그러므로 순서대로 visited에 있는지만 비교하면 됨(중복인지만 확인 후 중복이 아니라면 추가해줌.)
    이미 방문한 노드로 향하는 간선도 힙에 남아있을 수 있지만, 꺼낼 때 visited로 필터링되므로 문제되지 않음.
    예를 들어, C를 선택하고 그 이웃 D, E를 힙에 추가하면, 힙에는 (2, E), (5, D) 등이 추가될 수 있고, 이후 반복에서 (2, E)가 우선 선택된다.
"""


# 예시 그래프 (인접 리스트)
graph_prim = {
    'A': [('B', 1), ('C', 3), ('F', 3)],
    'B': [('A', 1), ('C', 1), ('D', 6)],
    'C': [('A', 3), ('B', 1), ('D', 5), ('E', 2)],
    'D': [('B', 6), ('C', 5), ('F', 2)],
    'E': [('C', 2)],
    'F': [('A', 3), ('D', 2)]
}

print(graph_prim)

print("Prim's MST cost:", prim(graph_prim, 'A'))
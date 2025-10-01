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

#예시 그래프 (양방향 그래프)
graph = {
    'A': [('B', 1), ('C', 3), ('F', 3)],
    'B': [('A', 1), ('C', 1), ('D', 6)],
    'C': [('A', 3), ('B', 1), ('D', 5), ('E', 2)],
    'D': [('B', 6), ('C', 5), ('F', 2)],
    'E': [('C', 2)],
    'F': [('A', 3), ('D', 2)]
}

print(graph)

print("Dijkstra's MST cost : ", Dijkstra(graph, 'A'))
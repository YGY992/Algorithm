def Bellman_Ford(graph, start):
    result = {node: float('inf') for node in graph} #아직 아무데도 도착하지 않았음 -> 무한대로 시작
    result[start] = 0 #자기자신까지의 거리는 0

    for i in range(len(graph) - 1):  # V-1번 반복 -> 모든 간선 확인
        for u in graph:
            for v, w in graph[u]:
                if result[u] + w < result[v]: #기존의 v까지보다 u까지의 최단거리에서 가중치를 더한 값이 더 작다면 갱신함.
                    result[v] = result[u] + w

    # 음의 사이클 확인
    for u in graph:
        for v, w in graph[u]:
            if result[u] + w < result[v]: #모든 간선을 확인 한 이후에도 거리 갱신이 가능한 경우 (반복할수록 거리가 작아지는 경우)
                return "음의 사이클 존재"

    return result

#예시 그래프 (방향 그래프)
graph = {
    'A': [('B', 4), ('C', 2)],
    'B': [('C', -2), ('D', 2)],
    'C': [('E', 3)],
    'D': [('F', 2)],
    'E': [('D', -1)],
    'F': []
}
print(graph)

print(f"Bellman-Ford : {Bellman_Ford(graph, 'A')}")

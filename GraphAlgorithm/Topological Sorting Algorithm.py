def topological_sort(graph):
    in_degree = {u: 0 for u in graph} #진입차수 초기화

    for u in graph: #그래프 전체 순회
        for v in graph[u]: #연결된 개수만큼 진입차수 증가.
            in_degree[v] += 1 #u -> v 로 연결된다면 v의 진입차수 증가.

    Q = [u for u in in_degree if in_degree[u] == 0] #진입차수가 0인 노드들을 먼저 초기화
    result = []

    while Q: #Q에 값이 존재하는 동안 반복. (Q에는 진입차수가 0인 노드들만 존재함.)
        u = Q.pop(0)  # 리스트의 맨 앞 요소를 꺼내어 result에 추가.
        result.append(u) 

        for v in graph[u]: #u가 진입하는 노드들의 진입차수 -1  (u와 연결된 간선을 삭제)
            in_degree[v] -= 1
            if in_degree[v] == 0: #v의 진입차수가 0이라면 Q에 추가.
                Q.append(v)

    if len(result) != len(graph): #graph의 노드 수와 result의 노드 수가 다르다면 일렬로 정렬되지 않는다는 뜻. (사이클이 존재한다는 뜻)
        return "사이클 존재, 순서 결정 불가"

    return result #최종 결과리스트 반환


graph = {
    '물 붓기': ['점화'],
    '봉지 뜯기': ['라면 넣기', '수프 넣기'],
    '점화': ['라면 넣기', '수프 넣기'],
    '라면 넣기': ['계란 풀기'],
    '수프 넣기': ['계란 풀기'],
    '계란 풀기': ['완성'],
    '완성': []
}

order = topological_sort(graph)
print("라면 끓이기 순서:")
for step in order:
    print(step)
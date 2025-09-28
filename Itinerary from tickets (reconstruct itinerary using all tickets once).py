from collections import defaultdict, deque

def find_itinerary(tickets, start=None, lexicographic=False):
   
    graph = defaultdict(list)
    indeg = defaultdict(int)
    outdeg = defaultdict(int)
    nodes = set()
    for a, b in tickets:
        graph[a].append(b)
        outdeg[a] += 1
        indeg[b] += 1
        nodes.add(a); nodes.add(b)

    if lexicographic:
        for k in graph:
            graph[k].sort(reverse=True)
    else:
        for k in graph:
            graph[k].reverse()  

    if start is None:
        start = None
        for node in nodes:
            if outdeg[node] - indeg[node] == 1:
                start = node
                break
        if start is None:
            candidates = [n for n in nodes if outdeg[n] > 0]
            start = min(candidates) if lexicographic and candidates else (candidates[0] if candidates else None)

    if start is None:
        return []

    stack = [start]
    route = []
    while stack:
        node = stack[-1]
        if graph[node]:
            nxt = graph[node].pop()
            stack.append(nxt)
        else:
            route.append(stack.pop())
    return route[::-1]

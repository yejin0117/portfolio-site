from collections import deque

N = 3                                   # 선교사/식인종 각 3명
BOAT = [(1, 0), (2, 0), (0, 1), (0, 2), (1, 1)]   # 배에 태울 (선교사, 식인종) 조합, 최대 2명
START, GOAL = (N, N, 1), (0, 0, 0)

def is_safe(m, c):
    rm, rc = N - m, N - c
    if not (0 <= m <= N and 0 <= c <= N):
        return False
    if m > 0 and c > m:   return False   # 왼쪽 둑 위험
    if rm > 0 and rc > rm: return False  # 오른쪽 둑 위험
    return True

def successors(state):
    m, c, boat = state
    d = -1 if boat == 1 else 1           # 왼쪽→오른쪽이면 왼쪽 인원 감소
    for bm, bc in BOAT:
        nm, nc = m + d * bm, c + d * bc
        if is_safe(nm, nc):
            yield (bm, bc), (nm, nc, 1 - boat)

def bfs():
    queue = deque([START])
    parent = {START: None}
    while queue:
        s = queue.popleft()
        if s == GOAL:
            path = []
            while parent[s]:
                prev, act = parent[s]
                path.append((prev, act, s)); s = prev
            return path[::-1], len(parent)
        for act, ns in successors(s):
            if ns not in parent:
                parent[ns] = (s, act)
                queue.append(ns)
    return None, len(parent)

def all_shortest(limit):
    """최단 길이(limit)의 모든 해를 DFS로 나열"""
    sols = []
    def dfs(s, path, visited):
        if len(path) > limit: return
        if s == GOAL: sols.append(path[:]); return
        for act, ns in successors(s):
            if ns not in visited:
                visited.add(ns); path.append((act, s[2]))
                dfs(ns, path, visited)
                path.pop(); visited.remove(ns)
    dfs(START, [], {START})
    return sols

def desc(act, from_left):
    bm, bc = act
    who = ' + '.join(x for x in [f"선교사 {bm}명" if bm else '', f"식인종 {bc}명" if bc else ''] if x)
    return f"{who}: {'왼쪽 → 오른쪽' if from_left else '오른쪽 → 왼쪽'}"

def bank(s):
    m, c, b = s
    L = 'M' * m + 'C' * c
    R = 'M' * (N - m) + 'C' * (N - c)
    boat = '[배]' if b else '    '
    boatR = '    ' if b else '[배]'
    return f"{L:>6} {boat} ~~~~ {boatR} {R:<6}"

if __name__ == '__main__':
    path, explored = bfs()
    print(" 0.", bank(START), "   ← 시작 상태")
    for i, (prev, act, s) in enumerate(path, 1):
        print(f"{i:2d}. {bank(s)}   ← {desc(act, prev[2] == 1)}")
    print(f"\n최소 이동 횟수: {len(path)}회  (탐색 중 발견한 서로 다른 상태 수: {explored}개)")
    sols = all_shortest(len(path))
    print(f"{len(path)}회짜리 최단 해는 모두 {len(sols)}가지")

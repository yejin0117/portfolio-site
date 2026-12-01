from collections import deque
import heapq

# =====================================================
# 공통: 상태, 연산자, 전이 구현 (슬라이드 코드)
# =====================================================

# 8-puzzle 상태를 튜플의 튜플로 표현 (불변 유지)
initial_state = ((1, 2, 3),
                 (4, 5, 6),
                 (7, 0, 8))  # 0 = 빈칸

goal_state = ((1, 2, 3),
              (4, 5, 6),
              (7, 8, 0))


def find_blank(state):
    for i, row in enumerate(state):
        for j, val in enumerate(row):
            if val == 0:
                return i, j
    return None


def get_neighbors(state):
    """현재 상태에서 가능한 모든 연산자 적용 결과(이웃 상태) 반환"""
    neighbors = []
    i, j = find_blank(state)
    directions = {
        "UP": (-1, 0),
        "DOWN": (1, 0),
        "LEFT": (0, -1),
        "RIGHT": (0, 1)
    }
    for action, (di, dj) in directions.items():
        ni, nj = i + di, j + dj
        if 0 <= ni < 3 and 0 <= nj < 3:
            new_state = [list(row) for row in state]
            # 빈칸과 타일 교환
            new_state[i][j], new_state[ni][nj] = new_state[ni][nj], new_state[i][j]
            neighbors.append((action, tuple(map(tuple, new_state))))
    return neighbors


def get_path(parent, state):
    """목표 상태에서 parent를 거슬러 올라가 action 순서 복원 (DFS/BFS/A* 공통)"""
    actions = []
    while parent[state] is not None:
        state, action = parent[state]
        actions.append(action)
    return actions[::-1]


# =====================================================
# 1. DFS 알고리즘의 구현 (깊이 우선 탐색, 스택 + 깊이 제한)
# =====================================================
def dfs(start, depth_limit=30):
    parent = {start: None}
    depth = {start: 0}
    stack = [start]
    while stack:
        cur = stack.pop()                       # 가장 나중에 넣은 상태부터 확장
        if cur == goal_state:
            return get_path(parent, cur)
        if depth[cur] >= depth_limit:
            continue
        for action, nxt in get_neighbors(cur):
            if nxt not in depth or depth[cur] + 1 < depth[nxt]:
                depth[nxt] = depth[cur] + 1
                parent[nxt] = (cur, action)
                stack.append(nxt)
    return None


# =====================================================
# 2. BFS 알고리즘의 구현 (너비 우선 탐색, 큐)
# =====================================================
def bfs(start):
    parent = {start: None}
    queue = deque([start])
    while queue:
        cur = queue.popleft()                   # 가장 먼저 넣은 상태부터 확장
        if cur == goal_state:
            return get_path(parent, cur)
        for action, nxt in get_neighbors(cur):
            if nxt not in parent:
                parent[nxt] = (cur, action)
                queue.append(nxt)
    return None


# =====================================================
# 3. A* 알고리즘의 구현 (f(n) = g(n) + h(n), h = 맨해튼 거리)
# =====================================================
def manhattan(state):
    """각 타일의 목표 위치까지 맨해튼 거리의 합"""
    dist = 0
    for i in range(3):
        for j in range(3):
            v = state[i][j]
            if v != 0:
                dist += abs(i - (v - 1) // 3) + abs(j - (v - 1) % 3)
    return dist


def astar(start):
    parent = {start: None}
    g = {start: 0}
    open_list = [(manhattan(start), start)]     # (f, state)
    while open_list:
        _, cur = heapq.heappop(open_list)       # f가 가장 작은 상태부터 확장
        if cur == goal_state:
            return get_path(parent, cur)
        for action, nxt in get_neighbors(cur):
            ng = g[cur] + 1
            if nxt not in g or ng < g[nxt]:
                g[nxt] = ng
                parent[nxt] = (cur, action)
                heapq.heappush(open_list, (ng + manhattan(nxt), nxt))
    return None


# =====================================================
# 테스트
# =====================================================
print("초기 상태:")
for row in initial_state:
    print(row)

print("\n가능한 연산자 적용 결과:")
for action, new_state in get_neighbors(initial_state):
    print(f"Action: {action}")
    for row in new_state:
        print(row)
    print("-" * 10)

print()
print("DFS:", dfs(initial_state))
print("BFS:", bfs(initial_state))
print("A*: ", astar(initial_state))

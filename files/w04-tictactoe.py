# 과제 2. 틱택토 - 슬라이드의 MINIMAX 의사코드를 그대로 파이썬으로 옮긴 코드
# X = MAX(승 +1), O = MIN(패 -1), 무승부 0
import math

LINES = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]

def TERMINAL(state):                     # 한 줄이 완성됐거나 빈칸이 없으면 종료
    return UTILITY(state) != 0 or ' ' not in state

def UTILITY(state):                      # X가 이기면 +1, O가 이기면 -1, 그 외 0
    for a, b, c in LINES:
        if state[a] != ' ' and state[a] == state[b] == state[c]:
            return 1 if state[a] == 'X' else -1
    return 0

def POSSIBLE_MOVES(state):               # 비어 있는 칸 번호
    return [i for i in range(9) if state[i] == ' ']

def APPLY_MOVE(state, move, player):     # 빈칸에 표시한 새 보드
    return state[:move] + player + state[move+1:]

def MINIMAX(state, depth, isMaximizingPlayer):
    if TERMINAL(state) or depth == 0:
        return UTILITY(state)
    if isMaximizingPlayer:               # MAX's turn (X)
        bestValue = -math.inf
        for move in POSSIBLE_MOVES(state):
            child = APPLY_MOVE(state, move, 'X')
            value = MINIMAX(child, depth - 1, False)
            bestValue = max(bestValue, value)
        return bestValue
    else:                                # MIN's turn (O)
        bestValue = math.inf
        for move in POSSIBLE_MOVES(state):
            child = APPLY_MOVE(state, move, 'O')
            value = MINIMAX(child, depth - 1, True)
            bestValue = min(bestValue, value)
        return bestValue

# ---- 실행 1: 빈 판에서 양쪽이 MINIMAX로 최선의 수를 두며 진행 ----
state = " " * 9
print("깊이  차례  연산")
print("-" * 16)
d = 0
while not TERMINAL(state):
    isMax = (d % 2 == 0)                         # 짝수 깊이 = X(MAX), 홀수 깊이 = O(MIN)
    player, symbol, op = ('X', '×', 'max') if isMax else ('O', '○', 'min')
    print(f"{d:>3}    {symbol}    {op}")
    remain = state.count(' ')
    values = [(MINIMAX(APPLY_MOVE(state, m, player), remain - 1, not isMax), m)
              for m in POSSIBLE_MOVES(state)]
    best = max(values) if isMax else min(values)  # MAX는 가장 큰 값, MIN은 가장 작은 값
    state = APPLY_MOVE(state, best[1], player)
    d += 1
print(f"{d:>3}   게임 끝")

# ---- 실행 2: 슬라이드의 상태 ① (깊이 6, X 차례) 검증 ----
print()
state = " XO" \
        " X " \
        "XOO"
depth = state.count(' ')                          # 남은 빈칸 수 = 끝까지 탐색
for move in POSSIBLE_MOVES(state):
    value = MINIMAX(APPLY_MOVE(state, move, 'X'), depth - 1, False)
    print(f"상태 ①에서 X를 {move//3+1}행 {move%3+1}열에 두면 → {value}")

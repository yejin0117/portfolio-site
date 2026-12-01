import math

# 슬라이드 트리를 리스트로 표현 (숫자 = 단말 값)
tree = [ [ [[5, 6], [7, 4, 5]], [[3]] ],          # 왼쪽 min
         [ [[6], [6, 9]],       [[7]] ],          # 가운데 min
         [ [[5]],               [[9, 8], [6]] ] ] # 오른쪽 min

def ALPHABETA(node, alpha, beta, isMaximizingPlayer):
    if isinstance(node, int):                    # 단말 노드
        return node
    if isMaximizingPlayer:                       # MAX's turn
        bestValue = -math.inf
        for i, child in enumerate(node):
            bestValue = max(bestValue, ALPHABETA(child, alpha, beta, False))
            alpha = max(alpha, bestValue)
            if alpha >= beta and node[i+1:]:     # β 절단 (남은 자식이 있을 때)
                print("β 절단 → 생략:", node[i+1:])
                break
        return bestValue
    else:                                        # MIN's turn
        bestValue = math.inf
        for i, child in enumerate(node):
            bestValue = min(bestValue, ALPHABETA(child, alpha, beta, True))
            beta = min(beta, bestValue)
            if alpha >= beta and node[i+1:]:     # α 절단 (남은 자식이 있을 때)
                print("α 절단 → 생략:", node[i+1:])
                break
        return bestValue

print("루트 값 =", ALPHABETA(tree, -math.inf, math.inf, True))

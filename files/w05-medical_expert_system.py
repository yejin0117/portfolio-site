
# 지식 베이스: 규칙 = IF (조건들) THEN (진단)
# priority : 우선순위(Salience) - 숫자가 클수록 먼저 선택
RULES = [
    # ---- 기존 규칙 ----
    {"name": "독감",       "conditions": ["발열", "기침"],               "priority": 5,
     "advice": "충분히 쉬고 수분을 섭취하세요. 고열이 지속되면 병원 방문."},
    {"name": "감기",       "conditions": ["목 아픔", "발열"],            "priority": 3,
     "advice": "휴식과 수분 섭취를 권장합니다."},
    {"name": "알레르기",   "conditions": ["재채기", "눈 가려움"],        "priority": 2,
     "advice": "알레르기 유발 물질을 피하고 항히스타민제를 고려하세요."},

    # ---- 실습 1: 편두통 규칙 추가 ----
    {"name": "편두통",     "conditions": ["두통", "메스꺼움"],           "priority": 3,
     "advice": "어둡고 조용한 곳에서 휴식하세요."},

    # ---- 새로운 규칙 5개 이상 ----
    {"name": "코로나19",   "conditions": ["발열", "기침", "후각 상실"],  "priority": 5,
     "advice": "자가진단키트 검사 후 결과에 따라 병원 방문."},
    {"name": "폐렴",       "conditions": ["발열", "기침", "호흡곤란"],   "priority": 7,
     "advice": "빠르게 병원 진료를 받으세요."},
    {"name": "장염",       "conditions": ["복통", "설사"],               "priority": 4,
     "advice": "기름진 음식을 피하고 수분을 보충하세요."},
    {"name": "식중독",     "conditions": ["복통", "설사", "구토"],       "priority": 4,
     "advice": "탈수에 주의하고 증상이 심하면 병원 방문."},
    {"name": "결막염",     "conditions": ["눈 충혈", "눈 가려움"],       "priority": 2,
     "advice": "눈을 비비지 말고 안과 진료를 받으세요."},
    {"name": "심근경색 의심(응급)", "conditions": ["가슴 통증", "호흡곤란"], "priority": 10,
     "advice": "즉시 119에 연락하세요!"},
]


def expert_system(symptoms):
    symptoms = set(symptoms)

    # 1단계: 매칭 - 조건이 모두 충족된 규칙들 = 충돌 집합(Conflict Set)
    conflict_set = [r for r in RULES if set(r["conditions"]) <= symptoms]

    if not conflict_set:
        return "해당하는 진단 없음"

    # 2단계: 충돌 해결 - 아래 순서로 정렬해서 맨 앞 규칙을 선택
    #   ① 우선순위(Priority/Salience)가 높은 규칙
    #   ② 같으면 조건이 더 많은 규칙 = 더 구체적인 규칙(Specificity)
    #   ③ 그래도 같으면 지식 베이스에 먼저 적힌 규칙(Rule Order)
    ranked = sorted(
        conflict_set,
        key=lambda r: (-r["priority"], -len(r["conditions"]), RULES.index(r)),
    )
    best = ranked[0]

    # 3단계: 결론 + 근거 설명
    result = f"최종 진단: {best['name']}\n"
    result += f"  근거: {', '.join(best['conditions'])} 증상이 모두 있음 (우선순위 {best['priority']})\n"
    result += f"  조언: {best['advice']}"
    if len(ranked) > 1:
        others = ", ".join(f"{r['name']}(우선순위 {r['priority']}, 조건 {len(r['conditions'])}개)"
                           for r in ranked[1:])
        result += f"\n  기타 후보: {others}"
    return result


# ---------------- 테스트 ----------------
tests = [
    ["발열", "기침"],                              # 기존: 독감
    ["두통", "메스꺼움"],                          # 실습 2: 편두통
    ["재채기", "발열"],                            # 진단 없음
    ["발열", "기침", "후각 상실"],                 # 독감 vs 코로나 → 구체성으로 코로나
    ["복통", "설사", "구토"],                      # 장염 vs 식중독 → 구체성으로 식중독
    ["발열", "기침", "호흡곤란", "가슴 통증"],     # 독감/폐렴/응급 → 우선순위로 응급
]

for t in tests:
    print(f"입력: {t}")
    print(expert_system(t))
    print("-" * 50)

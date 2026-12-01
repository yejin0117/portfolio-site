"""
미니 프로젝트 — 유방암 진단 보조 시스템 (kNN)
1) k를 1부터 100까지 바꿔 가며 테스트
2) 가장 정확도가 큰 k 찾기
+ 혼동행렬, 표준화 실험, 진단 보조 함수
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import confusion_matrix, classification_report

# ------------------------------------------------------------
# 1. 데이터 불러오기
# ------------------------------------------------------------
cancer = load_breast_cancer()
X, y = cancer.data, cancer.target          # target: 0 = 악성, 1 = 양성
print("데이터 크기:", X.shape)               # (569, 30)
print("악성 / 양성:", np.bincount(y))        # [212 357]

# ------------------------------------------------------------
# 2. 학습 / 테스트 분리 (8:2, 악성·양성 비율 유지)
# ------------------------------------------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42)

# ------------------------------------------------------------
# 3. 기본 실험: k를 1~100까지 바꿔 가며 테스트
# ------------------------------------------------------------
k_range = range(1, 101)
scores = []
for k in k_range:
    model = KNeighborsClassifier(n_neighbors=k)
    model.fit(X_train, y_train)
    scores.append(model.score(X_test, y_test))

best_k = scores.index(max(scores)) + 1
print(f"\n[기본 실험] 최적 k = {best_k}, 정확도 = {max(scores):.4f}")   # 13, 0.9474

# ------------------------------------------------------------
# 4. 최적 k 모델 자세히 보기 (혼동행렬)
# ------------------------------------------------------------
best_model = KNeighborsClassifier(n_neighbors=best_k).fit(X_train, y_train)
y_pred = best_model.predict(X_test)
print("\n[혼동행렬] 행 = 실제(악성, 양성), 열 = 예측(악성, 양성)")
print(confusion_matrix(y_test, y_pred))                         # [[38 4] [2 70]]
print(classification_report(y_test, y_pred, target_names=["악성", "양성"], digits=4))

# ------------------------------------------------------------
# 5. 추가 실험: 특성 표준화 후 같은 실험 반복
# ------------------------------------------------------------
scaler = StandardScaler().fit(X_train)    # 학습 데이터로만 맞춤
X_train_s = scaler.transform(X_train)
X_test_s = scaler.transform(X_test)

scaled_scores = []
for k in k_range:
    model = KNeighborsClassifier(n_neighbors=k)
    model.fit(X_train_s, y_train)
    scaled_scores.append(model.score(X_test_s, y_test))

best_scaled = max(scaled_scores)
best_scaled_ks = [k for k, s in zip(k_range, scaled_scores) if s == best_scaled]
print(f"[표준화 실험] 최고 정확도 = {best_scaled:.4f}, k = {best_scaled_ks}")   # 0.9825, [3, 17, 18]
print(f"[표준화 실험] k = 13 정확도 = {scaled_scores[12]:.4f}")                # 0.9737

# ------------------------------------------------------------
# 6. 그래프 저장
# ------------------------------------------------------------
plt.figure(figsize=(10, 5))
plt.plot(k_range, scores, label="Original")
plt.plot(k_range, scaled_scores, label="Standardized")
plt.axvline(best_k, color="gray", linestyle="--", label=f"best k = {best_k}")
plt.xlabel("k (n_neighbors)")
plt.ylabel("Test Accuracy")
plt.title("kNN Accuracy vs k (Breast Cancer)")
plt.legend()
plt.grid(alpha=0.3)
plt.savefig("knn_accuracy.png", dpi=150, bbox_inches="tight")

# ------------------------------------------------------------
# 7. 진단 보조 시스템: 표준화 + k = 13
# ------------------------------------------------------------
K = 13
system = KNeighborsClassifier(n_neighbors=K).fit(X_train_s, y_train)


def diagnose(sample):
    """세포 측정값 30개를 받아 판정, 투표 수, 신뢰도를 돌려준다."""
    z = scaler.transform([sample])
    neighbors = system.kneighbors(z, return_distance=False)[0]
    malignant_votes = int(np.sum(y_train[neighbors] == 0))
    pred = 0 if malignant_votes > K - malignant_votes else 1
    win = malignant_votes if pred == 0 else K - malignant_votes

    if win >= 12:
        confidence = "높음"
    elif win >= 10:
        confidence = "보통"
    else:
        confidence = "낮음 (추가 검사 권장)"

    return {
        "판정": "악성 의심" if pred == 0 else "양성 추정",
        "투표": f"13표 중 {win}표 ({win / K:.1%})",
        "신뢰도": confidence,
    }


# 사용 예시: 테스트 샘플 몇 개 진단해 보기
print("\n[진단 보조 시스템 예시]")
for i in [0, 35, 53]:
    result = diagnose(X_test[i])
    actual = "악성" if y_test[i] == 0 else "양성"
    print(f"테스트 샘플 #{i + 1}: {result} / 실제: {actual}")

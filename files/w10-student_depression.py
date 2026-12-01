import pandas as pd
import numpy as np
import statsmodels.api as sm
import statsmodels.formula.api as smf
from statsmodels.stats.outliers_influence import variance_inflation_factor
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix, classification_report

# 1) 데이터 불러오기 (Kaggle Student Depression Dataset)
df = pd.read_csv("C:/Users/yejin/Downloads/Student Depression Dataset.csv")
print("원본 데이터:", len(df))

# 2) 전처리: 학생만, 'Others' 응답과 결측치, 이상값 제거
df = df[df["Profession"] == "Student"]
print("학생만 남긴 후:", len(df))
df = df[df["Sleep Duration"] != "Others"]
print("수면 시간 Others 제거 후:", len(df))
df = df[df["Dietary Habits"] != "Others"]
print("식습관 Others 제거 후:", len(df))
df = df.dropna(subset=["Financial Stress"])
print("경제적 스트레스 결측 제거 후:", len(df))
# 이상값 제거: 1~5점 척도인데 0점인 응답, 학점 0점
df = df[(df["Academic Pressure"] != 0) & (df["Study Satisfaction"] != 0) & (df["CGPA"] != 0)]
print("이상값 제거 후 (최종 분석 인원):", len(df))

# 3) 범주형 변수 인코딩
df["Sleep"]  = df["Sleep Duration"].map({"Less than 5 hours": 4.5, "5-6 hours": 5.5,
                                         "7-8 hours": 7.5, "More than 8 hours": 8.5})
df["Diet"]   = df["Dietary Habits"].map({"Healthy": 0, "Moderate": 1, "Unhealthy": 2})
df["Family"] = (df["Family History of Mental Illness"] == "Yes").astype(int)
df["Male"]   = (df["Gender"] == "Male").astype(int)
df = df.rename(columns={"Academic Pressure": "AcademicPressure",
                        "Study Satisfaction": "StudySatisfaction",
                        "Work/Study Hours": "StudyHours",
                        "Financial Stress": "FinancialStress"})

# 4) 데이터 개요
print("\n[데이터 개요]")
print("우울증 인원:", df["Depression"].sum(), " 비율:", round(df["Depression"].mean(), 3))
print(df[["Age", "CGPA", "StudyHours"]].mean().round(2))
print("나이 범위:", df["Age"].min(), "~", df["Age"].max())

# 5) 그룹별 우울 비율 (Word 그래프와 표에 사용)
print("\n[그룹별 우울 비율]")
for col in ["AcademicPressure", "FinancialStress", "Dietary Habits", "Sleep Duration", "Gender"]:
    print(df.groupby(col)["Depression"].agg(["size", "mean"]).round(3), "\n")

# 6) 다중공선성 확인 (VIF)
print("[VIF]")
cols = ["AcademicPressure", "StudySatisfaction", "Sleep", "Diet", "FinancialStress",
        "StudyHours", "Family", "Age", "CGPA", "Male"]
X = sm.add_constant(df[cols].astype(float))
for i, c in enumerate(cols, start=1):
    print(c, round(variance_inflation_factor(X.values, i), 2))

# 7) 학습/검증 분리 (7:3)
train_df, test_df = train_test_split(df, test_size=0.3, random_state=42,
                                     stratify=df["Depression"])
print("\n학습:", len(train_df), " 검증:", len(test_df))

# 8) 로지스틱 회귀 모델
model = smf.logit("Depression ~ AcademicPressure + StudySatisfaction + Sleep + Diet"
                  " + FinancialStress + StudyHours + Family + Age + CGPA + Male",
                  data=train_df).fit()
print(model.summary())

# 9) 예측 및 평가
y_prob = model.predict(test_df)
y_pred = (y_prob >= 0.5).astype(int)
print("\nConfusion Matrix:\n", confusion_matrix(test_df["Depression"], y_pred))
print("\nClassification Report:\n", classification_report(test_df["Depression"], y_pred))
print("전부 우울로 예측할 때 정확도:", round(test_df["Depression"].mean(), 4))

# 10) 오즈비(OR) 계산: OR = exp(beta), 95% CI도 함께
tbl = model.summary2().tables[1].copy()
tbl = tbl.rename(columns={"Coef.": "beta", "P>|z|": "p_value",
                          "[0.025": "ci_low", "0.975]": "ci_high"})
tbl["OR"]         = np.exp(tbl["beta"])
tbl["OR_ci_low"]  = np.exp(tbl["ci_low"])
tbl["OR_ci_high"] = np.exp(tbl["ci_high"])
print(tbl[["beta", "p_value", "OR", "OR_ci_low", "OR_ci_high"]].round(4))

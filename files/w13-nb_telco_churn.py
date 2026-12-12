import pandas as pd, numpy as np, time, json
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from sklearn.model_selection import train_test_split, StratifiedKFold, cross_val_score
from sklearn.preprocessing import OneHotEncoder, StandardScaler, KBinsDiscretizer, OrdinalEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.naive_bayes import GaussianNB, CategoricalNB
from sklearn.svm import SVC
from sklearn.metrics import (accuracy_score, precision_score, recall_score, f1_score, roc_auc_score,
                             confusion_matrix, roc_curve, brier_score_loss)
from sklearn.calibration import calibration_curve

for f in fm.findSystemFonts():
    if "NotoSansCJK-Regular" in f: fm.fontManager.addfont(f)
plt.rcParams["font.family"] = "Noto Sans CJK JP"; plt.rcParams["axes.unicode_minus"] = False

df = pd.read_csv("telco.csv")
df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
n_blank = int(df["TotalCharges"].isna().sum())
df["TotalCharges"] = df["TotalCharges"].fillna(0)  # tenure 0 신규 고객
y = (df["Churn"] == "Yes").astype(int); X = df.drop(columns=["customerID", "Churn"])
num = ["tenure", "MonthlyCharges", "TotalCharges"]
cat = [c for c in X.columns if c not in num]
X[cat] = X[cat].astype(str)
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, stratify=y, random_state=42)

models = {
    "가우시안 NB (수치형 3개)": Pipeline([("ct", ColumnTransformer([("n", "passthrough", num)])), ("m", GaussianNB())]),
    "가우시안 NB (전체 변수)": Pipeline([("ct", ColumnTransformer([("n", StandardScaler(), num), ("c", OneHotEncoder(handle_unknown="ignore", sparse_output=False), cat)])), ("m", GaussianNB())]),
    "범주형 NB (전체 변수)": Pipeline([("ct", ColumnTransformer([("n", KBinsDiscretizer(n_bins=5, encode="ordinal", strategy="quantile"), num),
                                                              ("c", OrdinalEncoder(handle_unknown="use_encoded_value", unknown_value=-1), cat)])),
                                      ("m", CategoricalNB(alpha=1.0, min_categories=6))]),
    "SVM (RBF, class_weight=balanced)": Pipeline([("ct", ColumnTransformer([("n", StandardScaler(), num), ("c", OneHotEncoder(handle_unknown="ignore", sparse_output=False), cat)])),
                                                  ("m", SVC(kernel="rbf", C=1.0, gamma="scale", class_weight="balanced", probability=True, random_state=42))]),
}
res, probs, cms = [], {}, {}
cv = StratifiedKFold(5, shuffle=True, random_state=42)
for name, m in models.items():
    t0 = time.time(); m.fit(Xtr, ytr); tfit = time.time() - t0
    t0 = time.time(); p = m.predict_proba(Xte)[:, 1]; tpred = time.time() - t0
    pred = m.predict(Xte)
    cvauc = cross_val_score(m, Xtr, ytr, cv=cv, scoring="roc_auc").mean()
    probs[name] = p; cms[name] = confusion_matrix(yte, pred).tolist()
    res.append(dict(모델=name, 정확도=accuracy_score(yte, pred), 정밀도=precision_score(yte, pred), 재현율=recall_score(yte, pred),
                    F1=f1_score(yte, pred), AUC=roc_auc_score(yte, p), CV_AUC=cvauc, Brier=brier_score_loss(yte, p),
                    학습시간=tfit, 예측시간=tpred))
R = pd.DataFrame(res); print(R.round(3).to_string())

# 범주형 NB 임계값 조정: 재현율 0.80 이상이 되는 가장 높은 임계값
best = "범주형 NB (전체 변수)"; p = probs[best]
thr_rows = []
for th in [0.5, 0.4, 0.3, 0.25, 0.2, 0.15, 0.1]:
    pr = (p >= th).astype(int)
    thr_rows.append(dict(임계값=th, 정확도=accuracy_score(yte, pr), 정밀도=precision_score(yte, pr), 재현율=recall_score(yte, pr), F1=f1_score(yte, pr)))
TH = pd.DataFrame(thr_rows); print(TH.round(3).to_string())

# 범주형 NB가 본 이탈 신호: 우도비 P(값|이탈)/P(값|유지)
m = models[best]; nb = m.named_steps["m"]; ct = m.named_steps["ct"]
feats = num + cat
enc_num = ct.named_transformers_["n"]; enc_cat = ct.named_transformers_["c"]
rows = []
for j, f in enumerate(feats):
    lp = nb.feature_log_prob_[j]  # shape (2, n_cat)
    if f in num:
        edges = enc_num.bin_edges_[num.index(f)]
        labels = [f"{edges[k]:.0f}~{edges[k+1]:.0f}" for k in range(len(edges) - 1)]
    else:
        labels = list(enc_cat.categories_[cat.index(f)])
    for k, lab in enumerate(labels):
        if k >= lp.shape[1]: break
        lr = float(np.exp(lp[1, k] - lp[0, k]))
        rows.append(dict(변수=f, 값=lab, 우도비=lr))
LR = pd.DataFrame(rows).sort_values("우도비", ascending=False)
print(LR.head(8).round(2).to_string()); print(LR.tail(6).round(2).to_string())

# ---- 그림
plt.figure(figsize=(6.4, 4.8))
for name, p in probs.items():
    fpr, tpr, _ = roc_curve(yte, p); plt.plot(fpr, tpr, label=f"{name} (AUC {roc_auc_score(yte,p):.3f})")
plt.plot([0, 1], [0, 1], "k--", lw=.8); plt.xlabel("거짓 양성 비율"); plt.ylabel("참 양성 비율(재현율)"); plt.title("ROC 곡선"); plt.legend(fontsize=8); plt.tight_layout(); plt.savefig("roc.png", dpi=160); plt.close()

plt.figure(figsize=(6.4, 4.8))
for name in [best, "SVM (RBF, class_weight=balanced)", "가우시안 NB (전체 변수)"]:
    fp, mp = calibration_curve(yte, probs[name], n_bins=10, strategy="quantile"); plt.plot(mp, fp, "o-", label=name)
plt.plot([0, 1], [0, 1], "k--", lw=.8); plt.xlabel("모델이 예측한 이탈 확률"); plt.ylabel("실제 이탈 비율"); plt.title("확률 보정 곡선 (점선에 가까울수록 확률이 정확)"); plt.legend(fontsize=8); plt.tight_layout(); plt.savefig("calib.png", dpi=160); plt.close()

plt.figure(figsize=(6.4, 4.2))
for name, c in [(best, "#4a5ba8"), ("가우시안 NB (전체 변수)", "#e08a3c")]:
    plt.hist(probs[name], bins=20, alpha=.6, label=name, color=c)
plt.xlabel("예측한 이탈 확률"); plt.ylabel("고객 수"); plt.title("예측 확률 분포"); plt.legend(fontsize=8); plt.tight_layout(); plt.savefig("probhist.png", dpi=160); plt.close()

fig, axs = plt.subplots(1, 2, figsize=(8, 3.6))
for ax, name in zip(axs, [best, "SVM (RBF, class_weight=balanced)"]):
    cm = np.array(cms[name]); ax.imshow(cm, cmap="Blues")
    for i in range(2):
        for j in range(2): ax.text(j, i, cm[i, j], ha="center", va="center", fontsize=13, color="white" if cm[i, j] > cm.max() / 2 else "black")
    ax.set_xticks([0, 1], ["유지 예측", "이탈 예측"]); ax.set_yticks([0, 1], ["실제 유지", "실제 이탈"]); ax.set_title(name, fontsize=9)
plt.tight_layout(); plt.savefig("cm.png", dpi=160); plt.close()

json.dump(dict(n=len(df), churn_rate=float(y.mean()), n_blank=n_blank, ntr=len(Xtr), nte=len(Xte),
               results=R.to_dict("records"), thr=TH.to_dict("records"), lr_top=LR.head(8).to_dict("records"), lr_bot=LR.tail(6).to_dict("records"),
               cms=cms), open("results.json", "w"), ensure_ascii=False, indent=1)

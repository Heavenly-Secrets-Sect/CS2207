"""Ví dụ tính tay và thí nghiệm note 18: phân lớp và hồi quy trên dữ liệu có sẵn trong scikit-learn.

Chạy: uv run --no-project --with scikit-learn --with matplotlib python classification_regression.py   (dưới 1 phút)
"""
import warnings
from math import log2
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from sklearn.datasets import load_breast_cancer, load_diabetes, make_moons
from sklearn.dummy import DummyClassifier, DummyRegressor
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.linear_model import LassoCV, LinearRegression, LogisticRegression, RidgeCV
from sklearn.metrics import average_precision_score, f1_score, precision_score, recall_score
from sklearn.model_selection import RepeatedKFold, RepeatedStratifiedKFold, cross_val_predict, cross_validate
from sklearn.naive_bayes import GaussianNB
from sklearn.neighbors import KNeighborsClassifier, KNeighborsRegressor
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures, StandardScaler
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier, DecisionTreeRegressor

warnings.filterwarnings("ignore", category=FutureWarning)
HINH = Path(__file__).resolve().parents[1] / "figures" / "18-classification-regression.png"
XANH, CAM, TIM, XAM = "#257de0", "#f47230", "#7a4fc9", "#8a8a8a"


def vi_du():
    # (thu nhập, có nợ xấu, số khách trả đúng hạn, số khách vỡ nợ)
    bang = [("cao", "không", 4, 0), ("cao", "có", 1, 1), ("thấp", "không", 2, 1), ("thấp", "có", 0, 1)]
    H = lambda a, b: -sum(x / (a + b) * log2(x / (a + b)) for x in (a, b) if x)
    G = lambda a, b: 1 - (a * a + b * b) / (a + b) ** 2
    t, v = sum(r[2] for r in bang), sum(r[3] for r in bang)
    print("gốc", t, v, "H", round(H(t, v), 3), "Gini", round(G(t, v), 3))
    for cot, ten in ((0, "thu nhập"), (1, "nợ xấu")):
        nhom = {k: (sum(r[2] for r in bang if r[cot] == k), sum(r[3] for r in bang if r[cot] == k)) for k in {r[cot] for r in bang}}
        con = lambda f: sum((a + b) / (t + v) * f(a, b) for a, b in nhom.values())
        print(ten, nhom, "IG", round(H(t, v) - con(H), 3), "giảm Gini", round(G(t, v) - con(G), 3))
    for ten, n, i in (("trả", t, 2), ("vỡ", v, 3)):
        thap, no = sum(r[i] for r in bang if r[0] == "thấp"), sum(r[i] for r in bang if r[1] == "có")
        print("NB", ten, f"{n}/{t + v} x {thap}/{n} x {no}/{n} =", round(n / (t + v) * thap / n * no / n, 4), "Laplace", round(n / (t + v) * (thap + 1) / (n + 2) * (no + 1) / (n + 2), 4))
    x, y = np.array([1, 2, 3, 4, 5.0]), np.array([2, 4, 5, 4, 5.0])
    m = LinearRegression().fit(x[:, None], y)
    d = m.predict(x[:, None])
    print("hồi quy", m.coef_, m.intercept_, "dự đoán", d.round(2), "SSE", ((y - d) ** 2).sum().round(3), "R2", round(m.score(x[:, None], y), 3), "MAE", abs(y - d).mean().round(3), "RMSE", np.sqrt(((y - d) ** 2).mean()).round(3))
    y2 = y.copy()
    y2[4] = 25
    print("đổi điểm cuối thành 25: hệ số", LinearRegression().fit(x[:, None], y2).coef_)


def main():
    vi_du()
    chuan = lambda m: make_pipeline(StandardScaler(), m)
    X, y = load_breast_cancer(return_X_y=True)
    y = 1 - y  # 1 = ác tính
    print("\nung thư vú", X.shape, "ác tính", y.mean().round(3))
    phan_lop = {
        "đoán lớp đông nhất": DummyClassifier(),
        "Naive Bayes": GaussianNB(),
        "cây quyết định": DecisionTreeClassifier(random_state=0),
        "k-NN (chưa chuẩn hóa)": KNeighborsClassifier(5),
        "k-NN (đã chuẩn hóa)": chuan(KNeighborsClassifier(5)),
        "hồi quy logistic": chuan(LogisticRegression(max_iter=5000)),
        "SVM (RBF)": chuan(SVC()),
        "random forest": RandomForestClassifier(200, random_state=0, n_jobs=4),
    }
    cv = RepeatedStratifiedKFold(n_splits=5, n_repeats=3, random_state=0)
    for t, m in phan_lop.items():
        k = cross_validate(m, X, y, cv=cv, scoring={"acc": "accuracy", "recall": "recall", "f1": "f1", "ap": "average_precision"})
        print(f"  {t:24s}", " ".join(f"{s} {k['test_' + s].mean():.3f}±{k['test_' + s].std(ddof=1):.3f}" for s in ("acc", "recall", "f1", "ap")))

    X2, y2 = load_diabetes(return_X_y=True)
    print("\ntiểu đường", X2.shape, "y TB", y2.mean().round(1), "SD", y2.std().round(1))
    hoi_quy = {
        "đoán trung bình": DummyRegressor(),
        "tuyến tính": LinearRegression(),
        "Ridge": chuan(RidgeCV(np.logspace(-2, 4, 25))),
        "Lasso": chuan(LassoCV(cv=5, random_state=0)),
        "cây (không giới hạn)": DecisionTreeRegressor(random_state=0),
        "cây (sâu 3)": DecisionTreeRegressor(max_depth=3, random_state=0),
        "k-NN (k = 15)": chuan(KNeighborsRegressor(15)),
        "random forest": RandomForestRegressor(200, random_state=0, n_jobs=4),
        "bậc 2, không phạt": make_pipeline(PolynomialFeatures(2), LinearRegression()),
        "bậc 2, Ridge": make_pipeline(PolynomialFeatures(2), StandardScaler(), RidgeCV(np.logspace(-2, 4, 25))),
    }
    cv = RepeatedKFold(n_splits=5, n_repeats=3, random_state=0)
    for t, m in hoi_quy.items():
        k = cross_validate(m, X2, y2, cv=cv, scoring={"r2": "r2", "mae": "neg_mean_absolute_error", "rmse": "neg_root_mean_squared_error"}, return_train_score=True)
        print(f"  {t:22s} R2 {k['test_r2'].mean():.3f}±{k['test_r2'].std(ddof=1):.3f} (train {k['train_r2'].mean():.3f}) MAE {-k['test_mae'].mean():.1f} RMSE {-k['test_rmse'].mean():.1f}")

    fig, axes = plt.subplots(2, 2, figsize=(13, 10), constrained_layout=True)
    ax = axes[0, 0]
    A, a = make_moons(200, noise=0.28, random_state=1)
    luoi = np.stack(np.meshgrid(np.linspace(-2, 3, 300), np.linspace(-1.5, 2, 300)), -1)
    for m, mau, net, t in ((LogisticRegression(), "#222222", "--", "hồi quy logistic: thẳng"), (DecisionTreeClassifier(random_state=0), "#d1352b", ":", "cây không giới hạn: vụn"), (SVC(), "#2c9c6a", "-", "SVM RBF: cong mượt")):
        Z = m.fit(A, a).predict(luoi.reshape(-1, 2)).reshape(300, 300)
        ax.contour(luoi[..., 0], luoi[..., 1], Z, [0.5], colors=mau, linestyles=net, linewidths=2)
        ax.plot([], [], color=mau, ls=net, lw=2, label=t)
    for lop, mau, dau in ((0, XANH, "o"), (1, CAM, "^")):
        ax.scatter(*A[a == lop].T, color=mau, marker=dau, s=32, edgecolor="white", linewidth=0.6)
    ax.set(xlabel="đặc trưng 1", ylabel="đặc trưng 2", ylim=(-1.5, 2.6))
    ax.set_title("A. Ba ranh giới trên cùng dữ liệu mô phỏng", loc="left", fontweight="bold", fontsize=11)
    ax.legend(frameon=False, loc="upper right", fontsize=9)

    ax = axes[0, 1]
    p = cross_val_predict(phan_lop["hồi quy logistic"], X, y, cv=5, method="predict_proba")[:, 1]
    ng = np.linspace(0.01, 0.99, 99)
    P, R = (np.array([f(y, p >= n) for n in ng]) for f in (precision_score, recall_score))
    ax.plot(ng, P, color=XANH, lw=2, label="precision")
    ax.plot(ng, R, color=CAM, lw=2, ls="--", label="recall")
    for n in (0.1, 0.5, 0.9):
        q = p >= n
        print(f"ngưỡng {n}: P {precision_score(y, q):.3f} R {recall_score(y, q):.3f} F1 {f1_score(y, q):.3f} sót {int(((~q) & (y == 1)).sum())} báo nhầm {int((q & (y == 0)).sum())}")
    print("AP", round(average_precision_score(y, p), 3))
    ax.axvline(0.5, color=XAM, ls=":")
    ax.set(xlabel="ngưỡng xác suất để báo ác tính", ylabel="giá trị", ylim=(0.6, 1.01))
    ax.set_title("B. Đổi ngưỡng: được cái này, mất cái kia", loc="left", fontweight="bold", fontsize=11)
    ax.legend(frameon=False, loc="lower right")

    ax = axes[1, 0]
    sau = range(1, 16)
    k = [cross_validate(DecisionTreeRegressor(max_depth=d, random_state=0), X2, y2, cv=cv, scoring="neg_root_mean_squared_error", return_train_score=True) for d in sau]
    tr, te = [-i["train_score"].mean() for i in k], [-i["test_score"].mean() for i in k]
    print("cây hồi quy, RMSE kiểm định theo độ sâu", dict(zip(sau, np.round(te, 1).tolist())), "train sâu 15:", round(tr[-1], 1))
    ax.plot(sau, tr, color=XANH, marker="o", lw=2, label="train")
    ax.plot(sau, te, color=CAM, marker="^", lw=2, label="kiểm định chéo")
    ax.axvline(int(np.argmin(te)) + 1, color=XAM, ls=":")
    ax.set(xlabel="độ sâu của cây", ylabel="RMSE (thấp là tốt)", ylim=(0, None))
    ax.set_title("C. Quá khớp: train giảm mãi, kiểm định tăng lại", loc="left", fontweight="bold", fontsize=11)
    ax.legend(frameon=False, loc="lower left", bbox_to_anchor=(0.12, 0.02))

    ax = axes[1, 1]
    d = cross_val_predict(LinearRegression(), X2, y2, cv=5)
    ax.scatter(d, y2 - d, s=22, color=XANH, alpha=0.6, edgecolor="white", linewidth=0.4)
    ax.axhline(0, color="#222", lw=1.2)
    chia = np.array_split(np.argsort(d), 3)
    print("SD phần dư theo ba nhóm dự đoán thấp, vừa, cao:", [round(float((y2 - d)[i].std(ddof=1)), 1) for i in chia])
    ax.set(xlabel="giá trị dự đoán", ylabel="phần dư = thật − dự đoán")
    ax.set_title("D. Phần dư của hồi quy tuyến tính", loc="left", fontweight="bold", fontsize=11)
    for ax in axes.flat:
        ax.grid(color="#e6e6e6")
        ax.set_axisbelow(True)
        ax.spines[["top", "right"]].set_visible(False)
    fig.savefig(HINH, dpi=140)


if __name__ == "__main__":
    main()

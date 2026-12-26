"""Thí nghiệm note 8: cải thiện mô hình hay cải thiện nhãn?

Chạy: uv run --no-project --with scikit-learn --with matplotlib python model_centric.py   (khoảng 20 giây)

Dữ liệu: chữ số viết tay 8x8 có sẵn trong scikit-learn. Nhiễu nhãn được thêm có chủ đích
vào tập train; tập test luôn giữ nhãn gốc và chỉ dùng để chấm điểm.
"""
import warnings
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from sklearn.datasets import load_digits
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GridSearchCV, cross_val_predict, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

# scikit-learn 1.10 đổi C thành alpha = 1/C; giữ C để chạy được cả bản cũ.
warnings.filterwarnings("ignore", message="'C' was deprecated", category=FutureWarning)

HINH = Path(__file__).resolve().parents[1] / "figures" / "08-model-centric-vs-data-centric.png"
NHIEU, SO_LAN = (0.0, 0.1, 0.3), 5
XAM, XANH, CAM, NGOC, MUC = "#8a8a8a", "#257de0", "#f47230", "#00b894", "#191919"
CACH = [("Mốc: hồi quy logistic", XAM, "o"), ("Mô hình: tinh chỉnh C", XANH, "s"), ("Mô hình: đổi sang SVM RBF", XANH, "s"),
        ("Dữ liệu: lọc nhãn nghi sai", CAM, "^"), ("Dữ liệu: sửa đúng mọi nhãn", CAM, "^"),
        ("Cả hai: SVM + lọc nhãn", NGOC, "D"), ("Cả hai: SVM + nhãn đúng", NGOC, "D")]


def logistic(C=1.0):
    return make_pipeline(StandardScaler(), LogisticRegression(C=C, max_iter=2000))


def svm():
    return make_pipeline(StandardScaler(), SVC())


def mot_lan(X, y, nhieu, seed):
    A, B, a, b = train_test_split(X, y, test_size=0.4, stratify=y, random_state=seed)
    rng = np.random.default_rng(seed)
    n, sai = a.copy(), rng.random(len(a)) < nhieu
    n[sai] = (a[sai] + rng.integers(1, 10, sai.sum())) % 10
    # Lọc nhãn: bỏ mẫu mà dự đoán chéo trên train không khớp nhãn. Không đụng tới test.
    giu = cross_val_predict(logistic(0.01), A, n, cv=5) == n
    do = lambda m, U, v: (m.fit(U, v).predict(B) == b).mean()
    luoi = GridSearchCV(logistic(), {"logisticregression__C": [0.001, 0.01, 0.1, 1, 10]}, cv=5)
    return [do(logistic(), A, n), do(luoi, A, n), do(svm(), A, n), do(logistic(), A[giu], n[giu]), do(logistic(), A, a),
            do(svm(), A[giu], n[giu]), do(svm(), A, a)], 1 - giu.mean()


def main():
    X, y = load_digits(return_X_y=True)
    fig, axes = plt.subplots(1, 3, figsize=(13, 4.6), sharey=True, constrained_layout=True)
    for ax, nhieu in zip(axes, NHIEU):
        kq = [mot_lan(X, y, nhieu, s) for s in range(SO_LAN)]
        R = np.array([k[0] for k in kq]) * 100
        tb, sd = R.mean(0), R.std(0, ddof=1)
        print(f"\nNhãn sai {nhieu:.0%}; bộ lọc bỏ {np.mean([k[1] for k in kq]):.1%} tập train")
        for i, (ten, mau, dau) in enumerate(CACH):
            print(f"  {ten:32s} {tb[i]:.1f} ± {sd[i]:.1f}")
            ax.errorbar(tb[i], -i, xerr=sd[i], color=mau, marker=dau, ms=9, lw=2)
            ax.annotate(f"{tb[i]:.1f}".replace(".", ","), (tb[i], -i), xytext=(0, 9), textcoords="offset points", ha="center", fontsize=9, color=MUC)
        ax.axvline(tb[0], color=XAM, lw=1, ls="--", zorder=0)
        ax.set(xlim=(82, 100), xticks=(85, 90, 95, 100), ylim=(-6.6, 0.7), yticks=range(0, -7, -1), yticklabels=[c[0] for c in CACH], xlabel="độ chính xác trên test (%)")
        ax.set_title(f"Nhãn train sai {nhieu:.0%}", loc="left", fontweight="bold", fontsize=11)
        ax.grid(axis="x", color="#e6e6e6")
        ax.spines[["top", "right"]].set_visible(False)
    fig.savefig(HINH, dpi=150)


if __name__ == "__main__":
    main()

"""Thí nghiệm note 11: giá trị Shapley của đặc trưng, tính đúng theo định nghĩa.

Chạy: uv run --no-project --with scikit-learn --with matplotlib python shapley.py   (dưới 1 phút)

Dữ liệu: diabetes có sẵn trong scikit-learn (442 bệnh nhân, 10 đặc trưng, đoán mức tiến triển bệnh sau 1 năm).
Đặc trưng "vắng mặt" được thay bằng giá trị của các mẫu nền lấy từ tập train.
"""
from itertools import permutations
from math import comb
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from sklearn.datasets import load_diabetes
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

HINH = Path(__file__).resolve().parents[1] / "figures" / "11-shapley.png"
CAM, XANH, XAM = "#f47230", "#257de0", "#8a8a8a"


def tro_choi(v, n):
    """Shapley bằng cách duyệt mọi thứ tự; v nhận frozenset."""
    s = np.zeros(n)
    tt = list(permutations(range(n)))
    for t in tt:
        S = frozenset()
        for i in t:
            s[i] += v(S | {i}) - v(S)
            S |= {i}
    return s / len(tt)


def bang_v(f, x, nen):
    """v(S) cho mọi tập con S; S mã hoá bằng số nhị phân, bit j bật nghĩa là biết đặc trưng j."""
    n = len(x)
    bat = (np.arange(2**n)[:, None] >> np.arange(n)) & 1 == 1
    Z = np.where(bat[:, None, :], x, nen[None])
    return f(Z.reshape(-1, n)).reshape(2**n, -1).mean(1)


def shapley_dung(v):
    n = int(np.log2(len(v)))
    ma = np.arange(2**n)
    co = np.array([bin(m).count("1") for m in ma])
    s = np.zeros(n)
    for j in range(n):
        S = ma[(ma >> j) & 1 == 0]
        w = np.array([1 / (n * comb(n - 1, k)) for k in co[S]])
        s[j] = (w * (v[S | (1 << j)] - v[S])).sum()
    return s


def shapley_mc(v, m, rng):
    """Ước lượng bằng m thứ tự ngẫu nhiên."""
    n = int(np.log2(len(v)))
    s = np.zeros(n)
    for _ in range(m):
        S = 0
        for j in rng.permutation(n):
            s[j] += v[S | (1 << j)] - v[S]
            S |= 1 << int(j)
    return s / m


def gb():
    return GradientBoostingRegressor(n_estimators=100, max_depth=3, learning_rate=0.05, subsample=0.8, max_features=0.5, random_state=0)


def chuan_bi():
    d = load_diabetes(scaled=False)
    A, B, a, b = train_test_split(d.data, d.target, test_size=0.25, random_state=0)
    return A, B, a, b, list(d.feature_names), A[np.random.default_rng(0).choice(len(A), 50, replace=False)]


def main():
    print("Găng tay (1 trái, 2 phải):", tro_choi(lambda S: float(0 in S and len(S) > 1), 3).round(4))
    gia_nha = {(): 3.0, (0,): 4.0, (1,): 3.5, (0, 1): 5.0}
    print("Giá nhà (diện tích, vị trí):", tro_choi(lambda S: gia_nha[tuple(sorted(S))], 2))

    A, B, a, b, ten, nen = chuan_bi()
    tt = LinearRegression().fit(A, a)
    s = shapley_dung(bang_v(tt.predict, B[0], nen))
    print("Mô hình tuyến tính, khớp w(x - trung bình):", np.allclose(s, tt.coef_ * (B[0] - nen.mean(0))))

    mh = gb().fit(A, a)
    print(f"R2 trên test: {mh.score(B, b):.2f}")
    V = [bang_v(mh.predict, x, nen) for x in B[:40]]
    P = np.array([shapley_dung(v) for v in V])
    print("Tổng bằng f(x) - trung bình:", np.allclose(P.sum(1), mh.predict(B[:40]) - mh.predict(nen).mean()))
    chung = np.abs(P).mean(0)
    print("Tầm quan trọng chung:", {ten[j]: round(float(chung[j]), 1) for j in np.argsort(-chung)})
    print(f"Mẫu 1: trung bình {V[0][0]:.1f}, dự đoán {V[0][-1]:.1f};", {ten[j]: round(float(P[0, j]), 1) for j in np.argsort(-np.abs(P[0]))})

    # Thêm một bản sao của bmi rồi huấn luyện lại
    them = lambda M: np.c_[M, M[:, ten.index("bmi")]]
    mh2 = gb().fit(them(A), a)
    P2 = np.array([shapley_dung(bang_v(mh2.predict, x, them(nen))) for x in them(B[:40])])
    c2 = np.abs(P2).mean(0)
    print(f"Sau khi chép bmi: R2 {mh2.score(them(B), b):.2f}, bmi {c2[ten.index('bmi')]:.1f}, bản sao {c2[-1]:.1f}")

    M, rng = (5, 20, 80, 320, 1280), np.random.default_rng(0)
    loi = [np.mean([np.sqrt(((shapley_mc(V[0], m, rng) - P[0]) ** 2).mean()) for _ in range(20)]) for m in M]
    print("Sai số Monte Carlo:", {m: round(float(e), 3) for m, e in zip(M, loi)})

    fig, ax = plt.subplots(1, 3, figsize=(14, 4.6), constrained_layout=True)
    o = np.argsort(chung)
    ax[0].barh([ten[j] for j in o], chung[o], color=XANH, height=0.65)
    ax[0].set_title("Toàn cục: |Shapley| trung bình, 40 bệnh nhân", loc="left", fontweight="bold", fontsize=11)
    ax[0].set_xlabel("điểm tiến triển bệnh")
    o, goc = np.argsort(np.abs(P[0])), V[0][0]
    for i, j in enumerate(o):
        p = P[0, j]
        ax[1].barh(i, p, left=goc, color=CAM if p > 0 else XANH, height=0.65)
        ax[1].annotate(f"{p:+.1f}".replace(".", ","), (max(goc, goc + p), i), xytext=(4, 0), textcoords="offset points", va="center", fontsize=9)
        goc += p
    ax[1].axvline(V[0][0], color=XAM, ls="--", lw=1)
    ax[1].axvline(goc, color="#191919", lw=1)
    ax[1].set_yticks(range(len(o)), [f"{ten[j]} = {B[0, j]:g}" for j in o])
    ax[1].set_xlim(V[0][0] - 12, goc + 18)
    ax[1].set_title(f"Một bệnh nhân: từ {V[0][0]:.0f} (gạch) đến {goc:.0f} (liền)", loc="left", fontweight="bold", fontsize=11)
    ax[1].set_xlabel("dự đoán của mô hình")
    ax[2].loglog(M, loi, color=CAM, marker="^", lw=2, label="lấy mẫu thứ tự")
    ax[2].loglog(M, loi[0] * np.sqrt(M[0] / np.array(M)), color=XAM, ls="--", label="tốc độ 1/√m")
    ax[2].set_title("Ước lượng Monte Carlo", loc="left", fontweight="bold", fontsize=11)
    ax[2].set(xlabel="số thứ tự ngẫu nhiên m", ylabel="sai số so với giá trị đúng")
    ax[2].legend(frameon=False)
    for x in ax:
        x.grid(color="#e6e6e6")
        x.set_axisbelow(True)
        x.spines[["top", "right"]].set_visible(False)
    fig.savefig(HINH, dpi=150)


if __name__ == "__main__":
    main()

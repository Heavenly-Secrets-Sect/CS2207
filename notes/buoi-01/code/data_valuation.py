"""Thí nghiệm note 10: định giá từng mẫu train bằng KNN-Shapley, so với leave-one-out và ngẫu nhiên.

Chạy: uv run --no-project --with scikit-learn --with matplotlib python data_valuation.py   (dưới 1 phút)

Dữ liệu: chữ số viết tay 8x8 có sẵn trong scikit-learn, 20% nhãn train bị làm sai có chủ đích.
Giá trị được tính trên tập validation; độ chính xác được chấm trên tập test riêng.
"""
import warnings
from itertools import combinations
from math import comb
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from sklearn.datasets import load_digits
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

warnings.filterwarnings("ignore", message="'C' was deprecated", category=FutureWarning)

HINH = Path(__file__).resolve().parents[1] / "figures" / "10-data-valuation.png"
K, SO_LAN, BO = 5, 5, (0, 0.1, 0.2, 0.3, 0.4, 0.5)
KIEU = {"KNN-Shapley": ("#f47230", "^", "-"), "leave-one-out": ("#257de0", "s", "-."), "ngẫu nhiên": ("#8a8a8a", "o", "--")}


def shapley_vet_can(v, n):
    """Shapley đúng theo định nghĩa: duyệt mọi tập con. Chỉ dùng được khi n nhỏ."""
    s = np.zeros(n)
    for i in range(n):
        con_lai = [j for j in range(n) if j != i]
        for k in range(n):
            for S in combinations(con_lai, k):
                s[i] += (v(S + (i,)) - v(S)) / (n * comb(n - 1, k))
    return s


def dung_nhan(A, a, V, b):
    """Với từng mẫu validation: thứ tự mẫu train từ gần tới xa và nhãn có khớp không."""
    d = ((V[:, None] - A) ** 2).sum(-1)
    tt = np.argsort(d, axis=1, kind="stable")
    return tt, (a[tt] == b[:, None]).astype(float)


def knn_shapley(A, a, V, b, k=K):
    """Công thức đệ quy của Jia và cộng sự (2019), đúng tuyệt đối, cần n >= k."""
    n = len(a)
    tt, m = dung_nhan(A, a, V, b)
    s = np.empty_like(m)
    s[:, -1] = m[:, -1] / n
    for i in range(n - 2, -1, -1):
        s[:, i] = s[:, i + 1] + (m[:, i] - m[:, i + 1]) / k * min(k, i + 1) / (i + 1)
    tong = np.zeros(n)
    np.add.at(tong, tt.ravel(), s.ravel())
    return tong / len(b)


def knn_loo(A, a, V, b, k=K):
    """Bỏ một láng giềng trong nhóm k thì láng giềng thứ k + 1 thế chỗ."""
    tt, m = dung_nhan(A, a, V, b)
    tong = np.zeros(len(a))
    np.add.at(tong, tt[:, :k].ravel(), ((m[:, :k] - m[:, [k]]) / k).ravel())
    return tong / len(b)


def kiem_tra():
    v = {(): 0.5, (0,): 0.7, (1,): 0.7, (2,): 0.5, (0, 1): 0.7, (0, 2): 0.8, (1, 2): 0.8, (0, 1, 2): 0.8}
    print("Ví dụ A, B, C:", shapley_vet_can(lambda S: v[tuple(sorted(S))], 3).round(4))
    rng = np.random.default_rng(0)
    A, V, a, b = rng.normal(size=(8, 2)), rng.normal(size=(4, 2)), rng.integers(0, 2, 8), rng.integers(0, 2, 4)

    def loi_ich(S):
        S = list(S)
        return dung_nhan(A[S], a[S], V, b)[1][:, :3].sum() / 3 / len(b) if S else 0.0

    print("KNN-Shapley khớp vét cạn:", np.allclose(knn_shapley(A, a, V, b, 3), shapley_vet_can(loi_ich, 8)))
    print("Tổng giá trị bằng lợi ích của cả tập:", np.isclose(knn_shapley(A, a, V, b, 3).sum(), loi_ich(range(8))))


def mot_lan(X, y, seed):
    A, T, a, t = train_test_split(X, y, test_size=0.4, stratify=y, random_state=seed)
    V, T, b, t = train_test_split(T, t, test_size=0.6, stratify=t, random_state=seed)
    rng = np.random.default_rng(seed)
    n, sai = a.copy(), rng.random(len(a)) < 0.2
    n[sai] = (a[sai] + rng.integers(1, 10, sai.sum())) % 10
    gia = {"KNN-Shapley": knn_shapley(A, n, V, b), "leave-one-out": knn_loo(A, n, V, b), "ngẫu nhiên": rng.random(len(n))}
    kq = {}
    for ten, g in gia.items():
        tt = np.lexsort((rng.random(len(g)), g))  # giá trị bằng nhau thì xếp ngẫu nhiên
        for f in BO:
            m = int(f * len(n))
            for huong, thu_tu in (("thấp", tt), ("cao", tt[::-1])):
                giu = thu_tu[m:]
                mo_hinh = make_pipeline(StandardScaler(), LogisticRegression(max_iter=2000)).fit(A[giu], n[giu])
                kq[ten, huong, f] = (mo_hinh.predict(T) == t).mean() * 100
            kq[ten, "trúng", f] = 100 * sai[tt[:m]].sum() / sai.sum()
    kq["bằng 0"] = 100 * (gia["leave-one-out"] == 0).mean()
    return kq


def main():
    kiem_tra()
    X, y = load_digits(return_X_y=True)
    kq = [mot_lan(X, y, s) for s in range(SO_LAN)]
    print(f"Mẫu có giá trị leave-one-out đúng bằng 0: {np.mean([k['bằng 0'] for k in kq]):.0f}%")
    fig, axes = plt.subplots(1, 3, figsize=(14, 4.6), constrained_layout=True)
    for ax, huong, tieu_de in zip(axes, ("thấp", "cao", "trúng"), ("Bỏ mẫu giá trị thấp trước", "Bỏ mẫu giá trị cao trước", "Tìm nhãn sai: xem từ giá trị thấp")):
        print(f"\n{tieu_de}")
        for ten, (mau, dau, net) in KIEU.items():
            R = np.array([[k[ten, huong, f] for f in BO] for k in kq])
            print(f"  {ten:14s}", " ".join(f"{f:.0%}: {m:.1f}±{s:.1f}" for f, m, s in zip(BO, R.mean(0), R.std(0, ddof=1))))
            ax.errorbar([100 * f for f in BO], R.mean(0), R.std(0, ddof=1), color=mau, marker=dau, ls=net, lw=2, ms=7, capsize=3, label=ten)
        ax.set_title(tieu_de, loc="left", fontweight="bold", fontsize=11)
        ax.set(xlabel="phần trăm tập train", ylabel="nhãn sai tìm được (%)" if huong == "trúng" else "độ chính xác trên test (%)")
        ax.grid(color="#e6e6e6")
        ax.spines[["top", "right"]].set_visible(False)
    axes[1].legend(frameon=False, loc="lower left")
    fig.savefig(HINH, dpi=150)


if __name__ == "__main__":
    main()

"""Thí nghiệm note 13: LAVA, định giá dữ liệu bằng optimal transport, không cần chọn mô hình.

Chạy: uv run --no-project --with scikit-learn --with matplotlib --with pot python lava.py   (dưới 1 phút)

Dữ liệu và cách chia giống note 10. Hai kiểu hỏng: 20% nhãn sai, hoặc 20% ảnh bị cộng nhiễu mạnh.
Đây là bản viết lại từ công thức trong bài báo, dùng OT chính xác trên pixel; không phải mã của tác giả.
"""
import os
import sys
import time
import warnings
from pathlib import Path

sys.dont_write_bytecode = True
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
os.environ["PYTHONWARNINGS"] = "ignore::SyntaxWarning"  # cảnh báo vô hại của thư viện POT ở tiến trình con
warnings.filterwarnings("ignore", category=SyntaxWarning)

import numpy as np
import ot
from joblib import Parallel, delayed
from scipy.stats import spearmanr
from sklearn.datasets import load_digits
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from data_valuation import KIEU, knn_shapley, plt

HINH = Path(__file__).resolve().parents[1] / "figures" / "13-lava.png"
SO_LAN, BO = 5, (0, 0.1, 0.2, 0.3, 0.4, 0.5)
MAU = {"LAVA": ("#7a4fc9", "D", "-"), "KNN-Shapley": KIEU["KNN-Shapley"], "ngẫu nhiên": KIEU["ngẫu nhiên"]}


def deu(n):
    return np.full(n, 1 / n)


def chi_phi(A, a, V, b, c=1.0):
    """d(x, x') + c * W_d(phân phối đặc trưng của nhãn y bên train, của nhãn y' bên validation)."""
    d = ot.dist(A, V, metric="euclidean")
    nhan_t, ia = np.unique(a, return_inverse=True)
    nhan_v, ib = np.unique(b, return_inverse=True)
    W = np.zeros((len(nhan_t), len(nhan_v)))
    for i in range(len(nhan_t)):
        for j in range(len(nhan_v)):
            M = d[np.ix_(ia == i, ib == j)]
            W[i, j] = ot.emd2(deu(M.shape[0]), deu(M.shape[1]), M)
    return d + c * W[ia][:, ib], W


def hieu_chinh(f):
    """Gradient hiệu chỉnh: f_i trừ trung bình các f_j còn lại."""
    return f - (f.sum() - f) / (len(f) - 1)


def lava(A, a, V, b, c=1.0):
    """Trả về (gradient hiệu chỉnh từng mẫu train, khoảng cách OT). Gradient càng LỚN thì mẫu càng xấu."""
    M, _ = chi_phi(A, a, V, b, c)
    _, log = ot.emd(deu(len(a)), deu(len(b)), M, log=True, numItermax=2_000_000)
    return hieu_chinh(log["u"]), log["cost"]


def kiem_tra():
    A, V = np.array([[0.0], [1.0], [10.0]]), np.array([[0.0], [10.0]])
    b = np.array([0, 1])
    for ten, a in (("mẫu 2 nhãn sai", [0, 1, 1]), ("sửa nhãn mẫu 2", [0, 0, 1])):
        M, W = chi_phi(A, np.array(a), V, b)
        g, kc = lava(A, np.array(a), V, b)
        print(f"Ví dụ, {ten}: khoảng cách {kc:.3f}, gradient {g.round(3)}\n  W nhãn {W.round(3).tolist()}\n  chi phí {M.round(3).tolist()}")
    print("Ví dụ, bỏ mẫu 2:", round(lava(A[[0, 2]], np.array([0, 1]), V, b)[1], 3))

    rng = np.random.default_rng(0)
    M, p, q = rng.random((7, 5)), deu(7), rng.dirichlet(np.ones(5))
    g = hieu_chinh(ot.emd(p, q, M, log=True)[1]["u"])
    e, goc = 1e-5, ot.emd2(p, q, M)
    so = []
    for i in range(7):
        r = p - e / 6
        r[i] = p[i] + e
        so.append((ot.emd2(r, q, M) - goc) / e)
    print("Gradient khớp sai phân hữu hạn:", np.allclose(g, so, atol=1e-4))


def chia(X, y, seed):
    A, T, a, t = train_test_split(X, y, test_size=0.4, stratify=y, random_state=seed)
    V, T, b, t = train_test_split(T, t, test_size=0.6, stratify=t, random_state=seed)
    return A, a, V, b, T, t


def lam_sai_nhan(a, ti_le, rng):
    n, sai = a.copy(), rng.random(len(a)) < ti_le
    n[sai] = (a[sai] + rng.integers(1, 10, sai.sum())) % 10
    return n, sai


def logistic():
    return make_pipeline(StandardScaler(), LogisticRegression(max_iter=2000))


def so_phuong_phap(X, y, seed):
    A, a, V, b, T, t = chia(X, y, seed)
    kq = {}
    for hong in ("nhãn sai", "ảnh nhiễu"):
        rng = np.random.default_rng(seed)
        n, sai = lam_sai_nhan(a, 0.2, rng)
        B = A
        if hong == "ảnh nhiễu":
            n, B = a, A.copy()
            B[sai] = A[sai] + rng.normal(0, 0.5, A[sai].shape)
        t0 = time.perf_counter()
        g, _ = lava(B, n, V, b)
        t1 = time.perf_counter()
        gia = {"LAVA": -g, "KNN-Shapley": knn_shapley(B, n, V, b), "ngẫu nhiên": rng.random(len(n))}
        kq["giây", hong] = (t1 - t0, time.perf_counter() - t1)
        for ten, v in gia.items():
            tt = np.argsort(v)
            for f in BO:
                m = int(f * len(n))
                kq[hong, ten, "trúng", f] = 100 * sai[tt[:m]].sum() / sai.sum()
                if f in (0, 0.2, 0.5):
                    kq[hong, ten, "acc", f] = 100 * logistic().fit(B[tt[m:]], n[tt[m:]]).score(T, t)
        if hong == "nhãn sai":
            for c in (0, 0.5, 1, 2, 5):
                kq["c", c] = 100 * sai[np.argsort(-lava(B, n, V, b, c)[0])[: int(0.2 * len(n))]].sum() / sai.sum()
            theo_nhan = g - np.array([np.median(g[n == k]) for k in range(10)])[n]
            kq["trung vị", 0] = 100 * sai[np.argsort(-theo_nhan)[: int(0.2 * len(n))]].sum() / sai.sum()
            M, _ = chi_phi(B, n, V, b)
            for eps in (0.01, 0.1, 1.0):
                log = ot.sinkhorn(deu(len(n)), deu(len(b)), M, eps, method="sinkhorn_log", numItermax=1000, stopThr=1e-6, log=True, warn=False)[1]
                u = log["log_u"] * eps
                kq["eps", eps] = spearmanr(u, g)[0]
                kq["eps trúng", eps] = 100 * sai[np.argsort(-u)[: int(0.2 * len(n))]].sum() / sai.sum()
    return kq


def khoang_cach_va_acc(X, y, seed):
    A, a, V, b, _, _ = chia(X, y, seed)
    dong = []
    for r in (0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6):
        n, _ = lam_sai_nhan(a, r, np.random.default_rng(seed))
        dong.append([lava(A, n, V, b)[1]] + [100 * m.fit(A, n).score(V, b) for m in (logistic(), KNeighborsClassifier(5))])
    return dong


def ve_van_chuyen(ax):
    """Bộ đồ chơi 2D: hai lớp, một mẫu train bị gán nhãn sai (vòng đỏ)."""
    rng = np.random.default_rng(3)
    tam = np.array([[0, 0], [4, 0.6]])
    a, b = np.repeat([0, 1], 10), np.repeat([0, 1], [7, 6])
    A, V = tam[a] + rng.normal(0, 0.6, (20, 2)), tam[b] + rng.normal(0, 0.6, (13, 2))
    lech = a.copy()
    lech[[2, 4]] = 1
    print("\nBộ 2D, sai một chiều (mẫu 2 và 4, A thành B):", lava(A, lech, V, b)[0].round(1))
    a[[2, 14]] = [1, 0]
    M, _ = chi_phi(A, a, V, b)
    P, log = ot.emd(deu(20), deu(13), M, log=True)
    print("Bộ 2D, sai hai chiều (mẫu 2 và 14):", hieu_chinh(log["u"]).round(1))
    for i, j in zip(*np.nonzero(P > 1e-9)):
        ax.plot(*np.c_[A[i], V[j]], color="#d1352b" if i in (2, 14) else "#b5b5b5", lw=30 * P[i, j], zorder=1)
    for lop, mau in ((0, "#257de0"), (1, "#f47230")):
        ax.scatter(*A[a == lop].T, s=70, color=mau, edgecolor="white", zorder=3, label=f"train, nhãn {'AB'[lop]}")
        ax.scatter(*V[b == lop].T, s=70, facecolor="white", edgecolor=mau, linewidth=2, marker="s", zorder=3, label=f"validation, nhãn {'AB'[lop]}")
    ax.scatter(*A[[2, 14]].T, s=260, facecolor="none", edgecolor="#d1352b", linewidth=2, zorder=4, label="train bị gán nhãn sai")
    ax.set_ylim(min(A[:, 1].min(), V[:, 1].min()) - 1.5, None)
    ax.set(xlabel="đặc trưng 1", ylabel="đặc trưng 2")
    ax.legend(frameon=False, fontsize=8, loc="lower center", ncol=3)


def main():
    kiem_tra()
    X, y = load_digits(return_X_y=True)
    X = X / 16
    fig, axes = plt.subplots(2, 2, figsize=(12.5, 9), constrained_layout=True)
    ve_van_chuyen(axes[0, 0])
    axes[0, 0].set_title("A. Kế hoạch vận chuyển trên bộ 2D", loc="left", fontweight="bold", fontsize=11)

    viec = [delayed(f)(X, y, s) for f in (khoang_cach_va_acc, so_phuong_phap) for s in range(SO_LAN)]
    ra = Parallel(n_jobs=5, inner_max_num_threads=1)(viec)
    D, kq = np.array(ra[:SO_LAN]).mean(0), ra[SO_LAN:]
    print("\nNhãn sai 0..60%: khoảng cách, logistic, k-NN\n", D.round(2))
    for cot, ten, mau, dau in ((1, "hồi quy logistic", "#257de0", "s"), (2, "k-NN (K = 5)", "#f47230", "^")):
        axes[0, 1].plot(D[:, 0], D[:, cot], color=mau, marker=dau, lw=2, ms=7, label=ten)
    for i in (0, 2, 4, 6):
        axes[0, 1].annotate(f"{10 * i}% nhãn sai", (D[i, 0], D[i, 1]), xytext=(-6, -15), textcoords="offset points", ha="right", fontsize=8, color="#555")
    axes[0, 1].set(xlabel="khoảng cách train – validation", ylabel="độ chính xác trên validation (%)", ylim=(35, 103), xlim=(2.6, 3.85))
    axes[0, 1].set_title("B. Khoảng cách tăng thì độ chính xác giảm", loc="left", fontweight="bold", fontsize=11)
    axes[0, 1].legend(frameon=False, loc="lower left")

    tb = lambda *k: np.array([r[k] for r in kq])
    for ax, hong, chu in zip(axes[1], ("nhãn sai", "ảnh nhiễu"), "CD"):
        print(f"\n{hong}; giây LAVA, KNN-Shapley:", tb("giây", hong).mean(0).round(2))
        for ten, (mau, dau, net) in MAU.items():
            R = np.array([tb(hong, ten, "trúng", f) for f in BO])
            print(f"  {ten:12s} trúng", " ".join(f"{f:.0%}: {r.mean():.1f}±{r.std(ddof=1):.1f}" for f, r in zip(BO, R)),
                  "| acc", " ".join(f"{f:.0%}: {tb(hong, ten, 'acc', f).mean():.1f}±{tb(hong, ten, 'acc', f).std(ddof=1):.1f}" for f in (0, 0.2, 0.5)))
            ax.errorbar([100 * f for f in BO], R.mean(1), R.std(1, ddof=1), color=mau, marker=dau, ls=net, lw=2, ms=7, capsize=3, label=ten)
        ax.set(xlabel="phần trăm tập train đã xem, từ giá trị thấp", ylabel="mẫu hỏng tìm được (%)", ylim=(-3, 105))
        ax.set_title(f"{chu}. Tìm {hong} (20% tập train)", loc="left", fontweight="bold", fontsize=11)
    axes[1, 0].legend(frameon=False, loc="lower right")
    print("\nTrọng số c, trúng ở 20%:", {c: round(float(tb("c", c).mean()), 1) for c in (0, 0.5, 1, 2, 5)})
    print("Trừ trung vị gradient của từng nhãn, trúng ở 20%:", round(float(tb("trung vị", 0).mean()), 1))
    print("Sinkhorn, Spearman với OT chính xác và trúng ở 20%:", {e: (round(float(tb("eps", e).mean()), 3), round(float(tb("eps trúng", e).mean()), 1)) for e in (0.01, 0.1, 1.0)})
    for ax in axes.flat:
        ax.grid(color="#e6e6e6")
        ax.set_axisbelow(True)
        ax.spines[["top", "right"]].set_visible(False)
    fig.savefig(HINH, dpi=150)


if __name__ == "__main__":
    main()

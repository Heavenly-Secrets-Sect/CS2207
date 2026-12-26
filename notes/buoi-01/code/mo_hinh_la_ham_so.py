"""Ví dụ tính tay và hình note 20: mô hình AI nhìn như hàm số.

Chạy: uv run --no-project --with scikit-learn --with matplotlib python mo_hinh_la_ham_so.py   (dưới 1 phút)
"""
import warnings
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.neighbors import KNeighborsRegressor
from sklearn.neural_network import MLPRegressor
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures, StandardScaler
from sklearn.tree import DecisionTreeRegressor

warnings.filterwarnings("ignore")
HINH = Path(__file__).resolve().parents[1] / "figures" / "20-mo-hinh-la-ham-so.png"
relu = lambda z: np.maximum(z, 0)


def xor(x1, x2):
    """Mạng 2 nơ-ron ẩn, trọng số chọn tay."""
    return relu(x1 + x2) - 2 * relu(x1 + x2 - 1)


def vi_du():
    print("XOR:", {(a, b): int(xor(a, b)) for a in (0, 1) for b in (0, 1)})
    for eta in (0.1, 0.4, 0.5):
        w, duong = 0.0, [0.0]
        for _ in range(4):
            w -= eta * 5 * (w - 2)  # L(w) = 2,5 (w - 2)^2 với dữ liệu (1, 2), (2, 4)
            duong.append(round(w, 4))
        print("hạ gradient, bước", eta, duong)
    z = np.array([2, 1, 0.0])
    for T in (1, 0.5, 2):
        p = np.exp(z / T) / np.exp(z / T).sum()
        print("softmax, nhiệt độ", T, p.round(3))
    print("tham số mạng 784-128-10:", (784 + 1) * 128 + (128 + 1) * 10)


def main():
    vi_du()
    that = lambda x: np.sin(1.5 * x)
    rng = np.random.default_rng(1)
    x = np.sort(rng.uniform(-3, 3, 40))
    y = that(x) + rng.normal(0, 0.15, 40)
    mlp = lambda s: make_pipeline(StandardScaler(), MLPRegressor(hidden_layer_sizes=(30, 30), solver="lbfgs", alpha=0.01, max_iter=5000, random_state=s))
    ho = {
        "tuyến tính": (LinearRegression(), "#222222", "--"),
        "đa thức bậc 7": (make_pipeline(PolynomialFeatures(7), StandardScaler(), LinearRegression()), "#7a4fc9", "-."),
        "cây (sâu 4)": (DecisionTreeRegressor(max_depth=4, random_state=0), "#d1352b", "-"),
        "k-NN (k = 3)": (KNeighborsRegressor(3), "#8a8a8a", "-"),
        "mạng ReLU 30-30": (mlp(0), "#257de0", "-"),
    }
    fig = plt.figure(figsize=(14, 10.5), constrained_layout=True)
    ax = fig.add_subplot(2, 2, 1)
    luoi = np.linspace(-3, 4.5, 1500)
    trong, ngoai = luoi <= 3, luoi > 3
    ax.axvspan(3, 4.5, color="#f3f3f3")
    ax.text(3.75, 2.2, "ngoài vùng\ndữ liệu", ha="center", va="top", color="#555")
    ax.plot(luoi, that(luoi), color="#2c9c6a", lw=5, alpha=0.35, label="hàm thật")
    for t, (m, mau, net) in ho.items():
        f = m.fit(x[:, None], y).predict(luoi[:, None])
        sai = lambda v: np.sqrt(((f[v] - that(luoi[v])) ** 2).mean())
        print(f"{t:18s} RMSE trong vùng {sai(trong):.2f}, ngoài vùng {sai(ngoai):.2f}")
        ax.plot(luoi, f, color=mau, ls=net, lw=1.8, label=t)
    ax.scatter(x, y, s=26, color="#f47230", edgecolor="white", zorder=5, label="dữ liệu")
    ax.set(xlabel="x", ylabel="f(x)", ylim=(-2.3, 2.3))
    ax.set_title("A. Cùng dữ liệu, năm họ hàm khác nhau", loc="left", fontweight="bold", fontsize=11)
    ax.legend(frameon=False, fontsize=8.5, loc="lower left", ncol=2)

    ax = fig.add_subplot(2, 2, 2)
    u = np.linspace(-0.5, 2.5, 400)
    ax.plot(u, relu(u), color="#257de0", ls="--", lw=1.8, label="ReLU(s)")
    ax.plot(u, -2 * relu(u - 1), color="#f47230", ls="-.", lw=1.8, label="−2·ReLU(s − 1)")
    ax.plot(u, relu(u) - 2 * relu(u - 1), color="#222", lw=3, label="tổng: mạng XOR")
    ax.scatter([0, 1, 2], [0, 1, 0], s=70, color="#d1352b", zorder=5)
    for s, v, t, lech, can in ((0, 0, "(0, 0)", (0, -20), "center"), (1, 1, "(0, 1), (1, 0)", (-8, 12), "right"), (2, 0, "(1, 1)", (8, 10), "left")):
        ax.annotate(t, (s, v), xytext=lech, textcoords="offset points", ha=can)
    ax.set(xlabel="s = x₁ + x₂", ylabel="giá trị", ylim=(-3.1, 2.6))
    ax.set_title("B. Cộng các hàm gấp khúc để có hình mới", loc="left", fontweight="bold", fontsize=11)
    ax.legend(frameon=False, loc="lower left")

    ax = fig.add_subplot(2, 2, 3, projection="3d", computed_zorder=False)
    a = np.linspace(-0.3, 1.3, 80)
    P, Q = np.meshgrid(a, a)
    ax.plot_surface(P, Q, xor(P, Q), cmap="viridis", alpha=0.85, linewidth=0)
    for p in (0, 1):
        for q in (0, 1):
            ax.scatter(p, q, xor(p, q) + 0.03, s=70, color="#d1352b", depthshade=False, zorder=5)
            ax.text(p, q, xor(p, q) + 0.16, f"({p}, {q}) → {int(xor(p, q))}", fontsize=10, ha="center", zorder=6)
    ax.set(xlabel="x₁", ylabel="x₂", zlabel="f(x₁, x₂)", xticks=(0, 0.5, 1), yticks=(0, 0.5, 1), zticks=(-0.5, 0, 0.5, 1))
    ax.view_init(32, -70)
    ax.set_title("C. Mô hình là một mặt: mạng XOR", loc="left", fontweight="bold", fontsize=11)

    ax = fig.add_subplot(2, 2, 4, projection="3d", computed_zorder=False)
    X, Y = np.array([1, 2, 3, 4, 5.0]), np.array([2, 4, 5, 4, 5.0])  # dữ liệu của note 18, mục 18.7
    L = lambda b, a: ((a + b * X - Y) ** 2).mean()
    w, d = np.array([-0.6, 0.0]), []  # (hệ số góc, hệ số chặn)
    for _ in range(3000):
        d.append((*w, L(*w)))
        e = w[1] + w[0] * X - Y
        w = w - 0.05 * np.array([2 * (e * X).mean(), 2 * e.mean()])
    print("hạ gradient tới", w.round(3), "loss", round(L(*w), 3), "; công thức: 0,6 và 2,2, loss 0,48")
    B, C = np.meshgrid(np.linspace(-0.8, 2, 60), np.linspace(-1.5, 5, 60))
    ax.plot_surface(B, C, np.vectorize(L)(B, C), cmap="viridis", alpha=0.55, linewidth=0)
    d = np.array(d)
    ax.plot(*d.T, color="#d1352b", lw=2.5, zorder=10)
    ax.scatter(*d[0], color="#f47230", s=60, depthshade=False, zorder=11, label="bắt đầu")
    ax.scatter(*d[-1], color="#d1352b", s=140, marker="*", depthshade=False, zorder=11, label="thấp nhất (0,6; 2,2)")
    ax.set(xlabel="hệ số góc b", ylabel="hệ số chặn a", zlabel="mất mát L(a, b)", xticks=(0, 1, 2), yticks=(0, 2, 4), zticks=(0, 20, 40, 60))
    ax.view_init(38, -50)
    ax.set_title("D. Mất mát là hàm của tham số", loc="left", fontweight="bold", fontsize=11)
    ax.legend(frameon=False, loc="upper right")
    for ax in fig.axes[:2]:
        ax.grid(color="#e6e6e6")
        ax.set_axisbelow(True)
        ax.spines[["top", "right"]].set_visible(False)
    fig.savefig(HINH, dpi=130)


if __name__ == "__main__":
    main()

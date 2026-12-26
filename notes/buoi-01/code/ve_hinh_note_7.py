"""Vẽ các hình của note 7 vào notes/buoi-01/figures/.

Chạy: uv run --no-project --with matplotlib --with pandas --with scikit-learn \
          python ve_hinh_note_7.py [data.csv]
data.csv là file Online Retail (cách tải: xem online_retail.py). Thiếu file thì bỏ qua hình RFM.
"""
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap
from scipy import stats
from sklearn.cluster import KMeans
from sklearn.datasets import load_breast_cancer
from sklearn.preprocessing import PowerTransformer, StandardScaler

OUT = Path(__file__).resolve().parents[1] / "figures"
BLUE, ORANGE, AQUA, INK, MUTED = "#257de0", "#f47230", "#00b894", "#191919", "#666666"
SEQ = LinearSegmentedColormap.from_list("seq", ["#f3f8fe", "#8dbdf0", BLUE, "#0d3f7a"])
plt.rcParams.update({
    "savefig.dpi": 150, "font.family": "DejaVu Sans", "axes.titlelocation": "left",
    "axes.titleweight": "bold", "axes.titlesize": 11.5, "axes.labelcolor": MUTED,
    "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True,
    "grid.color": "#e6e6e6", "axes.axisbelow": True, "xtick.color": MUTED, "ytick.color": MUTED,
    "legend.frameon": False, "figure.constrained_layout.use": True,
})


def save(fig, name):
    OUT.mkdir(exist_ok=True)
    fig.savefig(OUT / f"07-{name}.png")
    plt.close(fig)
    print(name)


def quy_tac_68():
    x = np.linspace(-4, 4, 800)
    fig, ax = plt.subplots(figsize=(9, 4.4))
    for k, c in ((3, "#d6e7fb"), (2, "#8dbdf0"), (1, BLUE)):
        m = abs(x) <= k
        ax.fill_between(x[m], 0, stats.norm.pdf(x[m]), color=c, lw=0)
    ax.plot(x, stats.norm.pdf(x), color=INK, lw=1.8)
    for k, y, t in ((1, 0.425, "68,3%"), (2, 0.475, "95,4%"), (3, 0.525, "99,7%")):
        ax.annotate("", (k, y), (-k, y), arrowprops=dict(arrowstyle="<->", color=INK))
        ax.text(0, y + 0.006, t, ha="center", color=INK, fontweight="bold")
        ax.plot([-k, -k], [0, y], [k, k], [0, y], color="#9a9a9a", lw=0.8, ls=":")
    ax.set(xticks=range(-4, 5), ylim=(0, 0.57), ylabel="mật độ", title="Phân phối chuẩn: phần lớn dữ liệu nằm gần trung bình")
    ax.set_xticklabels([f"μ{k:+d}σ".replace("-", "−") if k else "μ" for k in range(-4, 5)])
    save(fig, "quy-tac-68-95-99")


def clt():
    r = np.random.default_rng(0)
    fig, axes = plt.subplots(1, 4, figsize=(13, 3.5))
    for ax, n in zip(axes, (1, 5, 30, 200)):
        m = (r.exponential(1, (20000, n)).mean(1) - 1) * np.sqrt(n)
        ax.hist(m, bins=np.linspace(-3.5, 4.5, 60), density=True, color=BLUE)
        t = np.linspace(-3.5, 4.5, 300)
        ax.plot(t, stats.norm.pdf(t), color=ORANGE, lw=2.2, label="N(0, 1)")
        ax.set(title=f"n = {n}", xlabel="trung bình mẫu (chuẩn hóa)")
    axes[0].set_ylabel("mật độ")
    axes[0].legend(loc="upper right")
    fig.suptitle("Mô phỏng: dữ liệu gốc theo phân phối mũ, nhưng trung bình mẫu tiến dần về phân phối chuẩn", x=0.01, ha="left", color=MUTED)
    save(fig, "gioi-han-trung-tam")


def so_sanh():
    d = load_breast_cancer()
    x = d.data[:, list(d.feature_names).index("area error")]
    bc = PowerTransformer(method="box-cox").fit_transform(x[:, None])[:, 0]
    cases = [("Gốc", x), ("Z-score", (x - x.mean()) / x.std()), ("Căn bậc hai", x**0.5), ("Log", np.log(x)), ("Box-Cox", bc)]
    fig, axes = plt.subplots(2, 5, figsize=(15, 6))
    for (t, v), a, q in zip(cases, *axes):
        c = BLUE if t in ("Gốc", "Z-score") else ORANGE
        a.hist(v, bins=35, color=c, edgecolor="white", lw=0.5)
        a.set_title(f"{t}: độ lệch {stats.skew(v):.2f}".replace(".", ","))
        z = np.sort((v - v.mean()) / v.std())
        p = stats.norm.ppf((np.arange(1, len(z) + 1) - 0.5) / len(z))
        q.plot(p, z, "o", ms=3.5, color=c)
        q.plot([-3, 3], [-3, 3], color=INK, lw=1.3, ls="--")
        q.set(xlabel="phân vị chuẩn", ylim=(-3.5, 13) if c == BLUE else (-3.5, 8))
    axes[0, 0].set_ylabel("số mẫu")
    axes[1, 0].set_ylabel("Q–Q plot: phân vị mẫu")
    fig.suptitle("Dữ liệu thật: area error, 569 mẫu. Xanh: hình dạng không đổi. Cam: hình dạng thay đổi", x=0.01, ha="left", color=MUTED)
    save(fig, "so-sanh-bien-doi")


def gauss_3d():
    g = np.linspace(-3, 3, 140)
    X, Y = np.meshgrid(g, g)
    fig = plt.figure(figsize=(13, 4.9))
    for k, r in enumerate((0, 0.6, 0.9), 1):
        Z = np.exp(-(X**2 - 2 * r * X * Y + Y**2) / (2 * (1 - r * r))) / (2 * np.pi * np.sqrt(1 - r * r))
        ax = fig.add_subplot(1, 3, k, projection="3d")
        ax.plot_surface(X, Y, Z, cmap=SEQ, lw=0, rcount=80, ccount=80)
        ax.contour(X, Y, Z, levels=6, zdir="z", offset=-0.4, cmap=SEQ, linewidths=1.2)
        ax.set(xlabel="z-score của A", ylabel="z-score của B", zlim=(-0.4, 0.37), zticks=[0, 0.1, 0.2, 0.3])
        ax.set_title(f"tương quan {r}".replace(".", ","), loc="center", y=0.95)
        ax.locator_params(axis="x", nbins=4)
        ax.locator_params(axis="y", nbins=4)
        ax.view_init(26, -60)
        ax.set_box_aspect(None, zoom=0.86)
    save(fig, "gauss-2-chieu-3d")


def rfm_3d(path):
    import pandas as pd

    df = pd.read_csv(path, dtype={"InvoiceNo": str, "StockCode": str})
    assert len(df) == 541_909, f"file thiếu dòng: {len(df)}"
    df["InvoiceDate"] = pd.to_datetime(df.InvoiceDate)
    df = df.drop_duplicates()
    df = df[~df.InvoiceNo.str.upper().str.startswith("C") & (df.Quantity > 0) & (df.UnitPrice > 0)].dropna(subset=["CustomerID"])
    df["tien"] = df.Quantity * df.UnitPrice
    ref = df.InvoiceDate.max() + pd.Timedelta(days=1)
    rfm = df.groupby("CustomerID").agg(R=("InvoiceDate", lambda s: (ref - s.max()).days), F=("InvoiceNo", "nunique"), M=("tien", "sum"))
    fig = plt.figure(figsize=(13, 5.8))
    for k, (v, t, pre) in enumerate(((rfm, "Không log", ""), (np.log1p(rfm), "Có log", "log ")), 1):
        lab = KMeans(2, n_init=10, random_state=42).fit_predict(StandardScaler().fit_transform(v))
        if v.M[lab == 0].mean() > v.M[lab == 1].mean():
            lab = 1 - lab
        ax = fig.add_subplot(1, 2, k, projection="3d")
        for j, c, m, s in ((0, BLUE, "o", 7), (1, ORANGE, "^", 26 if k == 1 else 9)):
            p = v[lab == j]
            ax.scatter(p.R, p.F, p.M / (1000 if k == 1 else 1), s=s, color=c, marker=m, alpha=0.9 if len(p) < 100 else 0.5, lw=0, depthshade=False, label=f"cụm {j + 1}: {len(p)} khách")
        ax.set(xlabel=f"{pre}R (ngày)", ylabel=f"{pre}F (hóa đơn)")
        ax.set_zlabel("M (nghìn £)" if k == 1 else "log M")
        ax.set_title(t, loc="center", y=0.99)
        ax.legend(loc="upper left", markerscale=2 if k == 2 else 1.2)
        ax.view_init(20, -52)
        ax.set_box_aspect(None, zoom=0.84)
    fig.suptitle("Dữ liệu thật: 4.338 khách Online Retail, k-means k = 2 trên z-score", x=0.01, ha="left", color=MUTED)
    save(fig, "rfm-3d")


if __name__ == "__main__":
    quy_tac_68()
    clt()
    so_sanh()
    gauss_3d()
    if len(sys.argv) > 1:
        rfm_3d(sys.argv[1])

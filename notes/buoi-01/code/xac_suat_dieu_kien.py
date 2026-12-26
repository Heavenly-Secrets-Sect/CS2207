"""Số liệu và hình note 19: xác suất không điều kiện và có điều kiện (mọi số liệu đều tự đặt).

Chạy: uv run --no-project --with numpy --with matplotlib python xac_suat_dieu_kien.py
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HINH = Path(__file__).resolve().parents[1] / "figures" / "19-xac-suat-dieu-kien.png"
XANH, CAM, NHAT = "#257de0", "#f47230", "#d9d9d9"


def hau_nghiem(nen, bat, nham):
    """P(gian lận | báo động) theo Bayes."""
    return nen * bat / (nen * bat + (1 - nen) * nham)


def main():
    # 1. Bảng 1.000 khách: (có ưu đãi, không ưu đãi) x (mua, không mua)
    n = np.array([[120, 280], [60, 540]])
    print("P(mua)", n[:, 0].sum() / n.sum(), "P(ưu đãi)", n[0].sum() / n.sum(), "P(cả hai)", n[0, 0] / n.sum())
    print("P(mua | ưu đãi)", n[0, 0] / n[0].sum(), "P(mua | không)", n[1, 0] / n[1].sum(), "P(ưu đãi | mua)", round(n[0, 0] / n[:, 0].sum(), 3), "lift", round(n[0, 0] * n.sum() / n[0].sum() / n[:, 0].sum(), 3))
    # 2. Bayes
    p1 = hau_nghiem(0.01, 0.9, 0.05)
    print("P(gian lận | báo)", round(p1, 3), "báo lần hai, độc lập khi biết lớp", round(hau_nghiem(p1, 0.9, 0.05), 3), "nền 10%:", round(hau_nghiem(0.1, 0.9, 0.05), 3))
    # 3. Độc lập có điều kiện nhưng phụ thuộc khi bỏ điều kiện
    nong, kem, duoi = np.array([0.5, 0.5]), np.array([0.8, 0.2]), np.array([0.2, 0.02])
    chung = (nong * kem * duoi).sum()
    print("P(kem, đuối)", round(chung, 4), "tích", round((nong @ kem) * (nong @ duoi), 4), "P(đuối)", round(nong @ duoi, 3), "P(đuối | kem)", round(chung / (nong @ kem), 3))
    # 4. Hai nguyên nhân độc lập, thành phụ thuộc khi biết kết quả
    print("P(A | báo)", round(0.1 / (1 - 0.9**2), 3), "P(A | báo, B)", 0.1)
    # Mô phỏng kiểm tra mục 2 và 4
    rng = np.random.default_rng(0)
    N = 2_000_000
    g = rng.random(N) < 0.01
    bao = rng.random(N) < np.where(g, 0.9, 0.05)
    bao2 = rng.random(N) < np.where(g, 0.9, 0.05)
    a, b = rng.random(N) < 0.1, rng.random(N) < 0.1
    print("mô phỏng:", round(g[bao].mean(), 3), round(g[bao & bao2].mean(), 3), round(a[a | b].mean(), 3), round(a[(a | b) & b].mean(), 3))

    fig, axes = plt.subplots(1, 3, figsize=(15, 4.8), constrained_layout=True)
    ax = axes[0]
    x = 0
    for hang, ten in zip(n, ("có ưu đãi", "không ưu đãi")):
        rong, mua = hang.sum() / n.sum(), hang[0] / hang.sum()
        ax.bar(x, mua, rong - 0.008, align="edge", color=CAM)
        ax.bar(x, 1 - mua, rong - 0.008, bottom=mua, align="edge", color=NHAT)
        ax.text(x + rong / 2, mua / 2, f"mua: {mua:.0%}", ha="center", va="center", fontweight="bold")
        ax.text(x + rong / 2, 0.65, f"{ten}\n{rong:.0%} số khách", ha="center", va="center")
        x += rong
    ax.axhline(0.18, color="#222", ls="--", lw=1.5)
    ax.text(0.99, 0.195, "P(mua) = 18%", ha="right", va="bottom")
    ax.set(xlabel="tỷ lệ số khách", ylabel="tỷ lệ trong từng nhóm", xlim=(0, 1), ylim=(0, 1))
    ax.set_title("A. Có điều kiện: chỉ nhìn trong một cột", loc="left", fontweight="bold", fontsize=11)

    ax = axes[1]
    gl, bt = 90, 495
    ax.bar(["thật sự\ngian lận", "bình thường\n(báo nhầm)"], [gl, bt], color=[CAM, XANH], width=0.55)
    for i, v in enumerate((gl, bt)):
        ax.text(i, v + 8, f"{v} ca", ha="center", fontweight="bold")
    ax.set(ylabel="số ca báo động trong 10.000 giao dịch", ylim=(0, 570))
    ax.set_title("B. Trong 585 báo động, chỉ 15% là thật", loc="left", fontweight="bold", fontsize=11)

    ax = axes[2]
    nen = np.logspace(-4, -0.3, 200)
    for nham, mau, net in ((0.01, CAM, "--"), (0.05, XANH, "-")):
        ax.semilogx(100 * nen, 100 * hau_nghiem(nen, 0.9, nham), color=mau, ls=net, lw=2, label=f"báo nhầm {nham:.0%}")
    ax.plot(1, 100 * p1, "o", ms=9, color=XANH)
    ax.annotate("nền 1% → 15%", (1, 100 * p1), xytext=(10, -14), textcoords="offset points")
    ax.set_xticks([0.01, 0.1, 1, 10, 50], ["0,01", "0,1", "1", "10", "50"])
    ax.set(xlabel="tỷ lệ nền P(gian lận), %, thang log", ylabel="P(gian lận | báo động), %", ylim=(0, 100))
    ax.set_title("C. Cùng mô hình, tỷ lệ nền quyết định", loc="left", fontweight="bold", fontsize=11)
    ax.legend(frameon=False, loc="upper left")
    for ax in axes:
        ax.grid(axis="y", color="#e6e6e6")
        ax.set_axisbelow(True)
        ax.spines[["top", "right"]].set_visible(False)
    fig.savefig(HINH, dpi=140)


if __name__ == "__main__":
    main()

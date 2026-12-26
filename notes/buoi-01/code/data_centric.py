"""Thí nghiệm note 9: giữ nguyên mô hình, sửa nhãn theo ngân sách. Sửa mẫu nào trước?

Chạy: uv run --no-project --with scikit-learn --with matplotlib python data_centric.py   (dưới 1 phút)

Dữ liệu: chữ số viết tay 8x8 có sẵn trong scikit-learn. Nhãn train bị làm sai có chủ đích,
tập test giữ nhãn gốc. "Sửa" nghĩa là trả lại nhãn gốc, giả định người gán lại luôn đúng.
"""
import warnings
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from sklearn.datasets import load_digits
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_predict, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

# scikit-learn 1.10 đổi C thành alpha = 1/C; giữ C để chạy được cả bản cũ.
warnings.filterwarnings("ignore", message="'C' was deprecated", category=FutureWarning)

HINH = Path(__file__).resolve().parents[1] / "figures" / "09-ngan-sach-sua-nhan.png"
NGAN_SACH, SO_LAN = (0, 0.05, 0.1, 0.2, 0.3), 5
CAP = {4: 9, 9: 4, 3: 8, 8: 3, 1: 7, 7: 1}
KIEU = {"ngẫu nhiên": "Sai ngẫu nhiên: 20% nhãn, sang lớp bất kỳ", "có quy luật": "Sai có quy luật: 30% nhãn của 4↔9, 3↔8, 1↔7"}


def logistic(C=1.0):
    return make_pipeline(StandardScaler(), LogisticRegression(C=C, max_iter=2000))


def lam_sai(a, kieu, rng):
    n = a.copy()
    if kieu == "ngẫu nhiên":
        i = rng.random(len(a)) < 0.2
        n[i] = (a[i] + rng.integers(1, 10, i.sum())) % 10
    else:
        i = (rng.random(len(a)) < 0.3) & np.isin(a, list(CAP))
        n[i] = [CAP[v] for v in a[i]]
    return n


def mot_lan(X, y, kieu, seed):
    A, B, a, b = train_test_split(X, y, test_size=0.4, stratify=y, random_state=seed)
    rng = np.random.default_rng(seed)
    n = lam_sai(a, kieu, rng)
    # Xác suất mô hình gán cho nhãn đang có, tính bằng dự đoán chéo. Càng thấp càng đáng ngờ.
    p = cross_val_predict(logistic(0.01), A, n, cv=5, method="predict_proba")[np.arange(len(n)), n]
    diem = lambda nhan: (logistic().fit(A, nhan).predict(B) == b).mean() * 100
    kq = {}
    for ten, thu_tu in (("ngẫu nhiên", rng.permutation(len(n))), ("nghi ngờ nhất trước", np.argsort(p))):
        for f in NGAN_SACH:
            chon = thu_tu[: int(f * len(n))]
            z = n.copy()
            z[chon] = a[chon]
            kq[ten, f] = diem(z), 100 * (n[chon] != a[chon]).sum() / (n != a).sum()
    return kq, diem(a), 100 * (n != a).mean()


def main():
    X, y = load_digits(return_X_y=True)
    fig, axes = plt.subplots(1, 2, figsize=(12.5, 4.7), sharey=True, constrained_layout=True)
    for ax, (kieu, tieu_de) in zip(axes, KIEU.items()):
        kq = [mot_lan(X, y, kieu, s) for s in range(SO_LAN)]
        tran = np.mean([k[1] for k in kq])
        print(f"\nNhãn sai {kieu}: {np.mean([k[2] for k in kq]):.1f}% tập train; sửa hết được {tran:.1f}")
        for ten, mau, dau, net in (("ngẫu nhiên", "#8a8a8a", "o", "--"), ("nghi ngờ nhất trước", "#f47230", "^", "-")):
            R = np.array([[k[0][ten, f] for f in NGAN_SACH] for k in kq])
            tb, sd = R.mean(0), R.std(0, ddof=1)
            for f, t, s in zip(NGAN_SACH, tb, sd):
                print(f"  {ten:20s} sửa {f:4.0%}: {t[0]:.1f} ± {s[0]:.1f}, trúng {t[1]:.0f}% nhãn sai")
            ax.errorbar([100 * f for f in NGAN_SACH], tb[:, 0], sd[:, 0], color=mau, marker=dau, ls=net, lw=2, ms=8, capsize=3, label=f"sửa mẫu {ten}")
        ax.axhline(tran, color="#257de0", lw=1.4, ls=":", label="sửa hết mọi nhãn")
        ax.set_title(tieu_de, loc="left", fontweight="bold", fontsize=11)
        ax.set_xlabel("ngân sách: phần trăm tập train được xem lại")
        ax.grid(color="#e6e6e6")
        ax.spines[["top", "right"]].set_visible(False)
    axes[0].set_ylabel("độ chính xác trên test (%)")
    axes[0].legend(frameon=False, loc="upper left", bbox_to_anchor=(0, 0.88))
    fig.savefig(HINH, dpi=150)


if __name__ == "__main__":
    main()

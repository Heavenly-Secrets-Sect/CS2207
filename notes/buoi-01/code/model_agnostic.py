"""Thí nghiệm note 12: các cách giải thích chỉ cần gọi predict, tự cài bằng NumPy.

Chạy: uv run --no-project --with scikit-learn --with matplotlib python model_agnostic.py   (dưới 1 phút)

Phần A: diabetes có sẵn trong scikit-learn. Phần B và C: dữ liệu mô phỏng để biết trước đáp án.
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from sklearn.datasets import load_diabetes
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVR
from sklearn.tree import DecisionTreeRegressor

HINH = Path(__file__).resolve().parents[1] / "figures" / "12-model-agnostic.png"
CAM, XANH, NGOC, XAM, MUC = "#f47230", "#257de0", "#00b894", "#8a8a8a", "#191919"


def mse(f, X, y):
    return ((f(X) - y) ** 2).mean()


def hoan_vi(f, X, y, rng, lap=30):
    """Permutation importance: xáo một cột thì sai số tăng bao nhiêu. Trả về trung bình và độ lệch chuẩn."""
    goc, kq = mse(f, X, y), np.zeros((lap, X.shape[1]))
    for r in range(lap):
        for j in range(X.shape[1]):
            Z = X.copy()
            Z[:, j] = rng.permutation(Z[:, j])
            kq[r, j] = mse(f, Z, y) - goc
    return kq.mean(0), kq.std(0, ddof=1)


def ice(f, X, j, luoi):
    """Mỗi hàng: dự đoán của một mẫu khi cột j lần lượt nhận các giá trị trên lưới. Trung bình các hàng là PDP."""
    ra = []
    for g in luoi:
        Z = X.copy()
        Z[:, j] = g
        ra.append(f(Z))
    return np.array(ra).T


def ale(f, X, j, so_khoang=20):
    """Cộng dồn thay đổi cục bộ: trong mỗi khoảng chỉ dùng các mẫu thật nằm trong khoảng đó."""
    moc = np.unique(np.quantile(X[:, j], np.linspace(0, 1, so_khoang + 1)))
    o = np.clip(np.searchsorted(moc, X[:, j], side="left") - 1, 0, len(moc) - 2)
    thap, cao = X.copy(), X.copy()
    thap[:, j], cao[:, j] = moc[o], moc[o + 1]
    d = f(cao) - f(thap)
    dem = np.bincount(o, minlength=len(moc) - 1)
    a = np.r_[0, np.cumsum(np.bincount(o, d, len(moc) - 1) / np.maximum(dem, 1))]
    return moc, a - (dem * (a[1:] + a[:-1]) / 2).sum() / dem.sum()


def lime(f, x, X, rong, rng, m=2000):
    """Hồi quy tuyến tính có trọng số quanh x, hệ số tính theo một độ lệch chuẩn của mỗi cột."""
    U = rng.normal(size=(m, len(x)))
    w = np.exp(-(U**2).sum(1) / rong**2)
    return LinearRegression().fit(U, f(x + U * X.std(0)), sample_weight=w).coef_


def main():
    rng = np.random.default_rng(0)
    fig, ax = plt.subplots(1, 3, figsize=(14.5, 4.8), constrained_layout=True)

    print("A. Cùng một hàm hoan_vi cho ba mô hình (diabetes)")
    d = load_diabetes(scaled=False)
    ten = d.feature_names
    A, B, a, b = train_test_split(d.data, d.target, test_size=0.25, random_state=0)
    gb = GradientBoostingRegressor(n_estimators=100, max_depth=3, learning_rate=0.05, subsample=0.8, max_features=0.5, random_state=0)
    ds = {"tuyến tính": LinearRegression(), "boosting": gb, "SVM RBF": make_pipeline(StandardScaler(), SVR(C=50))}
    for k, ((t, m), mau, dau) in enumerate(zip(ds.items(), (XANH, CAM, NGOC), "o^s")):
        m.fit(A, a)
        tb, sd = hoan_vi(m.predict, B, b, rng)
        print(f"  {t:10s} R2 {m.score(B, b):.2f}, MSE {mse(m.predict, B, b):.0f};", {ten[j]: f"{tb[j]:.0f}±{sd[j]:.0f}" for j in np.argsort(-tb)[:5]})
        if k == 0:
            o = np.argsort(tb)
        ax[0].errorbar(tb[o], np.arange(10) + (k - 1) * 0.22, xerr=sd[o], fmt=dau, color=mau, ms=6, lw=1.4, label=t)
    ax[0].axvline(0, color=XAM, lw=1)
    ax[0].set_yticks(range(10), [ten[j] for j in o])
    ax[0].set_title("A. Hoán vị: một cách đo, ba mô hình", loc="left", fontweight="bold", fontsize=11)
    ax[0].set_xlabel("MSE trên test tăng thêm khi xáo cột")
    ax[0].legend(frameon=False, loc="lower right")

    cay = DecisionTreeRegressor(max_depth=3, random_state=0).fit(A, ds["boosting"].predict(A))
    f = ds["boosting"].predict
    print(f"  Cây thay thế sâu 3: giống boosting R2 {1 - mse(cay.predict, B, f(B)) / f(B).var():.2f}, đúng với nhãn R2 {cay.score(B, b):.2f}")
    for rong in (0.5, 2, 10):
        C = np.array([lime(f, B[0], A, rong, np.random.default_rng(s)) for s in range(10)])
        tb, sd = C.mean(0), C.std(0, ddof=1)
        print(f"  LIME độ rộng {rong}:", {ten[j]: f"{tb[j]:.1f}±{sd[j]:.1f}" for j in np.argsort(-np.abs(tb))[:4]})

    print("B. y = x1 nếu x2 > 0, ngược lại y = -x1")
    X = rng.uniform(-1, 1, (2000, 2))
    m = GradientBoostingRegressor(max_depth=4, random_state=0).fit(X, X[:, 0] * np.sign(X[:, 1]) + rng.normal(0, 0.05, 2000))
    luoi = np.linspace(*np.quantile(X[:, 0], [0.025, 0.975]), 41)  # tránh mép, nơi mô hình gần như không có dữ liệu
    I = ice(m.predict, X[:60], 0, luoi)
    P = ice(m.predict, X, 0, luoi).mean(0)
    print(f"  PDP dao động {np.ptp(P):.2f}; mỗi đường ICE dao động trung vị {np.median(np.ptp(I, axis=1)):.2f}")
    for r, x2 in zip(I, X[:60, 1]):
        ax[1].plot(luoi, r, color=XANH if x2 > 0 else CAM, lw=0.7, alpha=0.6)
    ax[1].plot(luoi, P, color=MUC, lw=3)
    for c, l, w in ((XANH, "ICE, x2 > 0", 1.5), (CAM, "ICE, x2 < 0", 1.5), (MUC, "PDP (trung bình)", 3)):
        ax[1].plot([], [], color=c, lw=w, label=l)
    ax[1].set_ylim(-1.2, 1.75)
    ax[1].legend(frameon=False, loc="upper center", ncol=2, fontsize=9)
    ax[1].set_title("B. PDP phẳng vì hai nửa triệt tiêu", loc="left", fontweight="bold", fontsize=11)
    ax[1].set(xlabel="x1", ylabel="dự đoán")

    print("C. y = x1 + x2^2, x1 và x2 gần bằng nhau")
    z = rng.random(2000)
    X = np.c_[z + rng.normal(0, 0.05, 2000), z + rng.normal(0, 0.05, 2000)]
    m = GradientBoostingRegressor(n_estimators=300, max_depth=5, random_state=0).fit(X, X[:, 0] + X[:, 1] ** 2 + rng.normal(0, 0.05, 2000))
    print(f"  tương quan {np.corrcoef(X.T)[0, 1]:.2f}")
    luoi = np.linspace(*np.quantile(X[:, 0], [0.01, 0.99]), 41)
    P = ice(m.predict, X, 0, luoi).mean(0)
    moc, E = ale(m.predict, X, 0)
    trong = (moc >= luoi[0]) & (moc <= luoi[-1])
    dung = lambda g: g - X[:, 0].mean()
    P = P - ice(m.predict, X, 0, luoi).mean()
    print(f"  độ dốc: đúng 1.00, PDP {np.polyfit(luoi, P, 1)[0]:.2f}, ALE {np.polyfit(moc[trong], E[trong], 1)[0]:.2f}")
    print(f"  sai số lớn nhất: PDP {np.abs(P - dung(luoi) + (dung(luoi) - P).mean()).max():.2f}, ALE {np.abs(E - dung(moc))[trong].max():.2f}")
    ax[2].plot(luoi, dung(luoi), color=XAM, ls="--", lw=2, label="đúng: độ dốc 1")
    ax[2].plot(luoi, P, color=CAM, lw=2, label="PDP")
    ax[2].plot(moc[trong], E[trong], color=XANH, lw=2, marker="o", ms=4, label="ALE")
    ax[2].legend(frameon=False)
    ax[2].set_title("C. Đặc trưng tương quan: PDP lệch, ALE sát hơn", loc="left", fontweight="bold", fontsize=11)
    ax[2].set(xlabel="x1", ylabel="ảnh hưởng của x1 (đã căn giữa)")
    for x in ax:
        x.grid(color="#e6e6e6")
        x.set_axisbelow(True)
        x.spines[["top", "right"]].set_visible(False)
    fig.savefig(HINH, dpi=150)


if __name__ == "__main__":
    main()

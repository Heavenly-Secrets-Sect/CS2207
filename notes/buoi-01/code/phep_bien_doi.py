"""Số liệu mục 7.6 của note 7: tác động của từng phép biến đổi.

Chạy: uv run --no-project --with scikit-learn python phep_bien_doi.py
Dữ liệu: cột "area error" của bộ breast cancer có sẵn trong scikit-learn.
"""
import numpy as np
from scipy import stats
from sklearn.datasets import load_breast_cancer
from sklearn.preprocessing import PowerTransformer, QuantileTransformer

data = load_breast_cancer()
x = data.data[:, list(data.feature_names).index("area error")]
col = x.reshape(-1, 1)

box_cox = PowerTransformer(method="box-cox").fit(col)
yeo = PowerTransformer(method="yeo-johnson").fit(col)
quantile = QuantileTransformer(n_quantiles=len(x), output_distribution="normal")

results = {
    "gốc": x,
    "min-max": (x - x.min()) / np.ptp(x),
    "z-score": (x - x.mean()) / x.std(),
    "căn bậc hai": np.sqrt(x),
    "log": np.log(x),
    f"Box-Cox (λ = {box_cox.lambdas_[0]:.2f})": box_cox.transform(col)[:, 0],
    f"Yeo-Johnson (λ = {yeo.lambdas_[0]:.2f})": yeo.transform(col)[:, 0],
    "quantile": quantile.fit_transform(col)[:, 0],
}
for name, v in results.items():
    z = (v - v.mean()) / v.std()
    print(
        f"{name:26s} độ lệch {stats.skew(v):5.2f}  độ nhọn dư {stats.kurtosis(v):6.2f}"
        f"  Shapiro W {stats.shapiro(v).statistic:.3f}  số điểm |z|>3: {(abs(z) > 3).sum()}"
    )

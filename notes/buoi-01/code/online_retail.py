"""Số liệu Online Retail dùng trong note 3, 4, 5.

Tải: https://archive.ics.uci.edu/static/public/352/data.csv (45 MB, không commit)
Chạy: uv run --no-project --with pandas --with scikit-learn python online_retail.py data.csv
"""
import sys
from collections import Counter
from itertools import combinations

import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler

EXPECTED_ROWS = 541_909
MIN_SUPPORT = 0.02


def clean(df):
    """Làm sạch từng bước, in số dòng còn lại."""
    print("gốc", len(df))
    df = df.drop_duplicates()
    print("bỏ trùng hoàn toàn", len(df))
    df = df[~df.InvoiceNo.str.upper().str.startswith("C")]
    print("bỏ hóa đơn hủy", len(df))
    df = df[(df.Quantity > 0) & (df.UnitPrice > 0)]
    print("bỏ số lượng/giá <= 0", len(df))
    return df


def rules(df):
    """Luật kết hợp giữa hai mặt hàng (Apriori tới cỡ 2)."""
    df = df[df.StockCode.str.match(r"^\d{5}")]  # bỏ mã phí, bưu phí...
    name = df.groupby("StockCode").Description.agg(lambda s: s.mode()[0].strip())
    baskets = df.groupby("InvoiceNo").StockCode.agg(lambda s: sorted(set(s)))
    n = len(baskets)
    count1 = Counter(i for b in baskets for i in b)
    frequent = {i for i, c in count1.items() if c >= MIN_SUPPORT * n}
    count2 = Counter(
        p for b in baskets for p in combinations([i for i in b if i in frequent], 2)
    )
    pairs = {p: c for p, c in count2.items() if c >= MIN_SUPPORT * n}
    m, f = len(count1), len(frequent)
    print(f"giỏ {n}, mặt hàng {m}, phổ biến {f}, cặp phổ biến {len(pairs)}")
    print(f"cặp có thể {m * (m - 1) // 2}, cặp ứng viên {f * (f - 1) // 2}")
    out = [
        (c / n, c / count1[x], c * n / count1[x] / count1[y], name[x], name[y])
        for (a, b), c in pairs.items()
        for x, y in ((a, b), (b, a))
    ]
    cols = ["support", "confidence", "lift", "X", "Y"]
    print(pd.DataFrame(out, columns=cols).sort_values("lift", ascending=False)
          .head(8).round(3).to_string(index=False))


def segments(df):
    """Phân cụm khách theo RFM, có và không có biến đổi log."""
    df = df.dropna(subset=["CustomerID"])
    df = df.assign(revenue=df.Quantity * df.UnitPrice)
    ref = df.InvoiceDate.max() + pd.Timedelta(days=1)
    rfm = df.groupby("CustomerID").agg(
        R=("InvoiceDate", lambda s: (ref - s.max()).days),
        F=("InvoiceNo", "nunique"),
        M=("revenue", "sum"),
    )
    print("khách", len(rfm))
    for label, data in (("gốc", rfm), ("log", np.log1p(rfm))):
        z = StandardScaler().fit_transform(data)
        for k in (2, 3, 4, 5):
            lab = KMeans(k, n_init=10, random_state=42).fit_predict(z)
            print(label, k, round(silhouette_score(z, lab), 3), sorted(np.bincount(lab).tolist()))
            if label == "log" and k == 4:
                t = rfm.groupby(lab).median()
                t["n"] = np.bincount(lab)
                t["share"] = rfm.groupby(lab).M.sum() / rfm.M.sum()
                print(t.round(2))


if __name__ == "__main__":
    raw = pd.read_csv(sys.argv[1], dtype={"InvoiceNo": str, "StockCode": str})
    assert len(raw) == EXPECTED_ROWS, f"file thiếu dòng: {len(raw)}"
    raw["InvoiceDate"] = pd.to_datetime(raw.InvoiceDate)
    print("thiếu:", raw.isna().sum()[lambda s: s > 0].to_dict())
    data = clean(raw)
    rules(data)
    segments(data)

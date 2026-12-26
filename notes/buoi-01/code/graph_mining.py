"""Ví dụ và thí nghiệm note 16: graph mining trên đồ thị nhỏ có sẵn trong networkx (không cần tải dữ liệu).

Chạy: uv run --no-project --with networkx --with scipy --with scikit-learn --with matplotlib python graph_mining.py   (dưới 1 phút)
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import networkx as nx
import numpy as np
from sklearn.metrics import adjusted_rand_score, roc_auc_score

HINH = Path(__file__).resolve().parents[1] / "figures" / "16-graph-mining.png"
XANH, CAM, TIM, XAM = "#257de0", "#f47230", "#7a4fc9", "#8a8a8a"
DU_DOAN = {
    "Adamic–Adar": nx.adamic_adar_index,
    "resource allocation": nx.resource_allocation_index,
    "láng giềng chung": nx.common_neighbor_centrality,
    "Jaccard": nx.jaccard_coefficient,
    "tích bậc": nx.preferential_attachment,
}


def vi_du():
    G = nx.Graph(["AB", "AC", "BC", "CD", "DE", "DF", "EF"])
    print("bậc", dict(G.degree), "\ncụm", nx.clustering(G), round(nx.average_clustering(G), 3))
    print("trung gian", nx.betweenness_centrality(G, normalized=False), "\ngần", {k: round(v, 3) for k, v in nx.closeness_centrality(G).items()})
    print("cạnh trung gian nhất", max(nx.edge_betweenness_centrality(G, normalized=False).items(), key=lambda x: x[1]))
    for P in (["ABC", "DEF"], ["AB", "CDEF"], ["ABCDEF"]):
        print("modularity", P, round(nx.community.modularity(G, [set(p) for p in P]), 3))
    for ten, f in (("Jaccard", nx.jaccard_coefficient), ("AA", nx.adamic_adar_index), ("tích bậc", nx.preferential_attachment)):
        print(ten, [(u, v, round(p, 3)) for u, v, p in f(G, [("A", "D"), ("A", "E")])])
    W = nx.DiGraph(["AB", "AC", "BC", "CA"])
    r = dict.fromkeys("ABC", 1 / 3)
    for i in range(3):
        print("PageRank vòng", i, {k: round(v, 3) for k, v in r.items()})
        r = {v: 0.05 + 0.85 * sum(r[u] / W.out_degree(u) for u in W.predecessors(v)) for v in W}
    print("PageRank", {k: round(v, 3) for k, v in nx.pagerank(W, tol=1e-10).items()})


def du_doan_canh(G, lan=200, ti_le=0.2):
    """Giấu 20% cạnh, tính điểm trên đồ thị còn lại, AUC giữa cạnh bị giấu và cặp không có cạnh."""
    rng = np.random.default_rng(0)
    canh, khong = list(G.edges), list(nx.non_edges(G))
    kq = {t: [] for t in DU_DOAN}
    for _ in range(lan):
        giau = [canh[i] for i in rng.choice(len(canh), int(ti_le * len(canh)), replace=False)]
        H = G.copy()
        H.remove_edges_from(giau)
        y = [1] * len(giau) + [0] * len(khong)
        for t, f in DU_DOAN.items():
            if t == "láng giềng chung":
                s = [len(set(H[u]) & set(H[v])) for u, v in giau + khong]
            else:
                s = [p for _, _, p in f(H, giau + khong)]
            kq[t].append(roc_auc_score(y, s))
    return {t: (np.mean(v), np.std(v, ddof=1)) for t, v in kq.items()}


def main():
    vi_du()
    G = nx.karate_club_graph()
    for *_, d in G.edges(data=True):
        d.clear()  # bỏ trọng số
    that = [int(G.nodes[i]["club"] != "Mr. Hi") for i in G]
    print(f"\nKarate: {len(G)} đỉnh, {G.size()} cạnh, mật độ {nx.density(G):.3f}, hệ số cụm {nx.average_clustering(G):.3f}, "
          f"đường đi TB {nx.average_shortest_path_length(G):.2f}, đường kính {nx.diameter(G)}")
    do = {"bậc": nx.degree_centrality(G), "trung gian": nx.betweenness_centrality(G), "gần": nx.closeness_centrality(G), "PageRank": nx.pagerank(G)}
    for t, d in do.items():
        print(f"  {t:10s}", [(k, round(v, 3)) for k, v in sorted(d.items(), key=lambda x: -x[1])[:5]])

    def nhan(P):
        return [next(i for i, c in enumerate(P) if v in c) for v in G]

    ds = [nx.community.louvain_communities(G, seed=s) for s in range(100)]
    Q = [nx.community.modularity(G, P) for P in ds]
    print("Louvain 100 seed: Q", round(min(Q), 3), round(max(Q), 3), "số cụm", sorted({len(P) for P in ds}), "ARI TB", round(np.mean([adjusted_rand_score(that, nhan(P)) for P in ds]), 2))
    tot = ds[int(np.argmax(Q))]
    gn = next(nx.community.girvan_newman(G))
    fied = nx.fiedler_vector(G, seed=0, method="tracemin_lu") > 0
    pho = [set(np.flatnonzero(fied)), set(np.flatnonzero(~fied))]
    hai = [set(np.flatnonzero(that)), set(np.flatnonzero(np.array(that) == 0))]
    for t, P in (("Louvain tốt nhất", tot), ("Girvan–Newman 2 cụm", gn), ("phổ 2 cụm", pho), ("hai phe thật", hai)):
        print(f"  {t}: {len(P)} cụm, Q {nx.community.modularity(G, P):.3f}, ARI {adjusted_rand_score(that, nhan(P)):.2f}")
    kq = du_doan_canh(G)
    print("AUC dự đoán cạnh", {t: f"{m:.3f}±{s:.3f}" for t, (m, s) in kq.items()})

    n = 5000
    ba, er = nx.barabasi_albert_graph(n, 3, seed=0), nx.gnm_random_graph(n, 3 * (n - 3), seed=0)
    print("Bậc lớn nhất BA, ER:", max(d for _, d in ba.degree), max(d for _, d in er.degree), "bậc TB", 2 * ba.size() / n)

    fig, axes = plt.subplots(2, 2, figsize=(13, 10), constrained_layout=True)
    ax = axes[0, 0]
    vt, mau = nx.kamada_kawai_layout(G), [XANH, CAM, TIM, "#2c9c6a", "#d1352b"]
    nx.draw_networkx_edges(G, vt, ax=ax, edge_color="#c8c8c8")
    for i, c in enumerate(tot):
        for phe, hinh in ((0, "o"), (1, "s")):
            v = [x for x in c if that[x] == phe]
            if v:
                nx.draw_networkx_nodes(G, vt, v, ax=ax, node_shape=hinh, node_color=mau[i], edgecolors="white", node_size=[180 + 1600 * do["trung gian"][x] for x in v])
    nx.draw_networkx_labels(G, vt, ax=ax, font_size=8, font_color="white", font_weight="bold")
    ax.set_title("A. Karate club: màu = cụm Louvain, hình = phe thật,\n     cỡ = độ trung gian", loc="left", fontweight="bold", fontsize=11)
    ax.axis("off")

    ax = axes[0, 1]
    ten = list(do)
    top = sorted(G, key=lambda v: -do["bậc"][v])[:8]
    for i, (t, m) in enumerate(zip(ten, (XANH, CAM, XAM, TIM))):
        lon = max(do[t].values())
        ax.bar(np.arange(8) + (i - 1.5) * 0.2, [do[t][v] / lon for v in top], 0.18, color=m, label=t)
    ax.set_xticks(range(8), top)
    ax.set(xlabel="đỉnh (xếp theo bậc)", ylabel="độ trung tâm / giá trị lớn nhất", ylim=(0, 1.25))
    ax.set_title("B. Bốn độ trung tâm cho thứ hạng khác nhau", loc="left", fontweight="bold", fontsize=11)
    ax.legend(frameon=False, ncol=4, loc="upper center")

    ax = axes[1, 0]
    xep = sorted(kq, key=lambda t: kq[t][0])
    ax.errorbar([kq[t][0] for t in xep], xep, xerr=[kq[t][1] for t in xep], fmt="o", ms=10, lw=2, color=XANH, capsize=4)
    for i, t in enumerate(xep):
        ax.text(kq[t][0], i + 0.16, f"{kq[t][0]:.2f}".replace(".", ","), ha="center", va="bottom", color="#222")
    ax.axvline(0.5, color="#d1352b", ls="--", lw=1.5)
    ax.text(0.505, -0.62, "đoán bừa", color="#444", fontsize=9)
    ax.set(xlabel="AUC (trung bình ± độ lệch chuẩn, 200 lần giấu 20% cạnh)", xlim=(0.4, 0.9), ylim=(-0.75, 4.5))
    ax.set_title("C. Dự đoán cạnh bị giấu", loc="left", fontweight="bold", fontsize=11)

    ax = axes[1, 1]
    for g, t, m, d in ((ba, "gắn kết ưu tiên (Barabási–Albert)", CAM, "^"), (er, "ngẫu nhiên (Erdős–Rényi)", XANH, "o")):
        b = np.sort([x for _, x in g.degree])
        k = np.unique(b[b > 0])
        ax.loglog(k, [(b >= x).mean() for x in k], marker=d, ms=5, lw=1.5, color=m, label=t)
    ax.set(xlabel="bậc k (thang log)", ylabel="tỷ lệ đỉnh có bậc ≥ k (thang log)")
    ax.set_title("D. Cùng bậc trung bình 6, đuôi rất khác nhau", loc="left", fontweight="bold", fontsize=11)
    ax.legend(frameon=False, loc="lower left")
    for ax in axes.flat[1:]:
        ax.grid(color="#e6e6e6")
        ax.set_axisbelow(True)
        ax.spines[["top", "right"]].set_visible(False)
    fig.savefig(HINH, dpi=140)


if __name__ == "__main__":
    main()

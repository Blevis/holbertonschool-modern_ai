# Unsupervised Learning

Standardization, PCA, K-Means and agglomerative hierarchical clustering with
Scikit-learn, applied to the Wine dataset.

| File | Description |
| --- | --- |
| `0-standardize.py` | `Standardize(X)`: standardizes features with `StandardScaler` |
| `1-pca.py` | `Apply_PCA(X, n_components, random_state)`: returns `(X_pca, pca)` |
| `2-k_means.py` | `K_Means(X, n_clusters, random_state)`: fitted `KMeans` model |
| `3-optimal_k.py` | `optimal_k(X, max_clusters, random_state)`: returns `(ks, inertias, silhouettes)` |
| `4-agglomerative.py` | `Agglomerative_Clustering(X, n_clusters, random_state, n_components, use_pca_data=True)`: returns `(model, X_used, score)` |

## Requirements

- Ubuntu 20.04 LTS, Python 3.11
- `pycodestyle` 2.14.0
- `numpy`, `pandas`, `scikit-learn`, `matplotlib`, `seaborn`, `scipy`

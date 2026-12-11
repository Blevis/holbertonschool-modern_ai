# Clustering

K-means, Gaussian Mixture Models with expectation maximization, BIC model
selection, and agglomerative clustering, implemented with NumPy, then with
scikit-learn and SciPy.

| File | Description |
| --- | --- |
| `0-initialize.py` | `initialize(X, k)`: uniform random K-means centroids |
| `1-kmeans.py` | `kmeans(X, k, iterations=1000)`: returns `(C, clss)` |
| `2-variance.py` | `variance(X, C)`: total intra-cluster variance |
| `3-optimum.py` | `optimum_k(X, kmin=1, kmax=None, iterations=1000)`: returns `(results, d_vars)` |
| `4-initialize.py` | `initialize(X, k)`: GMM `(pi, m, S)` initialized with K-means |
| `5-pdf.py` | `pdf(X, m, S)`: multivariate Gaussian PDF |
| `6-expectation.py` | `expectation(X, pi, m, S)`: E-step, returns `(g, l)` |
| `7-maximization.py` | `maximization(X, g)`: M-step, returns `(pi, m, S)` |
| `8-EM.py` | `expectation_maximization(X, k, iterations=1000, tol=1e-5, verbose=False)`: returns `(pi, m, S, g, l)` |
| `9-BIC.py` | `BIC(X, kmin=1, kmax=None, iterations=1000, tol=1e-5, verbose=False)`: returns `(best_k, best_result, l, b)` |
| `10-kmeans.py` | `kmeans(X, k)`: K-means with `sklearn.cluster` |
| `11-gmm.py` | `gmm(X, k)`: GMM with `sklearn.mixture`, returns `(pi, m, S, clss, bic)` |
| `12-agglomerative.py` | `agglomerative(X, dist)`: Ward agglomerative clustering with dendrogram |

## Requirements

- Ubuntu 20.04 LTS, Python 3.11
- `pycodestyle` 2.14.0
- `numpy`, `scikit-learn`, `scipy`, `matplotlib`

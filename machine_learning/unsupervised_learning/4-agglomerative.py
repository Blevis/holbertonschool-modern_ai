#!/usr/bin/env python3
"""Agglomerative hierarchical clustering."""
from sklearn import cluster
from sklearn import metrics
Apply_PCA = __import__('1-pca').Apply_PCA


def Agglomerative_Clustering(X, n_clusters, random_state, n_components,
                             use_pca_data=True):
    """Perform Ward agglomerative clustering, optionally after PCA.

    Args:
        X (numpy.ndarray): data of shape (n_samples, n_features)
        n_clusters (int): number of clusters
        random_state (int): random seed for reproducibility
        n_components (int): number of PCA components (if use_pca_data)
        use_pca_data (bool): whether to reduce dimensionality with PCA

    Returns:
        sklearn.cluster.AgglomerativeClustering: the fitted model
        numpy.ndarray: data used for fitting (PCA-reduced or original)
        float: silhouette score, or None if n_clusters is 1
    """
    if use_pca_data:
        X_used, _ = Apply_PCA(X, n_components=n_components,
                              random_state=random_state)
    else:
        X_used = X
    model = cluster.AgglomerativeClustering(n_clusters=n_clusters,
                                            linkage='ward')
    model.fit(X_used)
    score = None
    if n_clusters > 1:
        score = metrics.silhouette_score(X_used, model.labels_)
    return model, X_used, score

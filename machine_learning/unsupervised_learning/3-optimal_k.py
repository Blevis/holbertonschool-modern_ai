#!/usr/bin/env python3
"""Choosing the optimal number of clusters for K-Means."""
from sklearn import metrics
K_Means = __import__('2-k_means').K_Means


def optimal_k(X, max_clusters, random_state):
    """Evaluate K-Means for k in [2, max_clusters].

    Args:
        X (numpy.ndarray): data of shape (n_samples, n_features)
        max_clusters (int): maximum number of clusters to evaluate (>=2)
        random_state (int): random seed for reproducibility

    Returns:
        list[int]: evaluated cluster numbers
        list[float]: inertia for each cluster number (elbow method)
        list[float]: silhouette score for each cluster number
    """
    ks = list(range(2, max_clusters + 1))
    inertias = []
    silhouettes = []
    for k in ks:
        model = K_Means(X, n_clusters=k, random_state=random_state)
        inertias.append(model.inertia_)
        silhouettes.append(metrics.silhouette_score(X, model.labels_))
    return ks, inertias, silhouettes

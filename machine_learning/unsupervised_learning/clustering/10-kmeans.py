#!/usr/bin/env python3
"""K-means with scikit-learn."""
import sklearn.cluster


def kmeans(X, k):
    """Perform K-means on a dataset.

    Args:
        X (numpy.ndarray): dataset of shape (n, d)
        k (int): number of clusters

    Returns:
        tuple: (C, clss) where C has shape (k, d) and clss has shape (n,)
    """
    model = sklearn.cluster.KMeans(n_clusters=k).fit(X)
    return model.cluster_centers_, model.labels_

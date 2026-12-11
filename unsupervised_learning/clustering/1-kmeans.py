#!/usr/bin/env python3
"""K-means clustering."""
import numpy as np


def kmeans(X, k, iterations=1000):
    """Perform K-means on a dataset.

    Args:
        X (numpy.ndarray): dataset of shape (n, d)
        k (int): number of clusters
        iterations (int): maximum number of iterations

    Returns:
        tuple: (C, clss) where C has shape (k, d) and clss has shape (n,),
            or (None, None) on failure
    """
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return None, None
    if not isinstance(k, int) or k <= 0:
        return None, None
    if not isinstance(iterations, int) or iterations <= 0:
        return None, None

    low = X.min(axis=0)
    high = X.max(axis=0)
    C = np.random.uniform(low=low, high=high, size=(k, X.shape[1]))
    clss = None

    for _ in range(iterations):
        prev = C.copy()
        dist = np.linalg.norm(X[:, np.newaxis] - C, axis=2)
        clss = np.argmin(dist, axis=1)
        for j in range(k):
            members = X[clss == j]
            if members.shape[0] == 0:
                C[j] = np.random.uniform(low=low, high=high)
            else:
                C[j] = members.mean(axis=0)
        if np.array_equal(prev, C):
            break

    dist = np.linalg.norm(X[:, np.newaxis] - C, axis=2)
    clss = np.argmin(dist, axis=1)
    return C, clss

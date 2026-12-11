#!/usr/bin/env python3
"""Initialize cluster centroids for K-means."""
import numpy as np


def initialize(X, k):
    """Initialize K-means centroids with a multivariate uniform distribution.

    Args:
        X (numpy.ndarray): dataset of shape (n, d)
        k (int): number of clusters

    Returns:
        numpy.ndarray: centroids of shape (k, d), or None on failure
    """
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return None
    if not isinstance(k, int) or k <= 0:
        return None
    return np.random.uniform(low=X.min(axis=0), high=X.max(axis=0),
                             size=(k, X.shape[1]))

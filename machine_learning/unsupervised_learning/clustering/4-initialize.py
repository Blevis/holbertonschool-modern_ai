#!/usr/bin/env python3
"""Initialize variables for a Gaussian Mixture Model."""
import numpy as np
kmeans = __import__('1-kmeans').kmeans


def initialize(X, k):
    """Initialize priors, means and covariances for a GMM.

    Args:
        X (numpy.ndarray): data set of shape (n, d)
        k (int): number of clusters

    Returns:
        tuple: (pi, m, S), or (None, None, None) on failure
    """
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return None, None, None
    if not isinstance(k, int) or k <= 0:
        return None, None, None
    d = X.shape[1]
    pi = np.full((k,), 1 / k)
    m, _ = kmeans(X, k)
    S = np.tile(np.identity(d), (k, 1, 1))
    return pi, m, S

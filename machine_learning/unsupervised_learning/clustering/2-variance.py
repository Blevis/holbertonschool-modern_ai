#!/usr/bin/env python3
"""Total intra-cluster variance."""
import numpy as np


def variance(X, C):
    """Calculate the total intra-cluster variance for a data set.

    Args:
        X (numpy.ndarray): data set of shape (n, d)
        C (numpy.ndarray): centroid means of shape (k, d)

    Returns:
        float: total variance, or None on failure
    """
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return None
    if not isinstance(C, np.ndarray) or C.ndim != 2:
        return None
    if X.shape[1] != C.shape[1]:
        return None
    sq_dist = np.sum((X[:, np.newaxis] - C) ** 2, axis=2)
    return np.sum(np.min(sq_dist, axis=1))

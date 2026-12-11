#!/usr/bin/env python3
"""Maximization step of the EM algorithm for a GMM."""
import numpy as np


def maximization(X, g):
    """Calculate the maximization step in the EM algorithm for a GMM.

    Args:
        X (numpy.ndarray): data set of shape (n, d)
        g (numpy.ndarray): posterior probabilities of shape (k, n)

    Returns:
        tuple: (pi, m, S), or (None, None, None) on failure
    """
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return None, None, None
    n, d = X.shape
    if not isinstance(g, np.ndarray) or g.ndim != 2 or g.shape[1] != n:
        return None, None, None
    if not np.allclose(np.sum(g, axis=0), 1):
        return None, None, None

    k = g.shape[0]
    n_k = np.sum(g, axis=1)
    pi = n_k / n
    m = (g @ X) / n_k[:, np.newaxis]
    S = np.zeros((k, d, d))
    for i in range(k):
        diff = X - m[i]
        S[i] = (g[i] * diff.T) @ diff / n_k[i]
    return pi, m, S

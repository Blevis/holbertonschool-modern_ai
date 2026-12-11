#!/usr/bin/env python3
"""Expectation step of the EM algorithm for a GMM."""
import numpy as np
pdf = __import__('5-pdf').pdf


def expectation(X, pi, m, S):
    """Calculate the expectation step in the EM algorithm for a GMM.

    Args:
        X (numpy.ndarray): data set of shape (n, d)
        pi (numpy.ndarray): priors of shape (k,)
        m (numpy.ndarray): centroid means of shape (k, d)
        S (numpy.ndarray): covariance matrices of shape (k, d, d)

    Returns:
        tuple: (g, l) where g has shape (k, n) and l is the total log
            likelihood, or (None, None) on failure
    """
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return None, None
    n, d = X.shape
    if not isinstance(pi, np.ndarray) or pi.ndim != 1:
        return None, None
    k = pi.shape[0]
    if not isinstance(m, np.ndarray) or m.shape != (k, d):
        return None, None
    if not isinstance(S, np.ndarray) or S.shape != (k, d, d):
        return None, None
    if not np.isclose(np.sum(pi), 1):
        return None, None

    g = np.zeros((k, n))
    for i in range(k):
        P = pdf(X, m[i], S[i])
        if P is None:
            return None, None
        g[i] = pi[i] * P
    total = np.sum(g, axis=0)
    g /= total
    return g, np.sum(np.log(total))

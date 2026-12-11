#!/usr/bin/env python3
"""Find the best number of clusters for a GMM using BIC."""
import numpy as np
expectation_maximization = __import__('8-EM').expectation_maximization


def BIC(X, kmin=1, kmax=None, iterations=1000, tol=1e-5, verbose=False):
    """Find the best number of clusters for a GMM using the BIC.

    Args:
        X (numpy.ndarray): data set of shape (n, d)
        kmin (int): minimum number of clusters (inclusive)
        kmax (int): maximum number of clusters (inclusive)
        iterations (int): maximum number of iterations for EM
        tol (float): tolerance for EM
        verbose (bool): whether EM should print information

    Returns:
        tuple: (best_k, best_result, l, b), or (None, None, None, None)
            on failure
    """
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return None, None, None, None
    n, d = X.shape
    if kmax is None:
        kmax = n
    if not isinstance(kmin, int) or kmin <= 0 or kmin >= n:
        return None, None, None, None
    if not isinstance(kmax, int) or kmax <= kmin or kmax > n:
        return None, None, None, None
    if not isinstance(iterations, int) or iterations <= 0:
        return None, None, None, None
    if not isinstance(tol, (int, float)) or tol < 0:
        return None, None, None, None
    if not isinstance(verbose, bool):
        return None, None, None, None

    results = []
    lls = []
    b = []
    for k in range(kmin, kmax + 1):
        pi, m, S, _, log_l = expectation_maximization(
            X, k, iterations, tol, verbose)
        if pi is None:
            return None, None, None, None
        p = (k - 1) + k * d + k * d * (d + 1) / 2
        results.append((pi, m, S))
        lls.append(log_l)
        b.append(p * np.log(n) - 2 * log_l)
    lls = np.array(lls)
    b = np.array(b)
    best = np.argmin(b)
    return kmin + best, results[best], lls, b

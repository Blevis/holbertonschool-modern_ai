#!/usr/bin/env python3
"""Expectation maximization for a GMM."""
import numpy as np
initialize = __import__('4-initialize').initialize
expectation = __import__('6-expectation').expectation
maximization = __import__('7-maximization').maximization


def expectation_maximization(X, k, iterations=1000, tol=1e-5,
                             verbose=False):
    """Perform the expectation maximization for a GMM.

    Args:
        X (numpy.ndarray): data set of shape (n, d)
        k (int): number of clusters
        iterations (int): maximum number of iterations
        tol (float): log likelihood tolerance for early stopping
        verbose (bool): whether to print progress information

    Returns:
        tuple: (pi, m, S, g, l), or (None, None, None, None, None)
            on failure
    """
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return None, None, None, None, None
    if not isinstance(k, int) or k <= 0:
        return None, None, None, None, None
    if not isinstance(iterations, int) or iterations <= 0:
        return None, None, None, None, None
    if not isinstance(tol, (int, float)) or tol < 0:
        return None, None, None, None, None
    if not isinstance(verbose, bool):
        return None, None, None, None, None

    msg = "Log Likelihood after {} iterations: {}"
    pi, m, S = initialize(X, k)
    g, log_l = expectation(X, pi, m, S)
    i = 0
    while i < iterations:
        if verbose and i % 10 == 0:
            print(msg.format(i, round(log_l, 5)))
        pi, m, S = maximization(X, g)
        g, l_new = expectation(X, pi, m, S)
        i += 1
        if abs(l_new - log_l) <= tol:
            log_l = l_new
            break
        log_l = l_new
    if verbose:
        print(msg.format(i, round(log_l, 5)))
    return pi, m, S, g, log_l

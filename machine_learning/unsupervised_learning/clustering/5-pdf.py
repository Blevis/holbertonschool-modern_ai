#!/usr/bin/env python3
"""Probability density function of a Gaussian distribution."""
import numpy as np


def pdf(X, m, S):
    """Calculate the PDF of a multivariate Gaussian distribution.

    Args:
        X (numpy.ndarray): data points of shape (n, d)
        m (numpy.ndarray): mean of shape (d,)
        S (numpy.ndarray): covariance of shape (d, d)

    Returns:
        numpy.ndarray: PDF values of shape (n,), or None on failure
    """
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return None
    d = X.shape[1]
    if not isinstance(m, np.ndarray) or m.shape != (d,):
        return None
    if not isinstance(S, np.ndarray) or S.shape != (d, d):
        return None
    try:
        det = np.linalg.det(S)
        inv = np.linalg.inv(S)
    except np.linalg.LinAlgError:
        return None
    diff = X - m
    exponent = -0.5 * np.sum((diff @ inv) * diff, axis=1)
    coef = 1 / np.sqrt(((2 * np.pi) ** d) * det)
    return np.maximum(coef * np.exp(exponent), 1e-300)

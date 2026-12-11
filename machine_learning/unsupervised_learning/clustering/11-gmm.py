#!/usr/bin/env python3
"""Gaussian Mixture Model with scikit-learn."""
import sklearn.mixture


def gmm(X, k):
    """Calculate a GMM from a dataset.

    Args:
        X (numpy.ndarray): dataset of shape (n, d)
        k (int): number of clusters

    Returns:
        tuple: (pi, m, S, clss, bic)
    """
    model = sklearn.mixture.GaussianMixture(n_components=k).fit(X)
    clss = model.predict(X)
    return (model.weights_, model.means_, model.covariances_, clss,
            model.bic(X))

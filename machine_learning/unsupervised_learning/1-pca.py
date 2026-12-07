#!/usr/bin/env python3
"""Dimensionality reduction with PCA."""
from sklearn import decomposition


def Apply_PCA(X, n_components, random_state):
    """Perform Principal Component Analysis on tabular data.

    Args:
        X (numpy.ndarray): data of shape (n_samples, n_features)
        n_components (int | float | None): components to keep, minimum
            fraction of variance to preserve, or None to keep all
        random_state (int): random seed for reproducibility

    Returns:
        numpy.ndarray: data transformed into principal component space
        sklearn.decomposition.PCA: the fitted PCA instance
    """
    pca = decomposition.PCA(n_components=n_components,
                            random_state=random_state)
    X_pca = pca.fit_transform(X)
    return X_pca, pca

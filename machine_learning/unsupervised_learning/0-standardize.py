#!/usr/bin/env python3
"""Feature standardization with Scikit-learn."""
from sklearn import preprocessing


def Standardize(X):
    """Standardize tabular data to zero mean and unit variance.

    Args:
        X (numpy.ndarray): data of shape (n_samples, n_features)

    Returns:
        numpy.ndarray: the standardized data, same shape as X
    """
    return preprocessing.StandardScaler().fit_transform(X)

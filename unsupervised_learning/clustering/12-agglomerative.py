#!/usr/bin/env python3
"""Agglomerative clustering with scipy."""
import scipy.cluster.hierarchy
import matplotlib.pyplot as plt


def agglomerative(X, dist):
    """Perform agglomerative clustering with Ward linkage.

    Args:
        X (numpy.ndarray): dataset of shape (n, d)
        dist (float): maximum cophenetic distance for all clusters

    Returns:
        numpy.ndarray: cluster indices of shape (n,)
    """
    Z = scipy.cluster.hierarchy.linkage(X, method='ward')
    scipy.cluster.hierarchy.dendrogram(Z, color_threshold=dist)
    plt.show()
    return scipy.cluster.hierarchy.fcluster(Z, t=dist, criterion='distance')

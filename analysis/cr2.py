"""Unweighted OLS, identity working covariance, CR2 and contrast-specific df.

Independent implementation of Pustejovsky & Tipton (2018), Eqs. 4, 5, 11.
This deliberately supports full-rank, explicit X only (no absorbed effects,
weights, singular generalized inverses, or alternative covariance targets).
See protocol.md and the separately archived, unmodified author R sources.
"""
from dataclasses import dataclass

import numpy as np
from scipy.stats import t


@dataclass
class CR2Fit:
    coefficients: np.ndarray
    covariance: np.ndarray
    estimate: float
    variance: float
    standard_error: float
    df: float
    critical_value: float
    scores: np.ndarray


class OLSCR2:
    """Precompute a design's CR2 corrections and Satterthwaite contrast df."""

    def __init__(self, x, clusters, contrast):
        self.x = np.asarray(x, dtype=np.float64)
        self.contrast = np.asarray(contrast, dtype=np.float64)
        clusters = np.asarray(clusters)
        if self.x.ndim != 2 or self.x.shape[0] <= self.x.shape[1]:
            raise ValueError("X must be N by p, with N > p")
        n, p = self.x.shape
        if self.contrast.shape != (p,) or clusters.shape != (n,):
            raise ValueError("contrast/cluster dimensions do not match X")
        if not np.isfinite(self.x).all() or not np.isfinite(self.contrast).all():
            raise ValueError("X and contrast must be finite")
        if np.linalg.matrix_rank(self.x) != p:
            raise ValueError("full-rank X is required; no implicit pseudoinverse")
        self.cluster_labels = sorted(set(clusters.tolist()))
        if len(self.cluster_labels) < 2:
            raise ValueError("at least two speaker clusters are required")
        self.indices = [np.flatnonzero(clusters == k) for k in self.cluster_labels]
        self.bread = np.linalg.solve(self.x.T @ self.x, np.eye(p))
        self.residual_operator = np.eye(n) - self.x @ self.bread @ self.x.T
        self.adjustments = []
        self.score_operators = []
        self.min_adjustment_eigenvalue = float("inf")
        for ix in self.indices:
            # R_j R_j' = I_j - H_jj under the identity working model.
            block = self.residual_operator[np.ix_(ix, ix)]
            eigenvalues, vectors = np.linalg.eigh((block + block.T) / 2)
            minimum = float(eigenvalues.min())
            self.min_adjustment_eigenvalue = min(self.min_adjustment_eigenvalue, minimum)
            if minimum <= 1e-12:
                raise ValueError("singular/near-singular cluster correction; no ridge fallback")
            adjustment = (vectors * (eigenvalues ** -0.5)) @ vectors.T
            self.adjustments.append(adjustment)
            # p_j = R_j' A_j X_j (X'X)^(-1) c. Its cross-cluster inner
            # products, including off-diagonals, determine the contrast df.
            self.score_operators.append(
                self.residual_operator[:, ix] @ adjustment @ self.x[ix] @ self.bread @ self.contrast
            )
        self.score_operator = np.stack(self.score_operators)
        gram = self.score_operator @ self.score_operator.T
        self.df_trace = float(np.trace(gram))
        self.df_frobenius_squared = float(np.sum(gram ** 2))
        if self.df_trace <= 0 or self.df_frobenius_squared <= 0:
            raise ValueError("zero-information contrast")
        self.df = self.df_trace ** 2 / self.df_frobenius_squared
        self.critical_value = float(t.ppf(0.975, self.df))

    def fit(self, response):
        y = np.asarray(response, dtype=np.float64)
        if y.shape != (self.x.shape[0],) or not np.isfinite(y).all():
            raise ValueError("response must have one finite value per X row")
        coefficients = self.bread @ self.x.T @ y
        residual = y - self.x @ coefficients
        scores = []
        components = []
        for ix, adjustment in zip(self.indices, self.adjustments):
            component = self.bread @ self.x[ix].T @ adjustment @ residual[ix]
            components.append(component)
            scores.append(float(self.contrast @ component))
        components = np.stack(components, axis=1)
        scores = np.asarray(scores)
        covariance = components @ components.T
        variance = float(scores @ scores)
        if not np.isfinite(covariance).all() or not np.isfinite(variance):
            raise ValueError("nonfinite CR2 calculation")
        return CR2Fit(
            coefficients=coefficients, covariance=covariance,
            estimate=float(self.contrast @ coefficients), variance=variance,
            standard_error=float(np.sqrt(variance)), df=self.df,
            critical_value=self.critical_value, scores=scores,
        )

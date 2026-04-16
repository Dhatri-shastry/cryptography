import numpy as np

# RREF
def compute_rref(A):
    A = A.astype(float)
    rows, cols = A.shape
    r = 0
    pivots = []

    for c in range(cols):
        if r >= rows:
            break

        pivot = np.argmax(abs(A[r:, c])) + r
        if A[pivot, c] == 0:
            continue

        A[[r, pivot]] = A[[pivot, r]]
        A[r] = A[r] / A[r, c]

        for i in range(rows):
            if i != r:
                A[i] -= A[i, c] * A[r]

        pivots.append((r, c))
        r += 1

    return A, pivots

# Rank & Nullity
def rank_and_nullity(A):
    rank = np.linalg.matrix_rank(A)
    nullity = A.shape[1] - rank
    return rank, nullity

# Column space basis
def basis_of_column_space(A):
    _, pivots = compute_rref(A.copy())
    pivot_cols = [c for _, c in pivots]
    return A[:, pivot_cols]

# Gram-Schmidt
def gram_schmidt(A):
    Q = []
    for v in A.T:
        for q in Q:
            v = v - np.dot(q, v) * q
        norm = np.linalg.norm(v)
        if norm > 1e-10:
            Q.append(v / norm)
    return np.array(Q).T

# Projection
def project_vector(v, basis):
    proj = np.zeros_like(v, dtype=float)
    for b in basis.T:
        proj += np.dot(v, b) * b
    return proj

# Least squares
def least_squares_solution(A, b):
    return np.linalg.pinv(A) @ b

# Covariance matrix
def covariance_matrix(A):
    return np.cov(A)

# Eigen analysis
def eigen_analysis(A):
    return np.linalg.eig(A)
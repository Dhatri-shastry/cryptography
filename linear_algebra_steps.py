import numpy as np
import sympy as sp

# RREF
def compute_rref(matrix):
    M = sp.Matrix(matrix)
    rref_matrix, pivots = M.rref()
    return np.array(rref_matrix).astype(float), pivots

# Rank & Nullity
def rank_and_nullity(matrix):
    A = np.array(matrix, dtype=float)
    rank = np.linalg.matrix_rank(A)
    nullity = A.shape[1] - rank
    return rank, nullity

# Column Space Basis
def basis_of_column_space(matrix):
    M = sp.Matrix(matrix)
    cols = M.columnspace()
    return [np.array(col).astype(float).flatten() for col in cols]

# Row Space Basis
def basis_of_row_space(matrix):
    M = sp.Matrix(matrix)
    rows = M.rowspace()
    return [np.array(row).astype(float).flatten() for row in rows]

# Null Space
def null_space(matrix):
    M = sp.Matrix(matrix)
    null = M.nullspace()
    return [np.array(vec).astype(float).flatten() for vec in null]

# Gram-Schmidt
def gram_schmidt(matrix):
    A = np.array(matrix, dtype=float)
    Q = []

    for a in A:
        u = a.copy()
        for q in Q:
            proj = (np.dot(a, q) / np.dot(q, q)) * q
            u = u - proj
        if np.linalg.norm(u) > 1e-10:
            Q.append(u)

    return np.array(Q)

# Projection
def project_vector(v, basis):
    v = np.array(v, dtype=float)
    basis = np.array(basis, dtype=float)

    proj = np.zeros_like(v)
    for b in basis:
        proj += (np.dot(v, b) / np.dot(b, b)) * b

    return proj

# Least Squares
def least_squares_solution(A, b):
    A = np.array(A, dtype=float)
    b = np.array(b, dtype=float)

    return np.linalg.inv(A.T @ A) @ A.T @ b

# Eigenvalues
def eigen_analysis(matrix):
    A = np.array(matrix, dtype=float)
    values, vectors = np.linalg.eig(A)
    return values, vectors

# Diagonalization
def diagonalize(matrix):
    A = np.array(matrix, dtype=float)
    values, P = np.linalg.eig(A)

    try:
        P_inv = np.linalg.inv(P)
        D = np.diag(values)
        return P, D, P_inv
    except:
        return None, None, None

# Covariance
def covariance_matrix(matrix):
    A = np.array(matrix, dtype=float)
    mean_centered = A - np.mean(A, axis=0)
    return np.dot(mean_centered.T, mean_centered) / (A.shape[0] - 1)
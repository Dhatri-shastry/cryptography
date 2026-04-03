import numpy as np
from utils import *
from encryption import *
from linear_algebra_steps import *

# -------------------------------
# INPUT
# -------------------------------
text = "HELLO"

print("\n===== STEP 1: TEXT TO MATRIX =====")
nums = text_to_numbers(text)
matrix = create_matrix(nums)
print(matrix)
print("Explanation: Text converted into numerical matrix form.\n")

# -------------------------------
# KEY MATRIX
# -------------------------------
key = np.array([[3, 3], [2, 5]])
print("Key Matrix Used for Encryption:\n", key)

# -------------------------------
# ENCRYPTION
# -------------------------------
print("\n===== STEP 2: ENCRYPTION =====")
cipher = encrypt(matrix, key)
print(cipher)
print("Explanation: Matrix multiplied with key (mod 26).\n")

# -------------------------------
# DECRYPTION
# -------------------------------
print("\n===== STEP 3: DECRYPTION =====")
plain = decrypt(cipher, key)
print(plain)

decrypted_text = numbers_to_text(plain.flatten(), len(text))
print("Decrypted Text:", decrypted_text)
print("Explanation: Inverse key matrix recovers original text.\n")

# -------------------------------
# RREF
# -------------------------------
print("\n===== STEP 4: RREF =====")
rref_matrix, pivots = compute_rref(matrix)
print(rref_matrix)
print("Explanation: Identifies independent rows (basic structure).\n")

# -------------------------------
# RANK & NULLITY
# -------------------------------
print("\n===== STEP 5: RANK & NULLITY =====")
rank, nullity = rank_and_nullity(matrix)
print("Rank:", rank)
print("Nullity:", nullity)
print(f"Meaning: {rank} independent patterns exist in the message.\n")

# -------------------------------
# BASIS
# -------------------------------
print("\n===== STEP 6: COLUMN SPACE BASIS =====")
basis_cols = basis_of_column_space(matrix)
print(basis_cols)
print("Explanation: These vectors span the encrypted message space.\n")

# -------------------------------
# GRAM-SCHMIDT
# -------------------------------
print("\n===== STEP 7: ORTHOGONAL BASIS =====")
orthogonal = gram_schmidt(matrix)
print(orthogonal)
print("Explanation: Independent directions (no overlap in information).\n")

# -------------------------------
# PROJECTION
# -------------------------------
print("\n===== STEP 8: PROJECTION =====")
v = matrix[0]
proj = project_vector(v, orthogonal)
print("Projected Vector:", proj)
print("Meaning: Closest representation using independent components.\n")

# -------------------------------
# LEAST SQUARES
# -------------------------------
print("\n===== STEP 9: LEAST SQUARES =====")
b = matrix[:, 0]
x = least_squares_solution(matrix, b)
print("Solution x̂:", x)
print("Interpretation: Best approximation for reconstructing original data.\n")

# -------------------------------
# EIGEN ANALYSIS
# -------------------------------
print("\n===== STEP 10: EIGENVALUES =====")
cov = covariance_matrix(matrix)
vals, vecs = eigen_analysis(cov)
print("Eigenvalues:", vals)
print("Eigenvectors:\n", vecs)

dominant = np.argmax(vals)
print(f"Dominant Pattern Index: {dominant}")
print("Meaning: Largest eigenvalue shows strongest pattern in encryption.\n")

# -------------------------------
# FINAL RESULT (VERY IMPORTANT)
# -------------------------------
print("\n===== FINAL RESULT =====")
print("Original Text:", text)
print("Encrypted Matrix:\n", cipher)
print("Decrypted Text:", decrypted_text)

if decrypted_text == text:
    print("Status: SUCCESS — Encryption & Decryption working correctly ")
else:
    print("Status: ERROR ")

print(f"System identified {rank} independent structures in the message.")
print("Linear algebra successfully applied to cryptography pipeline ")
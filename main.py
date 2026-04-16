import numpy as np
from utils import *
from encryption import *
from linear_algebra_steps import *

# -------------------------------
# INPUT
# -------------------------------
text = input("Enter text to encrypt: ")
text = text.upper().replace(" ", "")

if len(text) == 0:
    print(" Please enter valid text")
    exit()

print("\n===== STEP 1: TEXT TO MATRIX =====")
nums = text_to_numbers(text)
matrix = create_matrix(nums)
print(matrix)
print("Explanation: Text converted into row-wise numerical matrix.\n")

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

# 🔹 Existing output (kept)
print(cipher)

#  ADDED PART (matrix → text)
flat_cipher = cipher.flatten()
encrypted_text = numbers_to_text(flat_cipher)

# optional formatting (pairs)
pairs = [encrypted_text[i:i+2] for i in range(0, len(encrypted_text), 2)]

print("Encrypted Text:", " ".join(pairs))

print("Explanation: Matrix multiplied with key (mod 26) and converted to alphabets.\n")

# -------------------------------
# DECRYPTION
# -------------------------------
print("\n===== STEP 3: DECRYPTION =====")
plain = decrypt(cipher, key)

#  ADDED PART (show matrix)
print("Decrypted Matrix:\n", plain)

decrypted_text = numbers_to_text(plain.flatten(), len(text))
print("Decrypted Text:", decrypted_text)
print("Explanation: Inverse key matrix recovers original text.\n")

# -------------------------------
# RREF
# -------------------------------
print("\n===== STEP 4: RREF =====")
rref_matrix, pivots = compute_rref(matrix)
print(rref_matrix)

# -------------------------------
# RANK & NULLITY
# -------------------------------
print("\n===== STEP 5: RANK & NULLITY =====")
rank, nullity = rank_and_nullity(matrix)
print("Rank:", rank)
print("Nullity:", nullity)

# -------------------------------
# FINAL RESULT
# -------------------------------
print("\n===== FINAL RESULT =====")
print("Original Text:", text)
print("Encrypted Matrix:\n", cipher)
print("Encrypted Text:", " ".join(pairs))   #  added here also
print("Decrypted Text:", decrypted_text)

if decrypted_text == text:
    print(" SUCCESS — Encryption & Decryption working correctly")
else:
    print("ERROR")

print(f"System identified {rank} independent structures in the message.")
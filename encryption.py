import numpy as np
from math import gcd

# Modular inverse
def mod_inverse(a, m):
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    return None

# Matrix inverse mod 26
def matrix_mod_inverse(matrix, mod=26):
    det = int(round(np.linalg.det(matrix)))
    det = det % mod

    inv_det = mod_inverse(det, mod)
    if inv_det is None:
        raise ValueError("Key matrix is not invertible in mod 26")

    adj = np.round(det * np.linalg.inv(matrix)).astype(int)
    return (inv_det * adj) % mod

def encrypt(matrix, key):
    return (matrix @ key) % 26

def decrypt(cipher, key):
    inv_key = matrix_mod_inverse(key)
    return (cipher @ inv_key) % 26
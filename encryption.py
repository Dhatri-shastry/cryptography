import numpy as np

def encrypt(matrix, key):
    return np.dot(matrix, key) % 26

def decrypt(cipher, key):
    det = int(round(np.linalg.det(key)))
    det_inv = pow(det, -1, 26)

    key_inv = det_inv * np.round(det * np.linalg.inv(key)).astype(int) % 26
    return np.dot(cipher, key_inv) % 26
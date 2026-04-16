from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import numpy as np
from math import gcd

app = Flask(__name__)
CORS(app)

# ====================== ADD THIS PART ======================
@app.route('/')
def serve_ui():
    """Serve the Hill Cipher UI"""
    return send_from_directory('.', 'index.html')
# ===========================================================

# ---- utils ----
def text_to_numbers(text):
    text = text.upper().replace(" ", "")
    return [ord(char) - ord('A') for char in text if char.isalpha()]

def numbers_to_text(nums, original_length=None):
    text = ''.join([chr(int(num) % 26 + ord('A')) for num in nums])
    if original_length:
        return text[:original_length]
    return text

def create_matrix(nums, size=2):
    nums = nums.copy()
    if len(nums) % size != 0:
        nums.append(0)  # padding
    matrix = []
    for i in range(0, len(nums), size):
        matrix.append(nums[i:i+size])
    return np.array(matrix)

# ---- encryption ----
def mod_inverse(a, m):
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    return None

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

# ---- linear algebra ----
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

def rank_and_nullity(A):
    rank = np.linalg.matrix_rank(A)
    nullity = A.shape[1] - rank
    return int(rank), int(nullity)

# ---- route ----
@app.route('/process', methods=['POST'])
def process():
    data = request.get_json()
    text = data.get('text', '').upper().replace(' ', '')
    text = ''.join(c for c in text if c.isalpha())

    if not text:
        return jsonify({'error': 'Please enter valid alphabetic text.'}), 400

    nums = text_to_numbers(text)
    matrix = create_matrix(nums)
    key = np.array([[3, 3], [2, 5]])

    cipher = encrypt(matrix, key)
    flat_cipher = cipher.flatten()
    encrypted_text = numbers_to_text(flat_cipher)
    pairs = [encrypted_text[i:i+2] for i in range(0, len(encrypted_text), 2)]

    plain = decrypt(cipher, key)
    decrypted_text = numbers_to_text(plain.flatten(), len(text))

    rref_matrix, pivots = compute_rref(matrix.copy().astype(float))
    rank, nullity = rank_and_nullity(matrix)

    def fmt_matrix(m):
        return [[round(float(v), 4) for v in row] for row in m]

    return jsonify({
        'original_text': text,
        'text_matrix': fmt_matrix(matrix),
        'key_matrix': fmt_matrix(key),
        'encrypted_matrix': fmt_matrix(cipher),
        'encrypted_text': ' '.join(pairs),
        'decrypted_text': decrypted_text,
        'rref_matrix': fmt_matrix(rref_matrix),
        'pivots': pivots,
        'rank': rank,
        'nullity': nullity,
        'success': decrypted_text == text
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)
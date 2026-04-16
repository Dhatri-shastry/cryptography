import numpy as np

def text_to_numbers(text):
    text = text.upper().replace(" ", "")
    return [ord(char) - ord('A') for char in text]

def numbers_to_text(nums, original_length=None):
    text = ''.join([chr(int(num) % 26 + ord('A')) for num in nums])
    if original_length:
        return text[:original_length]
    return text

#  FIXED MATRIX CREATION (row-wise blocks)
def create_matrix(nums, size=2):
    nums = nums.copy()

    if len(nums) % size != 0:
        nums.append(0)  # padding

    matrix = []
    for i in range(0, len(nums), size):
        matrix.append(nums[i:i+size])

    return np.array(matrix)
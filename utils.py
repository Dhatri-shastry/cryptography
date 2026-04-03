import numpy as np

def text_to_numbers(text):
    text = text.upper().replace(" ", "")
    return [ord(char) - ord('A') for char in text]

def numbers_to_text(nums, original_length=None):
    text = ''.join([chr(int(num) % 26 + ord('A')) for num in nums])
    if original_length:
        return text[:original_length]  # remove padding
    return text

def create_matrix(nums, size=2):
    if len(nums) % size != 0:
        nums.append(0)  # padding
    return np.array(nums).reshape(-1, size)
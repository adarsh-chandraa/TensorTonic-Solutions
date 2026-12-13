import math

def cosine_similarity(a, b):
    dot = 0.0
    squares_a = 0.0
    squares_b = 0.0
    for i in range(len(a)):
        dot += a[i] * b[i]
        squares_a += a[i] * a[i]
        squares_b += b[i] * b[i]
    if squares_a == 0 or squares_b == 0:
        return 0.0
    return dot / (math.sqrt(squares_a) * math.sqrt(squares_b))

import numpy as np

def dft(vec):
    vec = np.asanyarray(vec, dtype=complex)
    N = vec.shape[0]

    n = np.arange(N)
    k = n.reshape((N, 1))

    W = np.exp(-2j * np.pi * k * n / N)

    return W @ vec

def fft(vec):
    vec = np.asanyarray(vec, dtype=complex)
    N = vec.shape[0]

    if N <= 32 or N % 2 != 0:
        return dft(vec)

    vec_even = fft(vec[::2])
    vec_odd = fft(vec[1::2])

    half = N //2
    factor = np.exp(-2j * np.pi * np.arange(half) / N)

    return np.concatenate([
        vec_even + factor * vec_odd,
        vec_even - factor * vec_odd,
    ])
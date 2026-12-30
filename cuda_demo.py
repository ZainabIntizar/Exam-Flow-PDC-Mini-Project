"""Optional Numba CUDA example; requires compatible NVIDIA GPU and drivers."""
import numpy as np
from numba import cuda

@cuda.jit
def add_kernel(a, b, out):
    i = cuda.grid(1)
    if i < out.size:
        out[i] = a[i] + b[i]

if __name__ == "__main__":
    if not cuda.is_available():
        raise RuntimeError("CUDA unavailable: check NVIDIA GPU, driver and CUDA environment.")
    n=1024
    a=np.arange(n,dtype=np.float32); b=np.arange(n,dtype=np.float32)
    out=np.empty_like(a)
    threads=128
    blocks=(n+threads-1)//threads
    add_kernel[blocks,threads](a,b,out)
    print("First five:",out[:5])

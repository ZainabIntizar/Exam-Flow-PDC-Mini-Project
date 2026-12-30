
import threading, asyncio, time

def threading_demo():
    output=[]
    def worker(n): output.append(f"Worker {n} completed")
    ts=[threading.Thread(target=worker,args=(i,)) for i in range(1,4)]
    for t in ts: t.start()
    for t in ts: t.join()
    return "\n".join(sorted(output))

def asyncio_demo():
    async def worker(name):
        await asyncio.sleep(.05)
        return f"{name} finished"
    async def main():
        return await asyncio.gather(worker("Task A"),worker("Task B"),worker("Task C"))
    return "\n".join(asyncio.run(main()))

def lock_demo():
    lock=threading.Lock(); counter=0
    def inc():
        nonlocal counter
        for _ in range(5000):
            with lock: counter+=1
    ts=[threading.Thread(target=inc) for _ in range(4)]
    for t in ts:t.start()
    for t in ts:t.join()
    return f"Expected: 20000\nActual: {counter}\nShared updates protected by Lock."

def semaphore_demo():
    sem=threading.Semaphore(2); active=0; peak=0; guard=threading.Lock()
    def task():
        nonlocal active,peak
        with sem:
            with guard:
                active+=1; peak=max(peak,active)
            time.sleep(.03)
            with guard: active-=1
    ts=[threading.Thread(target=task) for _ in range(6)]
    for t in ts:t.start()
    for t in ts:t.join()
    return f"Tasks: 6\nSemaphore capacity: 2\nPeak concurrent tasks: {peak}"

def numba_demo(n=20000):
    try:
        import numpy as np
        from numba import njit,prange
        @njit(parallel=True)
        def add(a,b):
            out=np.empty_like(a)
            for i in prange(a.size): out[i]=a[i]+b[i]
            return out
        a=np.arange(n,dtype=np.float64); b=np.arange(n,dtype=np.float64)
        out=add(a,b)
        return f"Elements: {n}\nFirst result: {out[0]}\nLast result: {out[-1]}\nNumba parallel loop completed."
    except Exception as e:
        return f"Numba demo unavailable: {e}\nInstall optional packages: pip install numpy numba"

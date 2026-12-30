"""Optional MPI example. Run: mpiexec -n 4 python mpi_demo.py"""
from mpi4py import MPI
comm = MPI.COMM_WORLD
rank = comm.Get_rank()
size = comm.Get_size()
local_value = rank + 1
total = comm.allreduce(local_value, op=MPI.SUM)
print(f"Process {rank}/{size}: local={local_value}, total={total}")

# Exam Flow – Parallel & Distributed Computing System Lab

**Created & Developed By**
- **Zainab Intizar**
- **Tababa Ali**

## Features
- Dark / Light theme selector on welcome page and dashboard (also available throughout).
- Revision section for seven topics with definitions, key points and Python syntax.
- 56 MCQs: exactly 8 per topic, mixing theory and syntax.
- Candidate name and roll number, question navigation by topic, answer progress.
- Automatic result, percentage, pass threshold and topic-wise performance.
- Answer review with correct answers and explanations.
- Runnable Python demonstrations for threading, asyncio, Lock, Semaphore and Numba parallel loops.
- Optional real mpi4py and Numba CUDA source examples.

## Run in VS Code
1. Install Python 3.10+ and extract the ZIP.
2. Open this folder in VS Code.
3. In the terminal:

```bash
python -m venv .venv
```

Windows:
```bash
.venv\Scripts\activate
```

macOS/Linux:
```bash
source .venv/bin/activate
```

Install and run:
```bash
pip install -r requirements.txt
streamlit run app.py
```

The site normally opens at http://localhost:8501.

## Technical accuracy notes
- The website, quiz engine and interface are Python (Streamlit).
- Threading, asyncio, Lock and Semaphore demonstrations run in Python.
- Numba uses `@njit(parallel=True)` and `prange`. This is Numba's parallel-loop feature, not a native OpenMP program.
- `mpi_demo.py` is a real mpi4py program. Install an MPI implementation and mpi4py, then run `mpiexec -n 4 python mpi_demo.py`.
- `cuda_demo.py` is a real Numba CUDA kernel and requires compatible NVIDIA hardware, drivers and CUDA support.
- MPI/CUDA are optional environment-dependent examples; the main website does not require them.
- The exam page currently provides question navigation by topic rather than a per-question timer. The 60-minute duration is a suggested duration shown before the exam.

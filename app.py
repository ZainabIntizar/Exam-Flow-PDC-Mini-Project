
import streamlit as st
from pdc_modules import pdc_engine

st.set_page_config(page_title="Exam Flow | PDC Lab", page_icon="🎓", layout="wide")
if "theme" not in st.session_state: st.session_state.theme = "Dark"
if "page" not in st.session_state: st.session_state.page = "Welcome"
if "answers" not in st.session_state: st.session_state.answers = {}
if "started" not in st.session_state: st.session_state.started = False
if "submitted" not in st.session_state: st.session_state.submitted = False

dark = st.session_state.theme == "Dark"
bg, panel, fg, muted = ("#101322","#1B2035","#F4F5FB","#AAB1C5") if dark else ("#F4F5FA","#FFFFFF","#20243A","#687086")
st.markdown(f'''<style>
.stApp{{background:{bg};color:{fg}}}.block-container{{max-width:1120px;padding-top:1.7rem}}
h1,h2,h3,h4,p,label{{color:{fg}}}
.hero{{background:linear-gradient(125deg,#252344,#34245E 58%,#4B347D);padding:2.1rem;border-radius:22px;color:white;margin-bottom:1rem}}
.hero h1,.hero h2,.hero p{{color:white}}
.card{{background:{panel};border:1px solid #7774;border-radius:16px;padding:1.1rem;min-height:115px}}
div.stButton>button{{border-radius:10px;font-weight:650}}
</style>''', unsafe_allow_html=True)

TOPICS = ["Multithreading in Python","Synchronous & Asynchronous Tasks","Synchronization & Race Conditions","Deadlock & Semaphore","Parallel Processing (Numba / OpenMP concepts)","MPI using mpi4py","CUDA"]

REVISION = {
TOPICS[0]:("Multithreading lets multiple threads execute within one process. Threads share process memory.",
["threading.Thread creates a thread.","start() begins execution; join() waits for completion.","Threads are useful for I/O-bound work.","Shared data needs synchronization."],
'''import threading
def work():
    print("Running")
t = threading.Thread(target=work)
t.start()
t.join()''',"In standard CPython, the GIL limits simultaneous Python-bytecode execution by threads."),
TOPICS[1]:("Synchronous calls wait for completion. Asynchronous coroutines can yield while waiting, allowing other tasks to progress.",
["async def declares a coroutine.","await pauses a coroutine until an awaitable completes.","asyncio provides event-loop tools.","Async concurrency is not automatically CPU parallelism."],
'''import asyncio
async def work():
    await asyncio.sleep(1)
    print("Done")
asyncio.run(work())''',"Asyncio is especially useful for I/O-bound tasks."),
TOPICS[2]:("Synchronization coordinates access to shared resources. A race condition occurs when results depend on timing of concurrent operations.",
["A critical section accesses shared data.","threading.Lock protects a critical section.","Use with lock: to acquire and release safely.","Unsynchronized updates can be lost."],
'''import threading
lock = threading.Lock()
count = 0
def update():
    global count
    with lock:
        count += 1''',"Holding locks for too long can reduce concurrency."),
TOPICS[3]:("Deadlock is indefinite waiting for resources. A semaphore controls how many tasks may access a limited resource at once.",
["Circular wait is a classic deadlock condition.","Acquire locks in a consistent order.","Semaphore(n) provides n permits.","A semaphore is counter-based; a basic Lock is a mutual-exclusion primitive."],
'''import threading
slots = threading.Semaphore(2)
def work():
    with slots:
        print("Using resource")''',"Always release permits; a with block helps manage acquisition and release."),
TOPICS[4]:("Parallel processing divides work so multiple processing units can work on parts at the same time. Numba can parallelize supported numerical loops.",
["@njit compiles supported numerical Python code.","prange marks a loop for Numba parallelization.","parallel=True enables supported parallel transformations.","OpenMP is a separate shared-memory parallel API; Numba prange is not OpenMP."],
'''import numpy as np
from numba import njit, prange
@njit(parallel=True)
def add(a, b):
    out = np.empty_like(a)
    for i in prange(a.size):
        out[i] = a[i] + b[i]
    return out''',"This example uses Numba parallel loops, not a native OpenMP compiler."),
TOPICS[5]:("MPI is a message-passing standard for communication among processes. mpi4py makes MPI available in Python.",
["MPI.COMM_WORLD contains all processes in the job.","Get_rank() returns a process rank.","Get_size() returns communicator size.","Processes communicate using send/recv and collective operations."],
'''from mpi4py import MPI
comm = MPI.COMM_WORLD
rank = comm.Get_rank()
size = comm.Get_size()
print(rank, size)''',"MPI programs need an MPI runtime and are commonly launched with mpiexec."),
TOPICS[6]:("CUDA is NVIDIA's parallel computing platform for running suitable workloads on GPUs.",
["A CUDA kernel executes on the GPU.","The host is the CPU side; the device is the GPU.","cuda.grid(1) calculates a global 1D thread index.","Compatible NVIDIA hardware and software are required."],
'''from numba import cuda
@cuda.jit
def add(a, b, out):
    i = cuda.grid(1)
    if i < out.size:
        out[i] = a[i] + b[i]''',"CUDA execution cannot be assumed on computers without a compatible NVIDIA GPU and driver.")
}

# Exactly eight questions per topic. Each tuple: question, options, correct option index, explanation.
Q = {
TOPICS[0]:[
("Which module creates and manages Python threads?",["asyncio","threading","multiprocessing","socket"],1,"threading provides Thread and synchronization primitives."),
("What does Thread.start() do?",["Waits for completion","Starts the thread","Deletes the thread","Locks a file"],1,"start() begins execution of the thread target."),
("What does join() do?",["Waits for a thread to finish","Creates a process","Pauses a GPU","Deletes a thread"],0,"join() waits until the thread terminates."),
("Threads in one process generally share:",["Process memory","Separate operating systems","Different address spaces","No resources"],0,"Threads share the process's memory and resources."),
("Threads are often useful for:",["I/O-bound work","Only GPU kernels","Replacing all processes","Only mathematical proofs"],0,"Threads can overlap waiting for I/O."),
("In Thread(target=work), target is:",["Function to execute","Thread priority","CPU count","Return value"],0,"target specifies the callable run by the thread."),
("Unsynchronized shared updates may cause:",["Race condition","Automatic deadlock always","MPI rank","Syntax highlighting"],0,"Timing-dependent interleavings can lose updates."),
("The GIL in standard CPython mainly limits:",["Parallel Python-bytecode execution by threads","Internet speed","Number of files","Async syntax"],0,"The GIL restricts simultaneous Python bytecode execution in standard builds.")
],
TOPICS[1]:[
("Synchronous execution normally means:",["Caller waits for the call to finish","Every task uses GPU","Tasks are skipped","All tasks run on separate machines"],0,"Synchronous calls complete before the next step proceeds."),
("Which keyword declares a coroutine?",["await","async","thread","lock"],1,"Use async def to declare a coroutine function."),
("Which keyword waits for an awaitable?",["join","await","start","yieldfrom"],1,"await suspends the coroutine until the awaitable completes."),
("Which module supports Python event-loop programming?",["asyncio","csv","random","pathlib"],0,"asyncio supplies event loops and coroutine utilities."),
("asyncio.run(main()) executes:",["A top-level coroutine","An MPI cluster","A CUDA driver","A CSS file"],0,"asyncio.run manages an event loop for a coroutine."),
("Async I/O allows:",["Other tasks to progress during I/O waits","All CPU work to become faster","Automatic GPU use","Removal of functions"],0,"The event loop can run another coroutine while one waits."),
("Async concurrency is:",["Always CPU parallelism","Not necessarily CPU parallelism","Only MPI","Only CUDA"],1,"Asyncio commonly schedules coroutines on one event-loop thread."),
("In ordinary sequential code, print('A'); print('B') outputs:",["A then B","B then A","Random order always","Nothing"],0,"Synchronous statements execute in source order.")
],
TOPICS[2]:[
("A race condition is when a result depends on:",["Timing of concurrent operations","Screen size","Variable spelling","File extension"],0,"Concurrent interleavings can affect the result."),
("Which object protects a critical section?",["threading.Lock","asyncio.sleep","MPI.COMM_WORLD","numpy.array"],0,"A lock provides mutual exclusion."),
("What does 'with lock:' do?",["Acquires then releases the lock around the block","Starts a process","Creates three permits","Compiles code"],0,"The context manager releases the lock when the block exits."),
("A critical section is code that:",["Accesses shared resources needing coordination","Only prints headings","Runs only on GPU","Cannot contain variables"],0,"Concurrent access to shared state may need protection."),
("A lock around a shared counter helps prevent:",["Conflicting updates","Network latency","Syntax errors","GPU overheating"],0,"It protects the read-modify-write operation."),
("If a lock is never released, other threads may:",["Wait indefinitely","Become MPI ranks","Run on GPU","Automatically restart"],0,"An unreleased lock can block other threads."),
("A safer lock pattern is:",["with lock:","while True: acquire()","await lock.start()","lock = print()"],0,"The with statement manages lock release safely."),
("Two threads incrementing without coordination may produce:",["A value lower than expected","Always exactly expected","Always zero","Always one"],0,"Lost updates can occur due to interleaving.")
],
TOPICS[3]:[
("Deadlock means:",["Tasks wait indefinitely for resources","Program ends normally","A fast loop","A Python list"],0,"Deadlocked tasks cannot make progress."),
("Which is a classic deadlock condition?",["Circular wait","Garbage collection","High resolution","Comments"],0,"Circular wait is one of the Coffman conditions."),
("Semaphore(3) initially allows:",["Three simultaneous permits","Three processes only","One permit","Three interpreters"],0,"Its initial counter is three."),
("semaphore.acquire() attempts to:",["Take a permit","Increase the counter","Stop a thread","Start a GPU"],0,"Acquire consumes a permit and waits if none is available."),
("A semaphore can:",["Limit concurrent access to a resource pool","Rename variables","Draw charts","Sort strings"],0,"It caps the number of concurrent holders."),
("A way to reduce lock-order deadlocks is:",["Acquire locks in consistent order","Acquire randomly","Never release locks","Add print statements"],0,"Consistent ordering helps prevent circular wait."),
("A basic Lock differs from a Semaphore because:",["Semaphore uses a counter for multiple permits","Lock is a GPU kernel","Semaphore only works with MPI","They are both arrays"],0,"A semaphore can allow a configured number of concurrent acquisitions."),
("Semaphore(1) acts as:",["A one-permit access limiter","An MPI communicator","A CUDA grid","A list"],0,"Only one permit can be held at a time.")
],
TOPICS[4]:[
("Parallel processing aims to:",["Run parts of work at the same time","Make code longer","Remove functions","Convert Python to HTML"],0,"Parallelism divides work across processing units."),
("@njit is provided by:",["Numba","mpi4py","Streamlit","asyncio"],0,"Numba's njit compiles supported numerical functions."),
("Which construct is used in Numba parallel loops?",["prange","mpi_rank","semaphore","rangefile"],0,"prange marks a loop for parallel execution."),
("Which option enables Numba parallel transformations?",["parallel=True","mpi=True","threading=False","cuda_only=True"],0,"parallel=True enables supported loop parallelization."),
("OpenMP is:",["A shared-memory parallel programming API","A web framework","A database","A network cable"],0,"OpenMP supports shared-memory parallel programming."),
("Numba prange is:",["The same API as OpenMP","Numba's own parallel-loop construct","An MPI command","A CUDA driver"],1,"Numba and OpenMP are distinct technologies."),
("Numba is most useful for:",["Substantial numerical loops over arrays","One print statement","Changing a button label","Opening one text file"],0,"Compilation overhead is more worthwhile for numerical workloads."),
("In a[i] + b[i], i commonly represents:",["Array element index","MPI process count","GPU model","Thread lock"],0,"The loop index selects the array positions.")
],
TOPICS[5]:[
("MPI stands for:",["Message Passing Interface","Multiple Python Input","Memory Process Index","Main Program Instruction"],0,"MPI is the Message Passing Interface standard."),
("Python bindings for MPI are provided by:",["mpi4py","matplotlib","flask","tkinter"],0,"mpi4py exposes MPI to Python."),
("MPI.COMM_WORLD represents:",["Communicator containing all launched processes","A Python list","A GPU device","A file handle"],0,"COMM_WORLD is the default communicator for the MPI job."),
("Get_rank() returns:",["Process rank","Number of files","GPU memory","Python version"],0,"Rank identifies a process within a communicator."),
("Get_size() returns:",["Number of processes in communicator","Number of variables","CPU instructions","Python modules"],0,"Get_size reports communicator size."),
("Which command commonly launches four MPI processes?",["mpiexec -n 4 python program.py","python -n 4 program.py","cuda -n 4 program.py","pip mpi 4"],0,"mpiexec launches the requested number of processes."),
("MPI send() and recv() are used to:",["Exchange messages between processes","Create classes","Draw cards","Compile HTML"],0,"They implement point-to-point communication."),
("If communicator size is 4, typical ranks are:",["0, 1, 2, 3","1, 2, 3, 4","0, 2, 4, 6","A, B, C, D"],0,"MPI ranks start at zero and end at size minus one.")
],
TOPICS[6]:[
("CUDA is associated with which GPU platform?",["NVIDIA","Apple only","Intel only","Raspberry Pi Foundation"],0,"CUDA is NVIDIA's parallel computing platform."),
("A CUDA kernel executes on:",["GPU device","Text editor","Printer","PDF"],0,"The GPU executes launched kernels."),
("In CUDA, the host normally refers to:",["CPU side","GPU thread block","MPI rank","Python decorator"],0,"Host code runs on the CPU."),
("A CUDA kernel is:",["A function executed on GPU","A database table","A Python lock","A web page"],0,"Kernels run across GPU threads."),
("Which Python library can write CUDA kernels?",["Numba","BeautifulSoup","Pillow","pytest"],0,"Numba provides a Python CUDA interface."),
("cuda.grid(1) commonly calculates:",["Global 1D thread index","MPI communicator size","CPU temperature","Number of files"],0,"It computes a global thread position in one dimension."),
("Typical Numba CUDA execution requires:",["Compatible NVIDIA GPU and driver","Only a browser theme","MPI rank only","CSS stylesheet"],0,"CUDA needs compatible NVIDIA hardware and software."),
("Why check if i < out.size in a kernel?",["Avoid out-of-bounds array access","Start a process","Enable dark mode","Release a semaphore"],0,"The check prevents invalid array indexing.")
]
}

def nav_header():
    c1,c2=st.columns([5,1])
    with c1:
        st.markdown("### 🎓 EXAM FLOW")
        st.caption("Parallel & Distributed Computing System Lab")
    with c2:
        t=st.selectbox("Theme",["Dark","Light"],index=0 if st.session_state.theme=="Dark" else 1)
        if t!=st.session_state.theme: st.session_state.theme=t; st.rerun()
    st.divider()

def welcome():
    nav_header()
    st.markdown('''<div class="hero">
    <div style="font-size:.8rem;font-weight:700;letter-spacing:.1em">PDC SYSTEM LAB PROJECT</div>
    <h1>EXAM FLOW</h1><h2>Parallel &amp; Distributed Computing System Lab</h2>
    <p style="font-size:1.1rem">Learn. Practice. Evaluate.</p>
    <p>An interactive Python-based revision and examination platform covering key concepts of Parallel and Distributed Computing.</p>
    <hr style="border-color:#ffffff55">
    <p><b>Created &amp; Developed By</b></p>
    <p style="font-size:1.2rem"><b>Zainab Intizar    BSIT/FA23/519</b></p>
    <p style="font-size:1.2rem"><b>Tababa Ali        BSIT/FA23/501</b></p>
    </div>''',unsafe_allow_html=True)
    a,b,c=st.columns(3)
    a.markdown('<div class="card"><h3>📘 7 Topics</h3><p>Definitions, concepts and Python syntax.</p></div>',unsafe_allow_html=True)
    b.markdown('<div class="card"><h3>📝 56 MCQs</h3><p>Eight questions from every topic.</p></div>',unsafe_allow_html=True)
    c.markdown('<div class="card"><h3>📊 Instant Result</h3><p>Marks, percentage and answer review.</p></div>',unsafe_allow_html=True)
    if st.button("Explore Dashboard →",type="primary",use_container_width=True): st.session_state.page="Dashboard"; st.rerun()

def dashboard():
    nav_header(); st.title("Dashboard"); st.write("Welcome to your PDC learning and examination workspace.")
    a,b=st.columns(2)
    with a:
        st.markdown('<div class="card"><h3>📚 Revision Centre</h3><p>Revise all seven topics with definitions, key points and Python examples.</p></div>',unsafe_allow_html=True)
        if st.button("Open Revision Centre",use_container_width=True): st.session_state.page="Revision"; st.rerun()
    with b:
        st.markdown('<div class="card"><h3>📝 Examination</h3><p>Attempt 56 MCQs, with eight questions from each topic.</p></div>',unsafe_allow_html=True)
        if st.button("Go to Examination",type="primary",use_container_width=True): st.session_state.page="Exam"; st.rerun()
    st.subheader("Topics covered")
    for i in range(0,7,2):
        cols=st.columns(2)
        for j,t in enumerate(TOPICS[i:i+2]):
            cols[j].markdown(f'<div class="card"><b>TOPIC {i+j+1}</b><h4>{t}</h4><p>8 MCQs</p></div>',unsafe_allow_html=True)
    st.caption("Created & Developed by Zainab Intizar and Tababa Ali")

def revision():
    nav_header(); st.title("Revision Centre")
    topic=st.selectbox("Select topic",TOPICS); definition,points,syntax,note=REVISION[topic]
    st.info(definition); st.subheader("Important points")
    for p in points: st.markdown("- "+p)
    st.subheader("Python syntax / example"); st.code(syntax,language="python"); st.warning(note)
    st.caption("Exam coverage: 8 MCQs from this topic.")
    if st.button("Start Examination →",type="primary"): st.session_state.page="Exam"; st.rerun()

def exam():
    nav_header(); st.title("PDC System Lab Examination")
    if st.session_state.submitted:
        st.success("Examination submitted.")
        if st.button("View Result"): st.session_state.page="Result"; st.rerun()
        return
    if not st.session_state.started:
        with st.form("candidate"):
            name=st.text_input("Student name"); roll=st.text_input("Roll number")
            ready=st.checkbox("I am ready to start the 56-question examination.")
            submit=st.form_submit_button("Start Exam",type="primary")
        if submit:
            if not name.strip() or not roll.strip(): st.error("Enter your name and roll number.")
            elif not ready: st.warning("Please confirm you are ready.")
            else:
                st.session_state.name=name.strip(); st.session_state.roll=roll.strip()
                st.session_state.started=True; st.rerun()
        st.caption("56 MCQs · 8 per topic · Suggested duration: 60 minutes.")
        return
    st.write(f"**Candidate:** {st.session_state.name} | **Roll No:** {st.session_state.roll}")
    st.progress(len(st.session_state.answers)/56,text=f"Answered {len(st.session_state.answers)} of 56")
    topic_filter=st.selectbox("Jump to topic",["All topics"]+TOPICS)
    idx=0
    for topic in TOPICS:
        if topic_filter not in ("All topics",topic): idx+=8; continue
        st.subheader(topic)
        for local,(question,options,correct,explain) in enumerate(Q[topic]):
            k=idx+local
            with st.container(border=True):
                st.markdown(f"**Q{k+1}. {question}**")
                previous=st.session_state.answers.get(k)
                chosen=st.radio("Choose one",options,index=previous if previous is not None else None,key=f"q{k}",label_visibility="collapsed")
                if chosen is not None: st.session_state.answers[k]=options.index(chosen)
        idx+=8
    st.divider()
    st.caption(f"{56-len(st.session_state.answers)} unanswered")
    if st.button("Submit Examination",type="primary",use_container_width=True):
        st.session_state.submitted=True; st.session_state.page="Result"; st.rerun()

def result():
    nav_header(); st.title("Examination Result")
    if not st.session_state.submitted: st.info("Submit the exam first."); return
    flat=[q for topic in TOPICS for q in Q[topic]]
    score=sum(st.session_state.answers.get(i)==q[2] for i,q in enumerate(flat))
    wrong=sum(i in st.session_state.answers and st.session_state.answers[i]!=q[2] for i,q in enumerate(flat))
    blank=56-len(st.session_state.answers); pct=score/56*100
    st.subheader(st.session_state.get("name","Student")); st.caption("Roll No: "+st.session_state.get("roll",""))
    a,b,c,d=st.columns(4); a.metric("Total",56); b.metric("Correct",score); c.metric("Wrong",wrong); d.metric("Unanswered",blank)
    st.metric("Percentage",f"{pct:.2f}%"); st.progress(score/56)
    st.success("PASS" if pct>=50 else "NEEDS IMPROVEMENT")
    st.subheader("Topic-wise performance")
    offset=0
    for topic in TOPICS:
        part=sum(st.session_state.answers.get(offset+i)==Q[topic][i][2] for i in range(8))
        st.write(f"**{topic}: {part}/8**"); st.progress(part/8); offset+=8
    if st.button("Review Answers",type="primary"): st.session_state.page="Review"; st.rerun()
    if st.button("Back to Dashboard"): st.session_state.page="Dashboard"; st.rerun()

def review():
    nav_header(); st.title("Answer Review")
    flat=[(t,q) for t in TOPICS for q in Q[t]]
    for i,(topic,(question,options,correct,explain)) in enumerate(flat):
        with st.expander(f"Q{i+1}. {question}"):
            selected=st.session_state.answers.get(i)
            st.caption(topic)
            st.write("Your answer: "+(options[selected] if selected is not None else "Not answered"))
            st.write("Correct answer: **"+options[correct]+"**")
            (st.success if selected==correct else st.error)(explain)
    if st.button("Return to Result"): st.session_state.page="Result"; st.rerun()

def demos():
    nav_header(); st.title("Python PDC Demonstrations")
    st.write("Explore how the PDC concepts connect to Python processing in Exam Flow.")
    demo=st.selectbox("Choose demo",["Threading","Asyncio","Lock synchronization","Semaphore","Numba parallel loop","MPI using mpi4py","CUDA kernel"])
    if demo in ["Threading","Asyncio","Lock synchronization","Semaphore","Numba parallel loop"]:
        if st.button("Run demonstration"):
            if demo=="Threading": out=pdc_engine.threading_demo()
            elif demo=="Asyncio": out=pdc_engine.asyncio_demo()
            elif demo=="Lock synchronization": out=pdc_engine.lock_demo()
            elif demo=="Semaphore": out=pdc_engine.semaphore_demo()
            else: out=pdc_engine.numba_demo()
            st.code(out)
    elif demo=="MPI using mpi4py":
        st.info("MPI source is included with this project. It requires an installed MPI runtime and mpi4py package; launch it from the VS Code terminal.")
        st.code("from mpi4py import MPI\ncomm = MPI.COMM_WORLD\nrank = comm.Get_rank()\nsize = comm.Get_size()\nlocal_value = rank + 1\ntotal = comm.allreduce(local_value, op=MPI.SUM)\nprint(f'Process {rank}/{size}: local={local_value}, total={total}')",language="python")
        st.code("mpiexec -n 4 python mpi_demo.py",language="bash")
    else:
        st.info("CUDA source is included with this project. It requires a compatible NVIDIA GPU, driver and CUDA environment.")
        st.code("from numba import cuda\n@cuda.jit\ndef add_kernel(a, b, out):\n    i = cuda.grid(1)\n    if i < out.size:\n        out[i] = a[i] + b[i]",language="python")
        if st.button("Check CUDA availability"):
            try:
                from numba import cuda
                st.success("CUDA is available in this Python environment.") if cuda.is_available() else st.warning("CUDA is not available in this environment.")
            except Exception as exc:
                st.error(f"CUDA check could not run: {exc}")

with st.sidebar:
    st.markdown("## 🎓 Exam Flow"); st.caption("PDC System Lab")
    pages=["Welcome","Dashboard","Revision","Exam","Result","Review","Python Demos"]
    p=st.radio("Navigation",pages,index=pages.index(st.session_state.page),label_visibility="collapsed")
    if p!=st.session_state.page: st.session_state.page=p; st.rerun()
    st.divider(); st.caption("Created by"); st.markdown("**Zainab Intizar**"); st.markdown("**Tababa Ali**")

{"Welcome":welcome,"Dashboard":dashboard,"Revision":revision,"Exam":exam,"Result":result,"Review":review,"Python Demos":demos}[st.session_state.page]()

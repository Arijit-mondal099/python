# GIL stand for Global Interpreter Lock
# Only one thread at a time can execute Python bytecode while thread holding the GIL.
 
# Thread 1
# Thread 2
# Thread 3

# GIL (hold Thread 2)
# Other threads wait until the thread 2 reales the GIL

# The main reason one at a time 
# historically is simplifying CPython's memory management and 
# protecting its internal runtime state, especially reference counting.

import time
import threading

def order():
    print(f"{threading.current_thread().name} is started")
    count = 0
    for _ in range(100_000_000):
        count += 1
    print(f"{threading.current_thread().name} is ended")
    
start = time.time()

t1, t2 = threading.Thread(target=order), threading.Thread(target=order)
t1.start(), t2.start()
t1.join(), t2.join

end = time.time()

print(f"Total time to excute: {end - start}")   

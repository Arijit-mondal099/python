# Threads lock is diff from the GIL

# Threads lock is a synchronization mechanism 
# that you explicitly use in your Python code when multiple threads access shared data
# and you need a particular section to be executed by only one thread at a time.

import threading

result = 0
lock = threading.Lock()

def calculate(data):
    global result
    
    # here every threads excite this code one by one at a time
    with lock:
        result += data

t1 = threading.Thread(target=calculate, args=(50,))
t2 = threading.Thread(target=calculate, args=(30,))

t1.start(), t2.start()
t1.join(), t2.join()

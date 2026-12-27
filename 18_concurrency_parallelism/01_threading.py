import threading
import time

# When we excite this py file then,
# OS will create process with memory, python interpreter, GIL and main thread
# Inside a process we can create multiple threads with shared memeory
# Threads are excites concurrenty

# Process
# ├── Main Thread
# ├── Worker Thread 1
# ├── Worker Thread 2
# └── Worker Thread 3

def take_order():
    for i in range(1, 4):
        time.sleep(2)
        print(f"Order #{i} is taken!")

def deliver_order():
    for i in range(1, 4):
        time.sleep(3)
        print(f"Order #{i} is delivered!")

start = time.time()

# Create threads
take_order_thread = threading.Thread(target=take_order)
deliver_order_thread = threading.Thread(target=deliver_order)

# Start threads
take_order_thread.start()
deliver_order_thread.start()

# Wait main thread to excute until the worker threads finish the work
take_order_thread.join()
deliver_order_thread.join()

end = time.time()

total_time = end - start
print(f"Time to excute {total_time}")

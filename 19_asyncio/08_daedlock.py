# A deadlock happens when two or more threads are waiting for each other forever
# Race condition mean Multiple threads race to modify the same data

import threading
import time

lock_a = threading.Lock() # available
lock_b = threading.Lock() # available

def task1():
    with lock_a: # lock a acqired by task 1
        print("Task 1 acquired lock a")
        time.sleep(1)

        with lock_b: # waiting for lock b
            print("Task 1 acquired lock b")


def task2():
    with lock_b: # lock b acqired by task 2
        print("Task 2 acquired lock b")
        time.sleep(1)

        with lock_a: # waiting for lock a
            print("Task 2 acquired lock a")


t1 = threading.Thread(target=task1)
t2 = threading.Thread(target=task2)

t1.start()
t2.start()

t1.join()
t2.join()

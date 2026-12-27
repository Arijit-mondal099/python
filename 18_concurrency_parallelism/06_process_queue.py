# We know that each process has it's won memory
# What if process 1 result need for process 2 for calculation
# then we need an inter-process communication
# here comes in process queue to communicate with diff processes

from multiprocessing import Process, Queue

def worker(queue, val):
    result = 10 + val
    queue.put(result)

def main():
    queue = Queue()
    
    # Process 1 with won memory and python interpreter
    p1 = Process(target=worker, args=(queue, 5))
    # Process 2 with won memory and python interpreter
    p2 = Process(target=worker, args=(queue, 2))
    
    p1.start(), p2.start()
    p1.join(), p2.join()
    
    # Here we get the result of diff processes
    res1 = queue.get()
    res2 = queue.get()
    
    print(res1, res2)

if __name__ == "__main__":
    main()

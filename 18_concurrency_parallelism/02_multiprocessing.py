from multiprocessing import Process
import time

# Multiprocessing means one application can create multiple independent processes, 
# and each process has its own memory and, in CPython, its own interpreter/GIL.

def order(id):
    print(f"Order processing start for id: {id}, product!")
    time.sleep(3)
    print(f"Order complited for id: {id}, product!")
    
# Without __name__ if we are trying to excite the multiprocess code
# Then will be get an error, beceically process dosen't know from where code excition start and end

def main():
    # Create processes
    processes = [Process(target=order, args=(i,)) for i in range(1, 4)]
    
    # Start processes
    # all process/core woring simentensoly
    for process in processes: process.start()
        
    # Wait for all process complete
    for process in processes: process.join()
        
if __name__ == "__main__":
    main()

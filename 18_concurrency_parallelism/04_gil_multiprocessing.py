# Threading (1 process, 1 GIL):
#   Process ── GIL ── T1, T2, T3      only one runs Python at a time

# Multiprocessing (3 processes, 3 GILs):
#   P1 ── GIL ── main thread          all three run truly in parallel
#   P2 ── GIL ── main thread          on different cores
#   P3 ── GIL ── main thread

import time
from multiprocessing import Process

def order(id):
    print(f"{id} is started")
    count = 0
    for _ in range(100_000_000):
        count += 1
    print(f"{id} is ended")

if __name__ == "__main__":
    start = time.time()    
    p1, p2 = Process(target=order, args=(1,)), Process(target=order, args=(1,))
    p1.start(), p2.start()
    p1.join(), p2.join()
    end = time.time()    

    print(f"Total time to excute: {end - start}") 

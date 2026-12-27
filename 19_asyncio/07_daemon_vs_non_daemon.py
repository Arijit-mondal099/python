# daemon vs non-daemon threads is mainly about what happens when the main thread finishes

# Non-daemon
# The worker threads are not exit when main thread exit

# Daemon
# Then worker threads are exit when main thread exit

import threading
import time

def logger(val):
    while True:
        print(f"{val} Something is logging...")
        time.sleep(2)
    
# Keep alive after main thread exit as well
non_daemon = threading.Thread(target=logger, args=("Non-daemon",))
non_daemon.start()

# Exit when main thread exit
# Daemon threads can continue running after the main thread finishes; 
# they are stopped only when the Python process itself exits
daemon = threading.Thread(target=logger, args=("Daemon",), daemon=True)
daemon.start()

print("Main thread done!")

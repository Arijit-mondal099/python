import asyncio
from concurrent.futures import ThreadPoolExecutor
import time

def make_order(id):
    print(f"{id} Order processing...")
    time.sleep(3) # Blocking
    print("Order done!")
    return f"oder {id} is done!"

async def main():
    # 3. Gets the currently running loop
    loop = asyncio.get_running_loop()
    
    # 4. This creates a pool of worker threads
    with ThreadPoolExecutor() as pool:
        # Run make_order() in one of the threads from pool, instead of running it directly on the event-loop thread
        # make_order itself is normal synchronous code, run_in_executor() changes the situation, you are not calling make_order() yourself
        order1 = loop.run_in_executor(pool, make_order, 1)
        order2 = loop.run_in_executor(pool, make_order, 2)
        
        # time.sleep(3) blocks the worker thread, but doesn't block the event-loop thread
        responses = await asyncio.gather(order1, order2)
        print(responses)

if __name__ == "__main__":
    # 1. When main() is running through
    asyncio.run(main())
    # 2.  Python has already created an event loop

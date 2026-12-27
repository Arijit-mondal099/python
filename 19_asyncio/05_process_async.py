import asyncio
from concurrent.futures import ProcessPoolExecutor
import time

def download_data():
    print("Downloading start...")
    time.sleep(5)
    print("Downloading end!")
    return "big:data"
    
async def main():
    loop = asyncio.get_running_loop()
    
    with ProcessPoolExecutor() as pool:
        # Run download_data func in diff process
        process_1 = loop.run_in_executor(pool, download_data)
        process_2 = loop.run_in_executor(pool, download_data)
        process_3 = loop.run_in_executor(pool, download_data)
        
        responses = await asyncio.gather(process_1, process_2, process_3)
        print(responses)

if __name__ == "__main__":
    asyncio.run(main())

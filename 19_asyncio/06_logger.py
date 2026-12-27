import asyncio
import threading
import time

def logger():
    while True:
        print("Logging server health in every 2s...")
        time.sleep(2)
        
async def fetch_users():
    print("Fetching users...")
    await asyncio.sleep(4)
    print("All users fetched")

async def main():
    logger_thread = threading.Thread(target=logger)
    logger_thread.start()
    
    await fetch_users()
        
if __name__ == "__main__":
    asyncio.run(main())

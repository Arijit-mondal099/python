import asyncio

# Define Coroutine/awaitable function
# and coroutine func return coroutine/awaitable
async def fetch_users():
    print("Fetching users...")
    await asyncio.sleep(2)
    print("Users fetched!")
    
print("hii!")

# Handle coroutine
asyncio.run(fetch_users())

print("bye!")

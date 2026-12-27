import asyncio

async def fetch_user(id):
    print(f"Fetching user with id {id}!")
    await asyncio.sleep(2) # pouse the func excition
    print(f"User fetched with id {id}!")

async def main():
    await asyncio.gather(fetch_user(1), fetch_user(2), fetch_user(3))
    
if __name__ == "__main__":
    asyncio.run(main())

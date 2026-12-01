import asyncio


def heavy_cpu_function():
    
    count = 0
    for i in range(10**8):
        count += i
    return count
async def other_task():
    while True:
        print("Other task is running")
        await asyncio.sleep(1)
async def main():
    task = asyncio.create_task(other_task())
    await asyncio.sleep(0) # Allow other_task to run for a bit
    heavy_cpu_function()

    task.cancel()

asyncio.run(main())    

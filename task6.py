import asyncio

def heavy_cpu_function():
    count = 0

    for i in range(10**8):
        count += i

    return count
async def other_task():
    for i in range(5):
        print("Other task is running")
        await asyncio.sleep(0)
async def main():
    await asyncio.create_task(other_task())
    await asyncio.sleep(0)  # Allow other_task to run for a bit
    await asyncio.to_thread(heavy_cpu_function)

asyncio.run(main())         
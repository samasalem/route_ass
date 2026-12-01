import asyncio

async def async_task_a():
    for i in range(1, 6):
        print(f"Task A: {i}")
        await asyncio.sleep(0) # to allow other tasks to run

async def async_task_b():
    for i in range(6, 11):
        print(f"Task B: {i}")
        await asyncio.sleep(0) 

    
async def main():
    task_a = asyncio.create_task(async_task_a())
    task_b = asyncio.create_task(async_task_b())

    await task_a   
    await task_b

asyncio.run(main())
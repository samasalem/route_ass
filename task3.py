import asyncio
import time

async def async_task(task_number):

    print(f"Task {task_number}: Start")

    await asyncio.sleep(2)

    print(f"Task {task_number}: Finish")

async def async_concurrent():
    start_time = time.time()
    tasks = [
    async_task(1),
    async_task(2),
    async_task(3),
    async_task(4),
    async_task(5),
    async_task(6),
    async_task(7),
    async_task(8)
    ]
    await asyncio.gather(*tasks)
    end_time = time.time()
    print(f"Total time taken: {end_time - start_time} seconds")
asyncio.run(async_concurrent())
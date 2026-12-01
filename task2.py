
import asyncio
import time

async def async_task(task_number):

    print(f"Task {task_number}: Start")

    await asyncio.sleep(2)

    print(f"Task {task_number}: Finish")


async def async_sequential():

    start_time = time.time()

    for i in range(1, 9):

        await async_task(i)

    end_time = time.time()

    print(f"Total time taken: {end_time - start_time} seconds")


asyncio.run(async_sequential())
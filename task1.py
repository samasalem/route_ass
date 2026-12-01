
import time
def sync_task1(task_number):

    print(f"Task {task_number}: Start")

    time.sleep(2)

    print(f"Task {task_number}: Finish")

start_time = time.time()
for i in range(1, 9):
        sync_task1(i)


end_time = time.time()
total_time = end_time - start_time
print(f"Total execution time: {total_time} seconds")








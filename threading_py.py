import threading
import time

def task():
    for i in range(10):
        time.sleep(1)
        print("Task Running ", i)

t1 = threading.Thread(target=task)
t2 = threading.Thread(target=task)

t1.start()
t2.start()

task()
task()
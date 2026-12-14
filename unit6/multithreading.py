# complete the code 23/11/26 pic in phn
import threading
import time
def square(num):
    print(f"Square of {num}: {num * num}")
    time.sleep(1)
def cube(num):
    print(f"Cube of {num}: {num * num * num}")
    time.sleep(2)

# create threads using module.Thread function
t1 = threading.Thread(target=square, args=(4,))
t2 = threading.Thread(target=cube, args=(4,))

# start thread
t1.start()
t2.start()
# wait for completion
t1.join()
t2.join()
print("Done...")
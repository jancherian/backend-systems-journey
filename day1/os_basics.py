import os
import time

print("Current directory:", os.getcwd())
print("Files here:", os.listdir("."))

start = time.time()
time.sleep(1)
end = time.time()

print("Execution time:", end - start)

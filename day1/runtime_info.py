import os
import sys

print("Current working directory:", os.getcwd())
print("Script location:", os.path.abspath(__file__))
print("Python executable:", sys.executable)
print("Arguments:", sys.argv)

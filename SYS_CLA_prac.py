#This is a practice for command line arguments with SYS module in python
import sys
print("Arguments are:", sys.argv)
def add(a,b):
    return a+b
a=int(sys.argv[1])
b=int(sys.argv[2])
print("Sum is ",add(a,b))


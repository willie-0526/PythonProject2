"""My First Introductory File

How to Use Input/Output
"""
import sys
import time

def main():

    name = input("What is your name? ")
    time.sleep(2)
    print (f"Hello {name}!")
    time.sleep(2)
    print ("How are you doing today?")
    return 0

if __name__ == "__main__":
    sys.exit(main())
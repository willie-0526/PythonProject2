"""My First Introductory File

How to Use Input/Output
"""
import sys

def main():

    name = input("What is your name? ")
    print (f"Hello {name}!")
    return 0

if __name__ == "__main__":
    sys.exit(main())
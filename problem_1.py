
"""
PROBLEM #1: The Summation Challenge

Write a program that asks the user for an integer N and prints the sum of all integers from 1 to N.

Technical Constraints:
1. If N is less than or equal to 0, the program must treat the sum as 0.
2. The output must strictly follow the format: "The sum of numbers from 1 to [N] is [result]."

Sample:
Input: 5
Output: The sum of numbers from 1 to 5 is 15

Input: -3
Output: The sum of numbers from 1 to -3 is 0
"""

def main():
    n = int(input("Input: "))
    sum_of_ints = 0
    
    for i in range(1, n+1):
        sum_of_ints += i
    
    print(f"Output: The sum of numbers from 1 to {n} is {sum_of_ints}")

if __name__ == "__main__":
    main()

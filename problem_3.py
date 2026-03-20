
"""
PROBLEM #3: The Maximum Hunt

Write a program that takes N as the expected count of numbers, followed by N integers, and identifies the largest number.

Technical Constraints:
1. If the actual count of numbers does not match N, print "Length Not Matching".
2. The program MUST still identify the largest number even if the count is incorrect.
3. The solution MUST correctly handle negative numbers (e.g., if the input is -5, -2, -9, the largest is -2).
4. Output format: "Largest number: [result]".

Sample:
Input: 
5
3 7 2 9 4
Output: 
Largest number: 9

Input:
2
-10 -5 -20
Output: 
Length Not Matching
Largest number: -5
"""

def main():
    print("Input:")
    n = int(input(""))
    l = list(map(lambda x: int(x), list(input("").split(" "))))
    largest = l[0]
    
    for i in l:
        if i > largest:
            largest = i
            
    print("Output:")
    if n != len(l):
        print("Length Not Matching")
        
    print("Largest Number:", largest)

if __name__ == "__main__":
    main()

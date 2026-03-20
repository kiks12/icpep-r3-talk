
"""
PROBLEM #2: Palindrome Pro

Write a program that checks whether a word or phrase is a palindrome.

Technical Constraints:
1. The check must be case-insensitive (e.g., "Level" is a palindrome).
2. The program must ignore spaces (e.g., "taco cat" is a palindrome).
3. The output must strictly be "Result: Palindrome" or "Result: Not a Palindrome".

Sample:
Input: Racecar
Output: Result: Palindrome

Input: taco cat
Output: Result: Palindrome

Input: hello
Output: Result: Not a Palindrome

"""

def main():
    string = str(input("Input: ")).lower()
    string = string.replace(" ", "")
    is_palindrome = False
    
    is_palindrome = string == string[::-1]
    
    if is_palindrome:
        print("Output: Result: Palindrome")
    else:
        print("Output: Result: Not a Palindrome")

if __name__ == "__main__":
    main()

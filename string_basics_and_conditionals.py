# 1. Finding Length of a String
# Purpose: Find the total number of characters in a string.
# Method: Use Python's built-in len() function.
# Syntax: len(string)
#
# Example:
# s = "Hello World"
# len(s) = 11
#
# Time Complexity: O(1) [len() is a built-in function that runs in constant time]
# Space Complexity: O(1) [no additional space used]
#
# Note:
# - Spaces are counted as characters.
# - len() returns the total number of characters in the string.

class Solution:
    def lengthofstring(self,s):
        return len(s)
    
if __name__ == "__main__":
    obj = Solution()
    s="Hello World"
    print(obj.lengthofstring(s))


# 2. Accessing Individual Characters in a String

# Strings use 0-based indexing.
# First character -> index 0
# Last character -> index len(s)-1

# Access syntax:
# s[index]

# Example:
# s = "Hello"
# s[0] = 'H'
# s[1] = 'e'
# s[4] = 'o'

# Traversing a string using indices:
# for i in range(len(s)):
#     print(s[i])

# Time Complexity: O(n) [loop runs n times where n is the length of the string]
# Space Complexity: O(1) [no additional space used]

# Note:
# - Positive indexing starts from 0.
# - Negative indexing starts from -1.
# - Strings are immutable in Python.   

class Solution:
    def accesscharacter(sef,s):
        for i in range(len(s)):
            print(s[i])
            
if __name__ == "__main__":
    obj = Solution()
    s= "Sunidhi"
    obj.accesscharacter(s) 
    

# 3. Assigning / Passing / Returning Strings
# Example:
# s = "Hello"
# new_s = s
# Python copies only the reference,
# not the whole string.
# Time Complexity: O(1) (Both variables simply point to the same string object in memory. )
# Space Complexity: O(1) (No new string is created; both variables reference the same string object. )

#Modifying / Creating New Strings
# Example:
# new_s += " World"
# Strings are immutable in Python.
# Modifying a string creates a NEW string.
# Old: "Hello"
# New: "Hello World"
# Time Complexity: O(n) (all characters are copied to create the new string)
# Space Complexity: O(n) (new string memory is created to hold the modified string)

class Solution:
    def assignstring(self,s):
        new_str = s
        return new_str
    
    def modifystring(self,s):
        new_str = s + " World"
        return new_str
    
if __name__ == "__main__":
    obj = Solution()
    s = "Hello"
    print ("Original String: "+ obj.assignstring(s))
    print ("Modified String: "+ obj.modifystring(s))
    

# String Comparison

# ==  -> checks if two strings are equal
# !=  -> checks if two strings are not equal

# Example:
# "Hello" == "Hello"  -> True
# "Hello" != "World"  -> True

# Comparison checks characters one by one.

# Time Complexity: O(n)
# -> may compare all characters

# Space Complexity: O(1)
# -> no extra space used

# Note:
# String comparison is case-sensitive.
# "hello" != "Hello"

class Solution:
    def comparestring(s1,s2):
        if s1 ==s2:
            return "Strings are equal"
        else:
            return "Strings are not equal"
        
if __name__ == "__main__":
    s1 = "Hello"
    s2 = "hello"
    print(Solution.comparestring(s1,s2))
    
    s3 = "Sunidhi"
    s4 = "Sunidhi"
    print(Solution.comparestring(s3,s4))  
    
    
# If-Else Statements- Used for decision making based on conditions.

# if (Executes code only if condition is True.)
# else (Executes code if condition is False.)
# elif (Used to check multiple conditions.)

# Syntax:
# if condition:
#     code
# elif condition:
#     code
# else:
#     code

# Example:
# age = 18
# if age >= 18:
#     print("Adult")
# else:
#     print("Not Adult")

# ------------------------------------------------

# Important Points:
# - Conditions return True or False.
# - Indentation is important in Python.
# - Only one block executes in if-elif-else ladder.

# ------------------------------------------------

# Time Complexity:
# Best Case: O(1) -> first condition becomes True
# Example:
# marks = 80

# if marks >= 70:
#     print("Grade A")

# Only one condition checked.
# Constant time.

# Worst Case: O(n) -> checks all n conditions
# Example:
# marks = 20

# if marks >= 70
# elif marks >= 60
# elif marks >= 50
# elif marks >= 45
# elif marks >= 25
# else

# Here almost every condition is checked.
# If there are n conditions,
# worst case comparisons = n.

# Space Complexity: O(1) -> no extra space used. No extra list, array, or data structure is created. 


marks = 54

if marks < 25:
    print("Grade: F")  
elif marks >= 25 and marks <= 44:
    print("Grade: E")  
elif marks >= 45 and marks <= 49:
    print("Grade: D")  
elif marks >= 50 and marks <= 59:
    print("Grade: C")  
elif marks >= 60 and marks <= 69:
    print("Grade: B")  
elif marks >= 70:
    print("Grade: A")  
else:
    print("Invalid marks entered.")  
    

# Switch / Match-Case Statement

# Used to compare one variable with multiple values.

# Python uses match-case (Python 3.10+)
# Similar to switch-case in other languages.

# Example:
# match day:
#     case 1:
#         print("Monday")
#     case _:
#         print("Invalid")

# Important Points:
# - Cleaner alternative to multiple if-elif statements.
# - Used for exact value matching.
# - case _ acts like default.

# Time Complexity:
# Best Case: O(1)
# Worst Case: O(n) -> may check all cases

# Space Complexity: O(1)

# Difference: switch/match-case is generally faster for multiple exact value checks,while if-else is better for complex conditions and ranges.   

x = 10
y = 5
match x + y:
    case 15:  
        print("Result is 15.")
    case 20:  
        print("Result is 20.")
    case _:   
        print("No match found.")
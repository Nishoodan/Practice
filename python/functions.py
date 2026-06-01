# Intermediate Level

# 1. Even or Odd
def is_even(num):
    if num % 2 == 0:
        return True
    else:
        return False

#print(is_even(8))
#print(is_even(5))

#2. Find Largest Number
def largest_num(num1,num2,num3):
    if num1 > num2 and num1 > num3:
        return num1
    elif num2 > num1 and num2 > num3:
        return num2
    else:
        return num3

#print(largest_num(5,10,44))
    
#3. Count Vowels
def count_vowels(text):
    l1 = ["a","e","i","o","u"]
    count = 0
    for i in text.lower():
        if i in l1:
            count += 1
    return count

#print(count_vowels("HellO"))

#4. Reverse a String
def reverse_string(text):
    rev_text = " "
    for i in reversed(text):
        rev_text += i 
        

    return rev_text
#print(reverse_string("Nishoodan"))

# Advanced level

def frequency(text):
    set_of_text = set(text)
    dictionary = {}
    for alphabets in text:
        for sets in set_of_text:
            count_a = text.count(alphabets)
            dictionary[alphabets] = count_a
    return dictionary


#dprint(frequency('Bananna'))


#Factorial Using Recursion
def factorial(n):
    if n == 1:
        return 1
    else:
        return n*factorial(n-1)

#print(factorial(5))


#Fibonacci Using Recursion
def fibonacci(n):

    if n == 0:
        return 0

    if n == 1:
        return 1
        
    return fibonacci(n-1) + fibonacci(n-2)


#print(fibonacci(7))

#Password Strength Checker
def password_strength(password):
    has_upper = any(ch.isupper() for ch in password)
    has_lower = any(ch.islower() for ch in password)
    has_special_chr = any(ch in "@!#$%&*" for ch in password)
    has_digits = any(ch.isdigit() for ch in password)

    if len(password) > 8 and has_digits and has_special_chr and has_upper:
        return "Strong password"
    else:
        return "Weak password"



#print(password_strength("N123@abce"))
#print(password_strength("N123fssfse"))

#lamda functions

#1. Square a Number
square = lambda x : x**2
print(square(5))

#2. Find the Larger Number
largest = lambda x,y : x if x> y else y
print(largest(40,5))

#3. Check Even or Odd
odd_even = lambda x : "odd" if x % 2 != 0 else "even"
print(odd_even(3))

#4. Sort Tuples by Second Value
students = [
    ("Rahul", 78),
    ("Ankit", 92),
    ("Priya", 85)
]
students.sort(key=lambda marks : marks[1])
for i in students:
    print(i)

#5.Filter Multiples of 3
numbers = [3, 5, 6, 8, 9, 12, 14]
print(list(filter(lambda x: x%3 == 0, numbers)))

#Pyramid Pattern
def Pyramid_Pattern(rows,columns):
    middle = columns//2
    for i in range(rows):
        for j in range(columns):
            if j>=middle-i and j<=middle+i:
                print("*", end= " ")
            else:
                print(" ", end=" ")
        print()
    print("-------------------------------------------------------------------------")

#Inverted Pyramid
def Reversed_Pyramid_Pattern(rows,columns):
    middle = columns//2
    for i in reversed(range(rows)):
        for j in range(columns):
            if j>=middle-i and j<=middle+i:
                print("*", end= " ")
            else:
                print(" ", end=" ")
        print()
    print("-------------------------------------------------------------------------")
    
#Diamond Pattern
def dimond_pry(rows,columns):
    middle = columns//2
    for i in range(rows):
        for j in range(columns):
            if j>=middle-i and j<=middle+i:
                print("*", end= " ")
            else:
                print(" ", end=" ")
        print()
    for i in reversed(range(rows)):
        for j in range(columns):
            if j>=middle-i and j<=middle+i:
                print("*", end= " ")
            else:
                print(" ", end=" ")
        print()
    print("-------------------------------------------------------------------------")

#Prime numbers from 1–100
def prime_numbers(frm,to):
    l1 = []
    for i in range(frm,to):
        count = 0
        for j in range(1,i+1):
            if i%j == 0:
                count = count+1
        if count == 2:
            l1.append(i)
    print(l1)
    print("-------------------------------------------------------------------------")

#Pattern with alphabets
def alphabets_patern(n):    
    for i in range(n):
        for j in range(i+1):
            print(chr(65 + j), end=" ")
        print()
    print("-------------------------------------------------------------------------")

#Hollow Square
def hollow_square(rows, column):
    for i in range(rows):
        for j in range(column):
            if i == 0 or j == 0:
                print("*", end = " ")
            elif i == rows-1 or j == column-1:
                    print("*",end = " ")
            else: 
                print(" ",end=" ")
        print()
    print("-------------------------------------------------------------------------")

Pyramid_Pattern(4,7)
Reversed_Pyramid_Pattern(4,7)
dimond_pry(4,7)
hollow_square(4,4)
alphabets_patern(4)
prime_numbers(0,100)
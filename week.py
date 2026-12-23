# 1. Write a Python script using a for loop and the range() function to iterate through the numbers from 1 up to and including 5. Inside the loop, check if each number is even or odd, and then print the result in the format: Number X is even/odd

# Output

# Number 1 is odd.

# Number 2 is even.

# Number 3 is odd.

# Number 4 is even.

# Number 5 is odd.
# for number in range(1, 6):
#     if number % 2 == 0:
#         print(f"Number {number} is even.")
#     else:
#         print(f"Number {number} is odd.")
        
# 2. Write a Python program to count the frequency of each ticker symbol in a list using a dictionary. Use dict.get() with a default value so missing keys start at 0, then print the resulting frequency dictionary. 
ticker=["app","gog","app","gog"]
frequency={}
for ticker in ticker:
    frequency[ticker]=frequency.get(ticker,0)+1
    print(frequency)
    
    
# # 3
# Given a list of (roll, score) tuples in logs, iterate over the records using tuple unpacking and print only the scores that are 16 or higher.
logs = [('R01', 15), ('R02', 18)]

for roll, score in logs:
    if score >= 16:
        print(score)
        
# # 4
# . Write a Python program to calculate the subtotal for a shopping cart using a dictionary of item prices. Loop through the items in cart: if an item exists in prices, add its price to subtotal; otherwise, record it in a missing list. Finally, print both the subtotal and the list of missing items.

# # prices = {'tea': 50, 'bread': 90} and cart = ['tea', 'butter', 'bread'] 
prices = {'tea': 50, 'bread': 90}
cart = ['tea', 'butter', 'bread']

subtotal = 0
missing = []

for item in cart:
    if item in prices:
        subtotal += prices[item]
    else:
        missing.append(item)

print("Subtotal:", subtotal)
print("Missing items:", missing)


# 5
list=[10,20,30,40]
running_total=0
for value in list:
    running_total +=value
    print(f"added{value}.running total is{running_total}")
    print("-"*30)
    print(f"total sum:{running_total}")
    
# 6
    student_names = ["Ram", "Hari", "Sita"]

print("  Email Greetings Generated ")

for name in student_names:
    print(f"Hi {name}, your course approval is ready!")
# 7
page_count=[45,35,50,40]
print("book chapter summary")
for count in page_count:
    print(f"chapter{page_count},number")
    
    
    
    # 8
list1 = [10, 20, 10, 30, 10, 40, 50]
target = 10
count = 0
for num in list1:
    if num == target:
        count += 1
print("Number of times:", count)
# 9
number = 11
for i in range(1, 11):
    print(number, "x", i, "=", number * i)
# 10
    list1 = [3, 2, 1, 4, 5]
for i in range(len(list1)-1, -1, -1):
    print(list1[i])
    # 11
    even_sum = 0
odd_sum = 0
for i in range(1, 101):
    if i % 2 == 0:
        even_sum += i
    else:
        odd_sum += i

print("Even sum:", even_sum)
print("Odd sum:", odd_sum)
# 12
list=[1,2,3,4]
for item in list:
    if item in (1,4):
        print(item)
    # 13
text = input("Enter a string: ")
vowels = "aeiouAEIOU"
result = ""

for char in text:
    if char not in vowels:
        result += char

print("String without vowels:", result)
# 14

text = input("Enter a string: ")
vowels = 0
consonant=0
for char in text:
    if char.isalpha():
        if char in vowels:
            vowels+=1
        else:
            consonant+=1
print(f"vowels{vowels}")
print(f"consonant{consonant}")
            
# 15
list=[1,2,3,4,5]
odd=[]
even=[]
for num in list:
    if num%2==0:
        even.append==0
    else:
        odd.append==0
print('odd:',odd)
print('even:',even)

# 16
total=0
for num in range(3,100):
    if num%3==0 or num%5==0:
        total+=num
print(total)
# 17
list=[1,2,3,"a","b"]
ints=[]
strs=[]
for item in list:
    if isinstance(item,int) and not isinstance(item,bool):
        ints.append(item)
    elif isinstance(item,str):
        strs.append(item)
# 18

string = input("Enter a string: ")

letters = 0
digits = 0

for ch in string:
    if ch.isalpha():
        letters += 1
    elif ch.isdigit():
        digits += 1

print("Number of letters:", letters)
print("Number of digits:", digits)
# 19
username = "ram"
pin = 123

for i in range(3):
    u = input("Enter username: ")
    p = int(input("Enter PIN: "))

    if u == username and p == pin:
        print("Login successful!")
        break
    else:
        print("Wrong username or PIN")
        print("Remaining attempts:", 2 - i)

else:
    print("Account blocked")
    # 20
    num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Even number")
else:
    print("Odd number")
    # 21
    num = int(input("Enter a number: "))
fact = 1

for i in range(1, num + 1):
    fact = fact * i

print("Factorial =", fact)
# 22
lst = [1, 2, 3, 4]

print(lst[:2])

# 22
start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))
total = 0

for i in range(start, end + 1):
    if i % 2 != 0:
        total += i

print("Sum of odd numbers:", total)
# 
start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))
total = 0

for i in range(start, end + 1):
    if i % 2 == 0:
        total += i

print("Sum of even numbers:", total)
# 
a = input("Enter a string: ")
count = 0

for i in a:
    if i == " ":
        count += 1

print("Number of spaces:", count)
# 
lst = [1, 2, 3, 4]
result = []

for i in lst:
    result.append(i ** 3)

print(result)
# 
a = "programming"

print(a[::-1])
# 
for i in range(50):
    if i == 8:
        break
    print(i)
    # 
    a = "Python"

for i in a:
    print(i)
    # 
    a = ["ram", "shyam"]

for i in a:
    print("Hello!" + i)
    # 
    for i in range(105, 0, -7):
    print(i, end=" ")
    # 
    lst = [1, 2, 3, 4]
new_lst = []

for i in lst:
    new_lst.append(i ** 2)

print(new_lst)
# 
#lst1 = [111, 32, -9, -45, -17, 9, 85, -10]
new_lst = []

for i in lst1:
    if i > 0:
        new_lst.append(i)

print(new_lst)
# 
lst = [0, 1, 2, 3, 4, 5, 6]

for i in lst:
    if i == 3 or i == 6:
        continue
    print(i)
    # 
    bad_chars = [';', ':', '!', "*"]
string = "py;th* o:n ! ;py * t*h:o !n"

for i in bad_chars:
    string = string.replace(i, "")

print(string)
import random
import string

print("task 1")
email = input("Enter email: ")

if "@" in email:
    print("Valid Email")
else:
    print("Invalid Email")

print("task 2")

print("PASSWORD")
length = int(input("Enter password length: "))
characters = string.ascii_letters+string.digits
password=""
for i in range(length):
    password = password + random.choice(characters)
print ("password generated", password)

print("task 3")
text = input("Enter text: ")

print("Characters:", len(text))
print("Words:", len(text.split()))

print("task 4")
n = int(input("Enter number fibonacci: "))

a = 0
b = 1

print("Fibonacci Series:")

for i in range(n):
    print(a, end=" ")

    c = a + b
    a = b
    b = c
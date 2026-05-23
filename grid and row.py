a=int(input("enter the 1st number in grid"))
b=int(input("enter the 2nd number in grid"))
c=int(input("enter the 3rd number in grid"))
d=int(input("enter the 4th number in grid"))
e=int(input("enter the 5th number in grid"))
f=int(input("enter the 6th number in grid"))
g=int(input("enter the 7th number in grid"))
h=int(input("enter the 8th number in grid"))
m=int(input("enter the 9th number in grid"))

grid = [
    [a, b, c],
    [d, e, f],
    [g, h, m]
]

print("Grid:")

for row in grid:
    print(row)

num = int(input("Enter number: "))

if num in grid[0] or num in grid[1] or num in grid[2]:
    print("Number found")
else:
    print("Number not found")

print("Row Sum")

for row in grid:
    print(sum(row))

print("for unique number")
numbers = grid[0] + grid[1] + grid[2]

if len(numbers) == len(set(numbers)):
    print("All numbers are unique")
else:
    print("Duplicate numbers found")
n=4
for i in range(4):
    for j in range(4):
        print("*", end=" ")
    print() 


for i in range(1, 6):
    for j in range(i):
        print("*", end=" ")
    print()


for i in range(5, 0, -1):
    for j in range(i):
        print("*", end=" ")
    print()

    
n = 5

for i in range(1, n + 1):
    print(" " * (n - i) + "* " * i)


for i in range(5, 0, -1):
    print(" " * (5 - i) + "* " * i)


n = 5

for i in range(n):
    for j in range(n):
        if i == 0 or i == n-1 or j == 0 or j == n-1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()


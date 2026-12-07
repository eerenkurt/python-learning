n = int(input("Number: "))
total = 0
for i in range(2,n+1):
    if i % 2 == 0:
        total += i
        print(i)

print("Sum: " + str(total))
    


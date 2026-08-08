even = 0
odd = 0

def check(num):
    global even, odd

    if num % 2 == 0:
        even = even + 1
    else:
        odd = odd + 1

for i in range(5):
    num = int(input("Enter a number: "))
    check(num)

print("Total Even =", even)
print("Total Odd =", odd)
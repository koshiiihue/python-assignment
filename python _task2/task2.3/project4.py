# Factorial using Function

def factorial(num):
    fact = 1

    for i in range(1, num + 1):
        fact = fact * i

    return fact

number = int(input("Enter Number: "))

result = factorial(number)

print("Factorial =", result)
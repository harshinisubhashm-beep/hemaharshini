def factorial(x):
    '''this is a reecursive function to find the factorial of an integer '''

    if x == 0 or x==1:
        return 1
    else:
        return x*factorial(x-1)

print(factorial.__doc__) 
print("Factorial of 0:", factorial(0))
print("Factorial of 1:", factorial(1))    
print("Factorial of 2:", factorial(2))
print("Factorial of 3:", factorial(3))
print("Factorial of 4:", factorial(4))
print("Factorial of 5:", factorial(5))       
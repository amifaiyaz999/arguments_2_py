def factorial (n):
    #base condistion:stopping condition , a condition where the recrusion stops
    if n == 1 or n ==0: 
        
        return 1
    return n * factorial(n-1)
n=int(input(":"))
print(factorial(n))
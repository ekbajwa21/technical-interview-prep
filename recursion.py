# Practice for recursion in Python

def fn(n):
    # Base Case 
    if n <= 1: # If n = 0 0r 1 back one and back 2 are 0 or negative
        print('Base Case called for '+ str(n))
        return n
    
    # Recursive Calls 
    backOne = fn(n-1)
    backTwo = fn(n-2)
    return backOne + backTwo

print(fn(4))


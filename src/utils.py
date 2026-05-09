def add(a,b):
    return a + b

def subtract(a,b):
    return a - b

def multiply(a,b):
    return a * b

def divide(a,b):
    if b == 0:
        raise ValueError("Denominator cannot be zero.")
    return a / b

def power(a,b):
    return a ** b

def modulus(a,b):
    if b == 0:
        raise ValueError("Denominator cannot be zero.")
    return a % b

def floor_division(a,b):
    if b == 0:
        raise ValueError("Denominator cannot be zero.")
    return a // b

def sieve_of_eratosthenes(n):
    """Returns a list of prime numbers up to n using the Sieve of Eratosthenes algorithm."""
    if n < 2:
        return []
    
    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False
    
    for i in range(2, int(n**0.5) + 1):
        if is_prime[i]:
            for j in range(i * i, n + 1, i):
                is_prime[j] = False
                
    return [i for i in range(n + 1) if is_prime[i]]